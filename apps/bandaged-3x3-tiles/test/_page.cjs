// For the browser tests: a server of the repository, with the guide's cube.json made by test/solved.py while the guide has none yet.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const ROOT = path.join(__dirname, '../../..'), PHOTOS = path.join(ROOT, 'tools/bandaged-3x3-tiles/photos'), TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json' };
exports.photos = set => ['white', 'yellow', 'red', 'orange', 'green', 'blue'].map(c => path.join(PHOTOS, `${set}-${c}.jpg`));
exports.open = async () => {
  const solved = execFileSync('python3', [path.join(__dirname, 'solved.py')]), server = http.createServer((q, r) => { const url = decodeURIComponent(q.url.split(/[?#]/)[0]), f = path.join(ROOT, url.endsWith('/') ? url + 'index.html' : url); fs.readFile(f, (e, b) => { if (e && url.endsWith('bandaged-3x3-tiles/cube.json')) { r.writeHead(200, { 'content-type': 'application/json' }); return r.end(solved); } r.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : b); }); }).listen(0);
  const browser = await chromium.launch(), URL = `http://localhost:${server.address().port}/apps/bandaged-3x3-tiles/`;
  /** A page of this size; errors: what went wrong in it */
  const page = async (width = 390, height = 664, o = {}) => { const p = await (await browser.newContext({ viewport: { width, height }, hasTouch: true, isMobile: true, ...o })).newPage(); p.errors = []; p.on('pageerror', e => p.errors.push(String(e))); p.on('console', m => m.type() === 'error' && p.errors.push(m.text())); p.on('response', r => r.status() >= 400 && p.errors.push(r.status() + ' ' + r.url())); await p.goto(URL + (o.hash || '')); await p.waitForFunction(() => document.getElementById('lang').textContent); return p; };
  return { page, URL, close: async () => { await browser.close(); server.close(); } };
};
