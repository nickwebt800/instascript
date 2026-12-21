// Private Durable Object service. No public endpoint exposes guard operations.
export default { fetch() { return new Response("Not found", { status: 404 }); } };

export class RequestGuard {
  constructor(state) { this.state = state; }
  async fetch(request) {
    const action = new URL(request.url).pathname;
    const body = await request.json().catch(() => ({}));
    const now = Date.now(), day = new Date(now).toISOString().slice(0, 10);
    if (action === "/herascrape-reserve") {
      const month = day.slice(0, 7);
      const nextMonth = Date.UTC(Number(day.slice(0, 4)), Number(day.slice(5, 7)), 1);
      const result = await this.state.storage.transaction(async storage => {
        let paid = await storage.get("herascrape");
        if (!paid || paid.month !== month) paid = { month, day, daily: 0, monthly: 0 };
        if (paid.day !== day) { paid.day = day; paid.daily = 0; }
        if (paid.daily >= 500 || paid.monthly >= 5000) return { allowed: false };
        paid.daily++; paid.monthly++;
        await storage.put("herascrape", paid);
        await this.state.storage.setAlarm(nextMonth);
        return { allowed: true };
      });
      return Response.json(result, { headers: { "Cache-Control": "no-store" } });
    }
    const result = await this.state.storage.transaction(async storage => {
      let current = await storage.get("counter");
      if (action === "/request") {
        if (!current || now >= current.until) current = { count: 0, until: now + 60000 };
        if (current.count >= 20) return { allowed: false, retryAfter: Math.max(1, Math.ceil((current.until - now) / 1000)) };
        current.count++;
      } else if (action === "/reserve") {
        const gate = await storage.get("browserGate");
        if (body.protocol !== 2) return { allowed: false, protocol: 2 };
        if (gate?.pending || now < (gate?.retryUntil || 0)) return { allowed: false, protocol: 2 };
        if (!current || current.day !== day) current = { day, used: 0, next: 0, leases: {} };
        if (now < current.next || current.used + 50000 > 480000) return { allowed: false, protocol: 2 };
        const id = crypto.randomUUID();
        current.used += 50000; current.next = now + 12000; current.leases[id] = 50000;
        await storage.put("counter", current);
        await storage.put("browserGate", { pending: id, startedAt: now, updatedAt: now, retryUntil: gate?.retryUntil || 0 });
        return { allowed: true, id, protocol: 2 };
      } else if (action === "/operator-recover") {
        // Internal binding only. The caller must independently verify termination,
        // usage and upstream cooldown; these assertions are not provider proof.
        const gate = await storage.get("browserGate");
        const amount = body.conservativeMs, until = body.retryUntil;
        if (body.protocol !== 2 || body.evidenceConfirmed !== true || !gate?.pending ||
            typeof body.id !== "string" || body.id !== gate.pending ||
            !Number.isSafeInteger(gate.startedAt) || !Number.isSafeInteger(gate.updatedAt) ||
            body.startedAt !== gate.startedAt || body.updatedAt !== gate.updatedAt ||
            gate.updatedAt < gate.startedAt || gate.updatedAt > now || now - gate.startedAt < 120000 ||
            !Number.isSafeInteger(amount) || amount < 50000 ||
            !Number.isSafeInteger(until) || until < now + 12000) return { allowed: false, protocol: 2 };
        if (!current || current.day !== day) current = { day, used: 0, next: now, leases: {} };
        const reserved = current.leases?.[body.id];
        if (reserved !== undefined && (!Number.isFinite(reserved) || reserved <= 0)) return { allowed: false, protocol: 2 };
        const extra = reserved ? Math.max(reserved, amount) - reserved : amount;
        if (!Number.isFinite(current.used) || current.used < 0 || !Number.isFinite(extra) || extra < 0 ||
            current.used + extra > Number.MAX_SAFE_INTEGER) return { allowed: false, protocol: 2 };
        if (reserved) {
          current.used += extra;
          delete current.leases[body.id];
        } else current.used += amount;
        gate.pending = null; gate.startedAt = null; gate.updatedAt = now;
        gate.retryUntil = Math.max(gate.retryUntil || 0, until);
        await storage.put("counter", current);
        await storage.put("browserGate", gate);
        await storage.put("browserRecoveryAudit", { day, recoveredAt: now, conservativeMs: amount });
        return { allowed: true, protocol: 2 };
      } else if (action === "/settle") {
        const gate = await storage.get("browserGate");
        if (body.protocol !== 2 || !gate?.pending || gate.pending !== body.id) return { allowed: false, protocol: 2 };
        if (body.complete === true && current?.day === day && current.leases?.[body.id]) {
          const reserved = current.leases[body.id];
          const actual = Number(body.usedMs);
          if (Number.isFinite(actual) && actual > 0) current.used += actual - reserved;
          delete current.leases[body.id];
          await storage.put("counter", current);
        } else if (body.complete === true) {
          // A request spanning midnight may consume time on both UTC days.
          // Keep the prior reservation and charge the new day conservatively.
          const actual = Number(body.usedMs);
          const charge = Number.isFinite(actual) && actual > 0 ? Math.max(50000, actual) : 50000;
          if (!current || current.day !== day) current = { day, used: 0, next: now, leases: {} };
          current.used += charge;
          await storage.put("counter", current);
        }
        // Unknown upstream outcomes remain locked until an operator investigates.
        if (body.complete === true) {
          const until = Number(body.retryUntil);
          gate.retryUntil = Number.isSafeInteger(until) && until > now ? Math.max(gate.retryUntil || 0, until) : gate.retryUntil || 0;
          gate.pending = null;
          gate.startedAt = null;
          gate.updatedAt = now;
          await storage.put("browserGate", gate);
        }
        return { allowed: true, protocol: 2, locked: !!gate.pending };
      } else return { allowed: false };
      await storage.put("counter", current);
      return { allowed: true };
    });
    const midnight = Date.parse(day + "T00:00:00Z") + 86400000;
    await this.state.storage.setAlarm(action === "/request" ? now + 120000 : midnight);
    return Response.json(result, { headers: { "Cache-Control": "no-store" } });
  }
  async alarm() {
    const existing = await this.state.storage.get("herascrape");
    const gate = await this.state.storage.get("browserGate");
    if (!existing && !gate) { await this.state.storage.deleteAll(); return; }
    if (gate) {
      const now = Date.now(), today = new Date(now).toISOString().slice(0, 10);
      const counter = await this.state.storage.get("counter");
      const audit = await this.state.storage.get("browserRecoveryAudit");
      if (audit && audit.day !== today) await this.state.storage.delete("browserRecoveryAudit");
      if (counter?.day && counter.day !== today) await this.state.storage.delete("counter");
      if (!gate.pending && now >= (gate.retryUntil || 0)) await this.state.storage.delete("browserGate");
      if (counter?.day === today) await this.state.storage.setAlarm(Date.parse(today + "T00:00:00Z") + 86400000);
      else if (!gate.pending && gate.retryUntil > now) await this.state.storage.setAlarm(gate.retryUntil);
    }
    if (!existing) return;
    await this.state.storage.transaction(async storage => {
      const paid = await storage.get("herascrape");
      if (!paid) return;
      const now = new Date(), month = now.toISOString().slice(0, 7);
      // A midnight browser-budget alarm must never erase this month's paid quota.
      if (paid.month !== month) await storage.delete("herascrape");
      else await this.state.storage.setAlarm(Date.UTC(now.getUTCFullYear(), now.getUTCMonth() + 1, 1));
    });
  }
}
