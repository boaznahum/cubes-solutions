// For the browser tests: pages of the app, of this checkout or of the site.  const { open } = require('./site.cjs');  const app = await open(address), p = await app.page(390, 664);      address: 'live', any https address, or nothing: this checkout
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), PHOTOS = path.join(ROOT, 'tools/bandaged-3x3-tiles/photos'), TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json', '.m4a': 'audio/mp4' };
exports.photos = set => ['white', 'yellow', 'red', 'orange', 'green', 'blue'].map(c => path.join(PHOTOS, `${set}-${c}.jpg`));
const LIVE = exports.LIVE = 'https://boaznahum.github.io/cubes-solutions/apps/bandaged-3x3-tiles/';
/** The files of a folder as a server gives them. from(): which folder now. keep: a browser may keep them for 10 minutes, as on the site. */
exports.serve = async (from = () => ROOT, keep = false) => {
  const server = http.createServer((q, r) => { const url = decodeURIComponent(q.url.split(/[?#]/)[0]), f = path.join(from(), url.endsWith('/') ? url + 'index.html' : url); if (!f.startsWith(from()) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
    const b = fs.readFileSync(f), tag = `"${require('crypto').createHash('sha1').update(b).digest('hex')}"`, head = { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream', ...(keep ? { 'cache-control': 'max-age=600', etag: tag } : {}) }; if (keep && q.headers['if-none-match'] === tag) { r.writeHead(304, head); return r.end(); } r.writeHead(200, head); r.end(b); });
  await new Promise(r => server.listen(0, r)); return { server, url: `http://localhost:${server.address().port}/apps/bandaged-3x3-tiles/` };
};
/** The app has started, and the cube of the guide is there */
exports.ready = p => p.waitForFunction(() => document.getElementById('lang').textContent && document.getElementById('hand').childElementCount, null, { timeout: 60000 });
exports.open = async address => {
  let url = address === 'live' ? LIVE : address, server = null; if (!url) ({ server, url } = await exports.serve());
  const browser = await chromium.launch();
  /** A page of this size; errors: what went wrong in it. o: more for the browser's context; hash: the end of the address; before(p): before the page is opened. voice: the speaker is off in the tests, they don't wait for clips; true: on, as for a reader; 'empty': on, and no sentence has a clip */
  const page = async (width = 390, height = 664, { hash = '', before = null, voice = false, ...o } = {}) => { const p = await (await browser.newContext({ viewport: { width, height }, hasTouch: true, isMobile: true, ...o })).newPage(); p.errors = []; p.on('pageerror', e => p.errors.push(String(e))); p.on('response', r => r.status() >= 400 && p.errors.push(r.status() + ' ' + r.url())); if (!voice) await p.addInitScript(() => { try { const k = 'bandaged-3x3-tiles-sound'; if (!localStorage.getItem(k)) localStorage.setItem(k, JSON.stringify({ time: 1, on: false })); } catch { /* an empty frame has no storage */ } }); if (voice === 'empty') await p.route('**/voice/**/index.json*', r => r.fulfill({ json: {} })); if (before) await before(p); await p.goto(url + hash); await exports.ready(p); return p; };
  return { page, url, browser, close: async () => { await browser.close(); server?.close(); } };
};
