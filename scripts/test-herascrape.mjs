import assert from 'node:assert/strict';
import { resolveHerascrape, instagramShortcode, allowedMedia } from '../functions/_lib/herascrape.js';
import { onRequestPost } from '../functions/api/extract.js';

const originalFetch = globalThis.fetch;
const originalNow = Date.now;
const media = 'https://scontent.cdninstagram.com/test.mp4';
let calls = [], reservations = 0, denied = false, guardFailure = false;
let reply = () => Response.json({ status: 'success', data: { media_type: 2, video_versions: [{ url: media }] } });
const binding = { idFromName: name => name, get(name) {
  assert.equal(name, 'herascrape-budget-v1');
  return { async fetch(url, options) {
    reservations++;
    assert.equal(url, 'https://guard.internal/herascrape-reserve');
    assert.equal(options.body, '{}');
    if (guardFailure) throw Error('guard down');
    return Response.json({ allowed: !denied });
  } };
} };
const env = { HERASCRAPE_ENABLED: 'true', HERASCRAPE_API_KEY: 'test-only-key', REQUEST_GUARD: binding };
const opts = () => ({ signal: new AbortController().signal, deadline: Date.now() + 55000 });
const resolve = (e = env, o = opts()) => resolveHerascrape('test_code', e, o);
globalThis.fetch = async (url, options) => { calls.push({ url: String(url), options }); return reply(url, options); };
try {
  for (const path of ['/reel/test_code/', '/p/test_code', '/tv/test_code/']) assert.equal(instagramShortcode(new URL('https://www.instagram.com' + path)), 'test_code');
  for (const path of ['/username/', '/reel/test/code/', '/reel/%2e%2e/', '/reel/' + 'a'.repeat(65)]) assert.equal(instagramShortcode(new URL('https://www.instagram.com' + path)), null);
  for (const url of ['http://cdninstagram.com/a', 'https://cdninstagram.com.evil.example/a', 'https://user:pass@fbcdn.net/a', 'https://127.0.0.1/a', 'https://fbcdn.net:444/a']) assert.equal(allowedMedia(url), false);
  assert.equal(allowedMedia(media), true);
  for (const e of [{}, { ...env, HERASCRAPE_ENABLED: 'false' }, { ...env, HERASCRAPE_API_KEY: '' }, { ...env, REQUEST_GUARD: undefined }]) assert.equal(await resolve(e), null);
  assert.equal(calls.length, 0); assert.equal(reservations, 0);
  const controller = new AbortController(); controller.abort();
  assert.equal((await resolve(env, { ...opts(), signal: controller.signal })).code, 'cancelled');
  assert.equal((await resolve(env, { ...opts(), deadline: Date.now() + 1000 })).http, 503);
  assert.equal(reservations, 0);
  denied = true; assert.equal((await resolve()).http, 503); denied = false;
  guardFailure = true; assert.equal((await resolve()).http, 503); guardFailure = false;
  assert.equal(calls.length, 0);
  const guardCancel = new AbortController();
  const cancellingEnv = { ...env, REQUEST_GUARD: { idFromName: n => n, get: () => ({ fetch: async () => {
    guardCancel.abort(); return Response.json({ allowed: false });
  } }) } };
  assert.equal((await resolve(cancellingEnv, { ...opts(), signal: guardCancel.signal })).code, 'cancelled');
  assert.equal(calls.length, 0);
  assert.equal((await resolve()).videoUrl, media);
  assert.equal(calls.length, 1);
  assert.equal(calls[0].url, 'https://api.herascrape.com/posts/test_code');
  assert.deepEqual(Object.keys(calls[0].options.headers).sort(), ['Accept', 'X-Api-Key']);
  assert.equal(calls[0].options.redirect, 'manual');
  reply = () => new Response(null, { status: 302, headers: { Location: 'https://evil.example/' } });
  let count = calls.length; assert.equal((await resolve()).http, 503); assert.equal(calls.length, count + 1, 'redirect must not forward key');
  for (const status of [401, 402, 429, 500, 502, 503]) {
    reply = () => Response.json({ detail: 'private supplier content' }, { status });
    count = calls.length; const result = await resolve(); assert.equal(result.http, 503); assert.doesNotMatch(JSON.stringify(result), /supplier content|test-only-key/); assert.equal(calls.length, count + 1);
  }
  for (const status of [403, 404]) { reply = () => new Response(null, { status }); assert.equal((await resolve()).http, 404); }
  for (const data of [{ media_type: 1 }, { media_type: 8 }, { media_type: 2, video_versions: [] }, { media_type: 2, user: { is_private: true }, video_versions: [{ url: media }] }, { media_type: 2, video_versions: [{ url: 'https://evil.example/video' }] }]) {
    reply = () => Response.json({ status: 'success', data }); assert.equal((await resolve()).http, 404);
  }
  reply = () => new Response('not json'); assert.equal((await resolve()).http, 503);
  reply = () => { throw Error('network failure'); }; assert.equal((await resolve()).http, 503);
  reply = () => new Response('x'.repeat(2 * 1024 * 1024 + 1)); assert.equal((await resolve()).http, 503);
  reply = () => new Response('x', { headers: { 'Content-Length': '3000000' } }); assert.equal((await resolve()).http, 503);
  const cancelDuring = new AbortController();
  reply = (url, { signal }) => new Promise((resolve, reject) => {
    signal.addEventListener('abort', () => reject(Error('aborted')), { once: true });
    cancelDuring.abort();
  });
  assert.equal((await resolve(env, { ...opts(), signal: cancelDuring.signal })).code, 'cancelled');

  // Exercise the actual extract handler: existing source success must never pay.
  const request = (url = 'https://www.instagram.com/reel/test_code/?private_parameter=ignored') => new Request('https://instascript.app/api/extract', { method: 'POST', body: JSON.stringify({ url }) });
  reply = () => new Response('<meta property="og:video" content="' + media + '">');
  count = reservations;
  const direct = await onRequestPost({ request: request(), env }); assert.equal(direct.status, 200); assert.equal(reservations, count);
  // Empty normal sources lead to exactly one provider call, with minimal output.
  reply = url => String(url).startsWith('https://api.herascrape.com/')
    ? Response.json({ status: 'success', data: { media_type: 2, caption: { text: 'discard me' }, video_versions: [{ url: media }] } }) : new Response('no video');
  calls = []; const response = await onRequestPost({ request: request(), env });
  assert.equal(response.status, 200); assert.equal(response.headers.get('Cache-Control'), 'no-store');
  assert.equal(response.headers.get('X-Robots-Tag'), 'noindex');
  assert.deepEqual(await response.json(), { videoUrl: media, type: 'video', caption: '', title: '' });
  const paid = calls.filter(c => c.url.startsWith('https://api.herascrape.com/'));
  assert.equal(paid.length, 1); assert.doesNotMatch(paid[0].url, /private_parameter/);
  // Default-off and unsupported paths keep original routes and never reserve.
  for (const [e, url] of [[{}, undefined], [env, 'https://www.instagram.com/username/']]) {
    count = reservations; await onRequestPost({ request: request(url), env: e }); assert.equal(reservations, count);
  }
  assert.equal((await onRequestPost({ request: request('https://evil.example/reel/test_code/'), env })).status, 400);
  // Simulate legacy lookups using their full allocation. Fallback time is protected.
  let now = originalNow(); Date.now = () => now;
  calls = [];
  reply = url => {
    if (String(url).startsWith('https://api.herascrape.com/')) return Response.json({ status: 'success', data: { media_type: 2, video_versions: [{ url: media }] } });
    now += 7000; return new Response('no media');
  };
  assert.equal((await onRequestPost({ request: request(), env })).status, 200);
  assert.equal(calls.filter(c => c.url.startsWith('https://api.herascrape.com/')).length, 1);
  assert.ok(now - originalNow() < 55000);
  console.log('PASS: default-off, strict input/CDN validation, guard denial, cancellation, deadline allocation, body bounds, redirect/key isolation, error classification, one-call fallback and existing-source success.');
} finally { globalThis.fetch = originalFetch; Date.now = originalNow; }
