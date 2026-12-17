import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
const source = await fs.readFile(new URL('../functions/_middleware.js', import.meta.url), 'utf8');
const catalog = await fs.readFile(new URL('../tool-catalog.json', import.meta.url), 'utf8');
const guards = await fs.readFile(new URL('../functions/_lib/guards.js', import.meta.url), 'utf8');
const http = await fs.readFile(new URL('../functions/_lib/http.js', import.meta.url), 'utf8');
const analytics = await fs.readFile(new URL('../functions/_lib/analytics.js', import.meta.url), 'utf8');
const data = value => 'data:text/javascript;base64,' + Buffer.from(value).toString('base64');
const guardUrl = data(guards.replace('"./http.js"', JSON.stringify(data(http))));
const moduleText = source.replace('import catalog from "../tool-catalog.json";', 'const catalog = ' + catalog + ';')
  .replace('"./_lib/guards.js"', JSON.stringify(guardUrl))
  .replace('"./_lib/analytics.js"', JSON.stringify(data(analytics)));
const { onRequest } = await import(data(moduleText));

const env = { ASSETS: { fetch: async () => new Response('# Test content') } };
const next = async () => new Response('<h1>HTML</h1>', { headers: { 'Content-Type': 'text/html' } });
for (const [host, preview] of [['instascript.app', false], ['instascript.pages.dev', false], ['55f286d3.instascript.pages.dev', true], ['branch.instascript.pages.dev', true], ['instascript.pages.dev.evil.example', false]]) {
  for (const path of ['/', '/privacy', '/index.html']) {
    const response = await onRequest({ request: new Request('https://' + host + path, { headers: { Accept: 'text/markdown' } }), env, next });
    assert.equal(response.status, 200);
    assert.match(response.headers.get('Content-Type'), /^text\/markdown/);
    assert.equal(response.headers.get('X-Robots-Tag'), preview ? 'noindex' : null);
    assert.match(response.headers.get('Link'), /https:\/\/instascript\.app\//);
    assert.equal(response.headers.get('Vary'), 'Accept');
  }
}
const publicApi = await onRequest({ request: new Request('https://branch.instascript.pages.dev/.well-known/api-catalog'), env, next });
assert.equal(publicApi.headers.get('X-Robots-Tag'), null);
console.log('PASS: preview Markdown noindex, production canonical and public API behavior.');
