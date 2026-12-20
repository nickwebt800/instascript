import assert from 'node:assert/strict';
import { guardedBrowserFetch } from '../functions/_lib/guards.js';

const realFetch = globalThis.fetch;
let used = 0, outstanding = false, failSettle = false, started;
const env = { REQUEST_GUARD: { idFromName: name => name, get(name) {
  assert.equal(name, 'browser-budget');
  return { async fetch(url, options) {
    if (url.endsWith('/reserve')) { used += 50000; outstanding = true; return Response.json({ allowed: true, id: 'test-lease', protocol: 2 }); }
    assert.ok(url.endsWith('/settle'));
    if (failSettle) throw Error('unavailable');
    const body = JSON.parse(options.body);
    if (body.usedMs > 0) used += body.usedMs - 50000;
    outstanding = false;
    return Response.json({ allowed: true, protocol: 2 });
  } };
} } };
const run = (options = {}) => {
  let background;
  const task = guardedBrowserFetch(env, 'https://api.cloudflare.com/test', options,
    { waitUntil: promise => { background = promise; } });
  assert.ok(background instanceof Promise, 'register entire task synchronously');
  return { task, background };
};
try {
  globalThis.fetch = async () => new Response('{}', { headers: { 'X-Browser-Ms-Used': '3000' } });
  let job = run(); await job.task; await job.background;
  assert.equal(used, 3000); assert.equal(outstanding, false);

  used = 0; globalThis.fetch = async () => new Response('{}');
  job = run(); await job.task; await job.background;
  assert.equal(used, 50000); assert.equal(outstanding, false, 'unknown use retains reservation');

  for (const header of ['-1', '0', 'NaN', 'Infinity', '1e999', '0x10', '12ms']) {
    used = 0; globalThis.fetch = async () => new Response('{}', { headers: { 'X-Browser-Ms-Used': header } });
    job = run(); await job.task; await job.background;
    assert.equal(used, 50000, 'invalid usage must retain the reservation');
  }
  used = 0; globalThis.fetch = async () => new Response('{}', { headers: { 'X-Browser-Ms-Used': '61000.5' } });
  job = run(); await job.task; await job.background;
  assert.equal(used, 61000.5, 'measured usage above the reservation is fully charged');

  used = 0;
  const controller = new AbortController();
  const began = new Promise(resolve => { started = resolve; });
  globalThis.fetch = async (_url, options) => new Promise((_resolve, reject) => {
    options.signal.addEventListener('abort', () => reject(Error('aborted')), { once: true }); started();
  });
  job = run({ signal: controller.signal }); await began; controller.abort();
  await assert.rejects(job.task); await job.background;
  assert.equal(used, 50000); assert.equal(outstanding, false, 'cancel settles conservatively');

  used = 0; failSettle = true;
  globalThis.fetch = async () => new Response('{}', { headers: { 'X-Browser-Ms-Used': '3000' } });
  job = run(); await job.task; await job.background;
  assert.equal(used, 50000); assert.equal(outstanding, true, 'failed settlement cannot release budget');
  console.log('PASS: waitUntil lifecycle, measured usage, missing usage, cancellation and settlement failure.');
} finally { globalThis.fetch = realFetch; }
