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
  const name = url.searchParams.get('name') || 'herascrape-budget-v1';
  url.search = '';
  return env.BUDGET.get(env.BUDGET.idFromName(name)).fetch(new Request(url, request));
} };
export class TestGuard extends RequestGuard {
  async fetch(request) {
    try {
    const path = new URL(request.url).pathname;
    if (path === '/test-seed') {
      const input = await request.json(); testTime = RealDate.parse(input.time);
      if (input.paid) await this.state.storage.put('herascrape', input.paid);
      return Response.json({ok:true});
    }
    if (path === '/test-alarm') { await this.alarm(); return Response.json({ok:true}); }
    if (path === '/test-state') return Response.json({paid: await this.state.storage.get('herascrape')});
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
  await call('/test-seed', { time: '2040-05-10T12:00:00Z', paid: { day: '2040-05-10', month: '2040-05', daily: 499, monthly: 499 } });
  let batch = await Promise.all(Array.from({ length: 30 }, () => call('/herascrape-reserve')));
  assert.equal(batch.filter(x => x.allowed).length, 1, 'concurrent daily cap');
  assert.equal((await call('/test-state')).paid.monthly, 500);
  await call('/test-seed', { time: '2040-05-11T00:00:00Z' });
  assert.equal((await call('/herascrape-reserve')).allowed, true);
  let paid = (await call('/test-state')).paid;
  assert.equal(paid.daily, 1); assert.equal(paid.monthly, 501);
  await call('/test-alarm');
  assert.equal((await call('/test-state')).paid.monthly, 501, 'alarm must preserve current month');
  await call('/test-seed', { time: '2040-05-20T23:59:59Z', paid: { day: '2040-05-20', month: '2040-05', daily: 0, monthly: 4999 } });
  batch = await Promise.all(Array.from({ length: 30 }, () => call('/herascrape-reserve')));
  assert.equal(batch.filter(x => x.allowed).length, 1, 'concurrent monthly cap');
  await call('/test-seed', { time: '2040-05-21T00:00:00Z' });
  assert.equal((await call('/herascrape-reserve')).allowed, false, 'new day must not reset monthly cap');
  await call('/test-seed', { time: '2040-06-01T00:00:00Z' });
  assert.equal((await call('/herascrape-reserve')).allowed, true);
  paid = (await call('/test-state')).paid;
  assert.equal(paid.daily, 1); assert.equal(paid.monthly, 1);
  await call('/test-alarm'); assert.equal((await call('/test-state')).paid.monthly, 1, 'late alarm preserves newer month');
  await call('/test-seed', { time: '2040-07-01T00:00:00Z' });
  await call('/test-alarm'); assert.equal((await call('/test-state')).paid, undefined, 'expired monthly data cleaned');
  const other = { fetch: (url, init) => mf.dispatchFetch(url + '?name=requests-test', init) };
  for (let i = 0; i < 21; i++) {
    const result = await (await other.fetch('https://guard.internal/request', { method: 'POST' })).json();
    assert.equal(result.allowed, i < 20);
  }
  // Existing request-counter alarm still works on objects without paid records.
  assert.equal((await other.fetch('https://guard.internal/test-alarm', { method: 'POST' })).status, 200);
  assert.equal((await (await other.fetch('https://guard.internal/request', { method: 'POST' })).json()).allowed, true);
  assert.equal((await call('/unknown')).allowed, false, 'old/unknown guard action fails closed');
  console.log('PASS: real SQLite Durable Object runtime, atomic concurrent daily/monthly caps, UTC rollover, month-preserving alarms, cleanup and existing request limiter.');
} finally { await mf.dispose(); }
