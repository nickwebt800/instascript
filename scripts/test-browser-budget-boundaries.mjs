import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import { pathToFileURL } from 'node:url';

const modulePath = process.env.MINIFLARE_MODULE;
if (!modulePath) throw Error('Set MINIFLARE_MODULE to an installed Miniflare module file.');
const { Miniflare, WorkerOptionsSchema } = await import(pathToFileURL(modulePath).href);
const worker = await fs.readFile(new URL('../guards/worker.js', import.meta.url), 'utf8');
// Test controls exist only in this in-memory harness, never in the shipped Worker.
const harness = `
const RealDate = Date;
let testTime = RealDate.parse('2040-05-10T12:00:00Z');
globalThis.Date = class extends RealDate {
  constructor(...args) { super(...(args.length ? args : [testTime])); }
  static now() { return testTime; }
};
${worker.replace('export default { fetch() { return new Response("Not found", { status: 404 }); } };', '')}
export default { async fetch(request, env) {
  const url = new URL(request.url);
  const name = url.searchParams.get('name') || 'browser-budget-test';
  url.search = '';
  return env.BUDGET.get(env.BUDGET.idFromName(name)).fetch(new Request(url, request));
} };
export class TestGuard extends RequestGuard {
  async fetch(request) {
    try {
    const path = new URL(request.url).pathname;
    if (path === '/test-seed') {
      const input = await request.json(); testTime = RealDate.parse(input.time);
      if (input.legacy) await this.state.storage.put('legacy-counter', input.legacy);
      return Response.json({ok:true});
    }
    if (path === '/test-alarm') { await this.alarm(); return Response.json({ok:true}); }
    if (path === '/test-state') return Response.json({counter: await this.state.storage.get('counter'), gate: await this.state.storage.get('browserGate'), audit: await this.state.storage.get('browserRecoveryAudit'), legacy: await this.state.storage.get('legacy-counter')});
    if (path === '/test-restart-reserve') return new RequestGuard(this.state).fetch(new Request('https://guard.internal/reserve', {method:'POST',body:JSON.stringify({protocol:2})}));
    return await super.fetch(request);
    } catch (error) { return Response.json({ error: String(error.stack) }, {status:500}); }
  }
}`;
const legacyOptions = { modules: true, script: harness,
  compatibilityDate: '2026-09-21', durableObjects: { BUDGET: { className: 'TestGuard', useSQLite: true } },
};
const mf = new Miniflare(WorkerOptionsSchema?.shape?.config ? { handleStructuredLogs: log => console.error(JSON.stringify(log)), workers: [{ config: {
  name: 'quota-test', compatibilityDate: '2026-09-21',
  manifest: { mainModule: 'worker.js', modules: { 'worker.js': { type: 'esm', contents: harness } } },
  exports: { TestGuard: { type: 'durable-object', storage: 'sqlite' } },
  env: { BUDGET: { type: 'durable-object', worker: 'quota-test', exportName: 'TestGuard' } },
} }] } : legacyOptions);
try {
  const stub = { fetch: (url, init) => mf.dispatchFetch(url, init) };
  const call = async (path, body = {}) => {
    const response = await stub.fetch('https://guard.internal' + path, { method: 'POST', body: JSON.stringify(body) });
    const result = await response.json(); assert.equal(response.status, 200, JSON.stringify(result)); return result;
  };
  const bc = async (path, body = {}) => {
    const response = await mf.dispatchFetch('https://guard.internal' + path + '?name=browser-boundary-test', { method: 'POST', body: JSON.stringify({...body,protocol:2}) });
    assert.equal(response.status, 200); return response.json();
  };
  await bc('/test-seed', {time:'2040-05-10T23:59:50Z',legacy:{count:123}});
  await bc('/test-alarm');assert.equal((await bc('/test-state')).legacy.count,123,'alarm preserves unrelated existing storage');
  await bc('/test-seed', {time:'2040-05-10T23:59:50Z'});
  const previous = await bc('/reserve'); assert.equal(previous.allowed, true);
  assert.equal((await bc('/test-state')).counter.used, 50000);
  assert.equal((await bc('/test-state')).gate.startedAt,Date.parse('2040-05-10T23:59:50Z'));
  await bc('/test-seed', {time:'2040-05-11T00:00:01Z'});
  assert.equal((await bc('/reserve')).allowed, false, 'pending lock survives UTC midnight');
  assert.equal((await bc('/settle', {id:previous.id, usedMs:3000, complete:true})).allowed, true, 'late outcome releases lock without altering prior day');
  assert.equal((await bc('/test-state')).gate.startedAt,null,'resolved lock no longer carries start time');
  let state=(await bc('/test-state')).counter; assert.equal(state.day,'2040-05-11'); assert.equal(state.used,50000,'cross-day completion reserves new-day usage');
  const today=await bc('/reserve'); assert.equal(today.allowed,true);
  state=(await bc('/test-state')).counter; assert.equal(state.day,'2040-05-11'); assert.equal(state.used,100000);
  assert.equal((await bc('/settle',{id:previous.id,usedMs:3000})).allowed,false);
  assert.equal((await bc('/test-state')).counter.used,100000,'old lease cannot reduce new-day usage');
  assert.equal((await bc('/settle',{id:today.id,usedMs:61000,complete:true})).allowed,true);
  state=(await bc('/test-state')).counter; assert.equal(state.used,111000,'usage over reservation is counted');
  assert.equal((await bc('/settle',{id:today.id,usedMs:1})).allowed,false,'duplicate settlement rejected');
  await bc('/test-seed', {time:'2040-05-11T00:00:20Z'});
  const unknown=await bc('/reserve'); assert.equal(unknown.allowed,true);
  assert.equal((await bc('/settle',{id:unknown.id,usedMs:null,complete:true})).allowed,true);
  assert.equal((await bc('/test-state')).counter.used,161000,'missing usage retains entire reservation');
  await bc('/test-seed', {time:'2040-05-11T23:59:50Z'});
  const alarmLease=await bc('/reserve'); assert.equal(alarmLease.allowed,true);
  await bc('/test-seed', {time:'2040-05-12T00:00:01Z'});
  await bc('/test-alarm');
  assert.equal((await bc('/reserve')).allowed,false,'midnight alarm preserves pending lock');
  assert.equal((await bc('/settle',{id:alarmLease.id,usedMs:3000,complete:true})).allowed,true,'old outcome releases lock without refund');
  assert.equal((await bc('/reserve')).allowed,true);
  assert.equal((await bc('/test-state')).counter.used,100000,'midnight cleanup retains both cross-day and new reservation');
  await bc('/test-seed', {time:'2040-05-12T00:01:00Z'});
  const recovery = (await bc('/test-state')).gate.pending;
  await bc('/settle',{id:recovery,usedMs:null,complete:true});
  const concurrent=await Promise.all(Array.from({length:8},()=>bc('/reserve')));
  assert.equal(concurrent.filter(v=>v.allowed).length,1,'only one browser request can be in flight');
  const lease=concurrent.find(v=>v.allowed);
  assert.equal((await bc('/test-restart-reserve')).allowed,false,'new guard instance reads persisted pending lock');
  await bc('/settle',{id:lease.id,usedMs:2000,complete:true,retryUntil:Date.parse('2040-05-13T00:00:20Z')});
  await bc('/test-seed',{time:'2040-05-13T00:00:01Z'});await bc('/test-alarm');
  assert.equal((await bc('/test-restart-reserve')).allowed,false,'cooldown survives midnight alarm and guard restart');
  await bc('/test-seed',{time:'2040-05-13T00:00:21Z'});
  const afterCooldown=await bc('/reserve');assert.equal(afterCooldown.allowed,true,'request resumes after cooldown');
  await bc('/settle',{id:afterCooldown.id,usedMs:null,complete:false});
  assert.ok((await bc('/test-state')).counter.leases[afterCooldown.id], 'unknown outcome remains visible as an outstanding reservation');
  await bc('/test-seed',{time:'2040-05-14T00:00:21Z'});await bc('/test-alarm');
  assert.equal((await bc('/reserve')).allowed,false,'unknown outcome remains locked after midnight');
  await bc('/settle',{id:afterCooldown.id,usedMs:61000,complete:true,retryUntil:Date.parse('2040-05-14T00:01:00Z')});
  assert.equal((await bc('/test-state')).counter.used,61000,'cross-day measured usage above reservation is not underestimated');
  assert.equal((await bc('/reserve')).allowed,false,'recovered settlement installs cooldown atomically');
  await bc('/test-seed',{time:'2040-05-14T00:01:01Z'});assert.equal((await bc('/reserve')).allowed,true);
  const pending=(await bc('/test-state')).gate;
  const recoveryArgs={id:pending.pending,startedAt:pending.startedAt,updatedAt:pending.updatedAt,evidenceConfirmed:true,conservativeMs:50000,retryUntil:Date.parse('2040-05-15T00:05:00Z')};
  assert.equal((await bc('/operator-recover',recoveryArgs)).allowed,false,'early recovery denied');
  await bc('/test-seed',{time:'2040-05-15T00:04:00Z'});await bc('/test-alarm');
  for(const invalid of [{id:'wrong'},{startedAt:pending.startedAt+1},{updatedAt:pending.updatedAt+1},{evidenceConfirmed:false},{conservativeMs:49999},{retryUntil:Date.parse('2040-05-15T00:04:01Z')}])
    assert.equal((await bc('/operator-recover',{...recoveryArgs,...invalid})).allowed,false,'unproven or stale recovery denied');
  assert.equal((await bc('/reserve')).allowed,false,'failed recovery leaves lock in place');
  assert.equal((await bc('/operator-recover',{...recoveryArgs,conservativeMs:61000})).allowed,true);
  state=await bc('/test-state');assert.equal(state.counter.used,61000,'cross-day recovery never refunds unknown use');assert.equal(state.gate.pending,null);
  assert.deepEqual(Object.keys(state.audit).sort(),['conservativeMs','day','recoveredAt']);
  assert.equal((await bc('/operator-recover',recoveryArgs)).allowed,false,'recovery cannot be replayed');
  assert.equal((await bc('/reserve')).allowed,false,'recovery respects confirmed cooldown');
  await bc('/test-seed',{time:'2040-05-15T00:05:01Z'});assert.equal((await bc('/reserve')).allowed,true);
  const sameDay=await bc('/test-state'), gate=sameDay.gate;
  await bc('/test-seed',{time:'2040-05-15T00:07:02Z'});
  const args={id:gate.pending,startedAt:gate.startedAt,updatedAt:gate.updatedAt,evidenceConfirmed:true,conservativeMs:50000,retryUntil:Date.parse('2040-05-15T00:08:00Z')};
  const simultaneous=await Promise.all([bc('/operator-recover',args),bc('/operator-recover',args)]);
  assert.equal(simultaneous.filter(x=>x.allowed).length,1,'only one simultaneous recovery succeeds');
  assert.equal((await bc('/test-state')).counter.used,sameDay.counter.used,'same-day recovery never refunds the reservation');
  await bc('/test-seed',{time:'2040-05-16T00:00:01Z'});await bc('/test-alarm');
  assert.equal((await bc('/test-state')).audit,undefined,'aggregate recovery record is removed after UTC day-end');
  console.log('PASS: conservative private recovery, evidence checks, compare-and-set, replay and cooldown.');
  console.log('PASS: concurrent reservation, persisted lock, restart, UTC rollover, unknown outcome and recovered cooldown.');
  console.log('PASS: cross-day conservative charge, duplicate rejection, over-reservation and missing usage retained.');

} finally { await mf.dispose(); }
