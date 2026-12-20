import { boundedFetch } from "./http.js";

const localClients = new Map();
let localBrowser = { day: "", used: 0, next: 0, leases: new Map() };
let browserRetryUntil = 0;

export function browserRetryDelay(value, now = Date.now()) {
  if (!value) return 12000;
  const text = value.trim();
  let delay = NaN;
  if (/^\d+$/.test(text)) delay = Math.min(Number(text) * 1000, Number.MAX_SAFE_INTEGER - now);
  else if (/^(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun), \d{2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{4} \d{2}:\d{2}:\d{2} GMT$/.test(text)) delay = Date.parse(text) - now;
  if (!Number.isFinite(delay)) return 12000;
  return Math.max(12000, Math.min(delay, Number.MAX_SAFE_INTEGER - now));
}

async function shared(env, name, action, data = {}, signal) {
  if (signal?.aborted) throw new Error("Cancelled");
  const binding = env?.REQUEST_GUARD;
  const stub = binding.get(binding.idFromName(name));
  const controller = new AbortController();
  const abort = () => controller.abort();
  signal?.addEventListener("abort", abort, { once: true });
  const timer = setTimeout(() => controller.abort(), 5000);
  try {
    const response = await stub.fetch("https://guard.internal" + action, { method: "POST", body: JSON.stringify(data), signal: controller.signal });
    if (!response.ok) throw new Error("Guard unavailable");
    return await response.json();
  } finally { clearTimeout(timer); signal?.removeEventListener("abort", abort); }
}

export async function reserveHerascrape(env, signal) {
  // There is deliberately no isolate-local fallback for paid requests.
  if (!env?.REQUEST_GUARD) return { allowed: false };
  try { return await shared(env, "herascrape-budget-v1", "/herascrape-reserve", {}, signal); }
  catch { return { allowed: false }; }
}

export async function checkRequestLimit(request, env) {
  const day = new Date().toISOString().slice(0, 10);
  // A rotating digest is used solely for short-lived security counters.
  const digest = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(day + ":" + (request.headers.get("CF-Connecting-IP") || "local")));
  const key = Array.from(new Uint8Array(digest), byte => byte.toString(16).padStart(2, "0")).join("");
  try {
    if (env?.REQUEST_GUARD) return await shared(env, "requests:" + key, "/request");
    const now = Date.now();
    for (const [name, counter] of localClients) if (now >= counter.until) localClients.delete(name);
    if (!localClients.has(key) && localClients.size >= 2000) return { allowed: false, retryAfter: 60 };
    const current = localClients.get(key) || { count: 0, until: now + 60000 };
    if (current.count >= 20) return { allowed: false, retryAfter: Math.max(1, Math.ceil((current.until - now) / 1000)) };
    current.count++; localClients.set(key, current); return { allowed: true };
  } catch { return { allowed: false, unavailable: true, retryAfter: 30 }; }
}

export async function reserveBrowser(env) {
  const day = new Date().toISOString().slice(0, 10);
  if (env?.REQUEST_GUARD) {
    const result = await shared(env, "browser-budget", "/reserve", { protocol: 2 });
    if (result?.protocol !== 2) throw new Error("Browser guard upgrade required");
    return result;
  }
  if (localBrowser.day !== day) localBrowser = { day, used: 0, next: 0, leases: new Map() };
  if (Date.now() < localBrowser.next || localBrowser.used + 50000 > 480000) return { allowed: false };
  const id = crypto.randomUUID(); localBrowser.used += 50000; localBrowser.next = Date.now() + 12000;
  localBrowser.leases.set(id, 50000); return { allowed: true, id };
}

async function settleBrowser(env, lease, usedMs, complete, retryUntil) {
  if (env?.REQUEST_GUARD) {
    const result = await shared(env, "browser-budget", "/settle", { protocol: 2, id: lease.id, usedMs, complete, retryUntil });
    if (result?.protocol !== 2 || !result.allowed) throw new Error("Browser guard settlement failed");
    return;
  }
  const reserved = localBrowser.leases.get(lease.id);
  if (!reserved) return;
  if (Number.isFinite(usedMs) && usedMs > 0) localBrowser.used += usedMs - reserved;
  localBrowser.leases.delete(lease.id);
}

export function guardedBrowserFetch(env, url, options, { deadline = Infinity, waitUntil } = {}) {
  // Keep reservation, upstream body read and settlement in the same lifetime.
  // waitUntil is best effort; unknown usage always retains the full reservation.
  const task = runGuardedBrowserFetch(env, url, options, deadline);
  if (waitUntil) waitUntil(task.then(() => {}, () => {}));
  return task;
}

async function runGuardedBrowserFetch(env, url, options, deadline) {
  if (Date.now() < browserRetryUntil) throw new Error("Browser lookup temporarily rate-limited");
  let lease;
  try { lease = await reserveBrowser(env); } catch { throw new Error("Browser quota guard unavailable"); }
  if (!lease.allowed) throw new Error("Browser lookup quota temporarily unavailable");
  let usedMs = null;
  let complete = false, retryUntil = 0;
  try {
    const timeout = Math.min(50000, deadline - Date.now());
    if (timeout <= 0) throw new Error("Browser lookup timed out");
    const { response, bytes } = await boundedFetch(url, { options, timeout, maximum: 5 * 1024 * 1024,
      allowUrl: target => target.protocol === "https:" && target.hostname === "api.cloudflare.com", maxRedirects: 0 });
    const header = response.headers.get("X-Browser-Ms-Used");
    const measured = header && /^(?:\d+(?:\.\d*)?|\.\d+)$/.test(header.trim()) ? Number(header) : NaN;
    if (Number.isFinite(measured) && measured > 0) usedMs = measured;
    const retryAfter = response.headers.get("Retry-After");
    if (response.status === 429) {
      retryUntil = Math.floor(Date.now() + browserRetryDelay(retryAfter));
      browserRetryUntil = Math.max(browserRetryUntil, retryUntil);
    }
    complete = true;
    const headers = { "Content-Type": "application/json", "X-Browser-Ms-Used": String(usedMs || 0), "Cache-Control": "no-store" };
    if (retryAfter !== null) headers["Retry-After"] = retryAfter;
    return new Response(bytes, { status: response.status, headers });
  } finally { try { await settleBrowser(env, lease, usedMs, complete, retryUntil); } catch { /* Keep the conservative reservation and shared lock. */ } }
}
