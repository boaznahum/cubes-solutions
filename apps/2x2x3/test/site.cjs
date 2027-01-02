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
/** Six drawn photos of these faces (row by row, a side upright), each on a table, turned a little and by some quarters: for setInputFiles. */
const RGB = { Y: '#ecde32', W: '#e2e0de', B: '#2864cd', G: '#32a550', R: '#c32834', O: '#f47d26' };
const drawn = exports.drawn = (p, faces) => p.evaluate(({ faces, RGB }) => faces.map((f, i) => { const c = document.createElement('canvas'), long = f.length > 4; c.width = 600; c.height = 800; const g = c.getContext('2d'); g.fillStyle = ['#b08d62', '#c9c2b8', '#7d8f7c'][i % 3]; g.fillRect(0, 0, 600, 800); g.translate(300 + i * 9, 390 - i * 7); g.rotate((i - 2.5) * .07 + i % 4 * Math.PI / 2); g.fillStyle = '#17181a'; g.beginPath(); g.roundRect(-160, long ? -240 : -160, 320, long ? 480 : 320, 20); g.fill(); f.forEach((x, k) => { g.fillStyle = RGB[x]; g.beginPath(); g.roundRect(k % 2 ? 6 : -146, (k >> 1) * 154 - (long ? 226 : 146) + (long ? 2 : 0), 140, 140, 18); g.fill(); }); return c.toDataURL('image/png').split(',')[1]; }), { faces, RGB }).then(l => l.map((b, i) => ({ name: `${i}.png`, mimeType: 'image/png', buffer: Buffer.from(b, 'base64') })));
/** The same of a mixed cube whose photos fit two cubes, so that the page asks which. */
exports.twoFit = async p => {
  const { Cube, SOLVED } = await import('../src/cube.js'), { assemble } = await import('../src/assemble.js'), { scramble } = await import('./solve.mjs'), num = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const faces = c => [...'UDFBRL'].map(f => ['11', '12', '21', '22', '31', '32'].slice(0, 'UD'.includes(f) ? 4 : 6).map(k => c[f + k])); let c, k = 0; do c = new Cube(SOLVED).turn(scramble(++k)).colours; while (assemble(faces(c).map(f => ({ cols: 2, squares: f.map(x => num(RGB[x])) }))).cubes?.length !== 2);
  return drawn(p, faces(c));
};
