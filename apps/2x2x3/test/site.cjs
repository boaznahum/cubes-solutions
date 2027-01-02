// For the tests that look at the app from outside, as a reader does: the page of this checkout, or the one on the site.
//   const { open } = require('./site.cjs');  const { url, page, close } = await open(address);      address: 'live', any https address, or nothing: this checkout
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..');
const LIVE = 'https://boaznahum.github.io/cubes-solutions/apps/2x2x3/', TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', svg: 'image/svg+xml', json: 'application/json' };
exports.LIVE = LIVE;
exports.open = async address => {
  let url = address === 'live' ? LIVE : address, server = null;
  if (!url) {
    server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
    await new Promise(r => server.listen(0, r)); url = `http://localhost:${server.address().port}/apps/2x2x3/`;
  }
  const b = await chromium.launch(server || !process.env.HTTPS_PROXY ? {} : { proxy: { server: process.env.HTTPS_PROXY } });
  /** A phone that has never seen the page. errors: what went wrong in it. */
  const page = async (query = '', look = devices['iPhone 13'], before = async () => {}) => {
    const p = await (await b.newContext(look)).newPage(); p.errors = []; p.on('pageerror', e => p.errors.push(e.message)); p.on('response', r => { if (r.status() >= 400) p.errors.push(`${r.status()} ${r.url()}`); });
    await before(p); await p.goto(url + query); await p.waitForFunction(() => document.getElementById('photos') && document.documentElement.dataset.x !== '' && performance.getEntriesByType('resource').some(e => /src\/app\.js/.test(e.name))); await p.waitForFunction(() => document.getElementById('choose').onclick, null, { timeout: 60000 }); await p.waitForTimeout(server ? 500 : 1000); return p;      // a tap before the buttons work is lost: beside other checks the page needs longer
  };
  return { url, page, close: async () => { await b.close(); if (server) server.close(); } };
};
/** Ready cube number n (from 0) of the page's list, and its first step. */
exports.ready = async (p, n) => { await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(n).click(); await p.waitForSelector('#guide:not([hidden])'); };
/** A new cube was started: over the introduction that it begins with (#230), to its first page. */
exports.begun = async p => { await p.waitForSelector('#guide.taught:not([hidden])'); await p.click('#beside button'); await p.waitForSelector('#guide:not(.taught):not([hidden])'); await p.waitForFunction(() => /^#cube=/.test(location.hash)); };
/** To the next step: while the page speaks Next is off, so Pause first. */
exports.next = p => p.evaluate(async () => {
  const $ = id => document.getElementById(id), at = () => JSON.parse(localStorage.getItem('2x2x3')).at, was = at(); let tapped = false;      // one tap: the turns of the page come first (issue 157)
  for (let k = 0; at() === was; k++) { if (k > 2500) throw new Error('Next does not work'); if (tapped) { /* wait */ } else if (!$('next').disabled) { tapped = true; $('next').click(); } else if (!$('pause').disabled && /^(Pause|השהיה|עצירה)/.test($('pause').getAttribute('aria-label') || $('pause').textContent)) $('pause').click(); await new Promise(r => setTimeout(r, 10)); }
});
/** A sound without a tone, short unless `seconds` says more, stands in for every clip, in both languages, also before the voice is there. Before the first tap, then a reload. */
exports.clips = async (p, seconds = .15) => {
  const { sentences } = await import('../build/voice_list.mjs'), { CASES } = await import('./solve.mjs'), list = Object.fromEntries(sentences(CASES).map((t, i) => [t, i + '.m4a'])), n = Math.round(8000 * seconds), wav = Buffer.alloc(44 + n * 2);
  wav.write('RIFF', 0); wav.writeUInt32LE(36 + n * 2, 4); wav.write('WAVEfmt ', 8); wav.writeUInt32LE(16, 16); wav.writeUInt16LE(1, 20); wav.writeUInt16LE(1, 22); wav.writeUInt32LE(8000, 24); wav.writeUInt32LE(16000, 28); wav.writeUInt16LE(2, 32); wav.writeUInt16LE(16, 34); wav.write('data', 36); wav.writeUInt32LE(n * 2, 40);
  await p.route(/voice\/(he\/)?index\.json/, r => r.fulfill({ json: list })); await p.route(/\.m4a/, r => r.fulfill({ contentType: 'audio/wav', body: wav })); await p.reload(); await p.waitForFunction(() => document.getElementById('choose').onclick); await p.waitForTimeout(500);
};
