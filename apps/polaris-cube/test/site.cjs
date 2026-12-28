// For the tests that look at the app from outside, as a reader does: the page of this checkout, or the one on the site.
//   const { open, rest, state } = require('./site.cjs');  const { url, page, close } = await open(address);      address: 'live', any https address, or nothing: this checkout
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..');
const LIVE = 'https://boaznahum.github.io/cubes-solutions/apps/polaris-cube/', TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', svg: 'image/svg+xml', json: 'application/json', m4a: 'audio/mp4' };
exports.LIVE = LIVE;
/** The files of a folder as a server gives them. from(): which folder now. keep: a browser may keep them for 10 minutes, as on the site. */
exports.serve = async (from, keep = false) => {
  const server = http.createServer((q, r) => {
    let f = path.join(from(), decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!f.startsWith(from()) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
    const data = fs.readFileSync(f), tag = `"${require('crypto').createHash('sha1').update(data).digest('hex')}"`, head = { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream', ...(keep ? { 'cache-control': 'max-age=600', etag: tag } : {}) };
    if (keep && q.headers['if-none-match'] === tag) { r.writeHead(304, head); return r.end(); } r.writeHead(200, head); r.end(data);
  });
  await new Promise(r => server.listen(0, r)); return { server, url: `http://localhost:${server.address().port}/apps/polaris-cube/` };
};
exports.open = async address => {
  let url = address === 'live' ? LIVE : address, server = null; if (!url) ({ server, url } = await exports.serve(() => root));
  const b = await chromium.launch({ args: ['--disable-audio-output'] });      // the clips play, but into nothing: the same on a computer with and without a sound card
  /** A phone that has never seen the page. at: '#turn': the live cube's screen; '': the first screen. errors: what went wrong in it. quick: a movement takes 10 ms, because a computer without a graphics card draws slowly. voice: the speaker is on, as for a new reader; the other tests read. before(p): before the page is opened. */
  const page = async (look = devices['iPhone 13'], { quick = true, at = '#turn', voice = false, before = null } = {}) => {
    const p = await (await b.newContext(look)).newPage(); p.errors = []; p.on('pageerror', e => p.errors.push(e.message)); p.on('response', r => { if (r.status() >= 400) p.errors.push(`${r.status()} ${r.url()}`); });
    if (!voice) await p.addInitScript(() => { try { localStorage.getItem('polaris-guided-sound') || localStorage.setItem('polaris-guided-sound', '{"on":false}'); } catch { /* keeps nothing */ } }); if (before) await before(p);
    await p.goto(url + at); await p.waitForFunction(live => live ? globalThis.polaris : globalThis.app, at === '#turn', { timeout: 60000 }); if (quick && at === '#turn') await p.evaluate(() => { polaris.ms = () => 10; }); return p;
  };
  return { url, page, close: async () => { await b.close(); if (server) server.close(); } };
};
/** Until nothing moves any more. */
exports.rest = p => p.waitForFunction(() => !polaris.busy, null, { timeout: 120000 });
/** The moves, are the corners twisted, and where all 38 pieces are, as one text. */
exports.state = p => p.evaluate(() => { const s = polaris.state(); return { moves: s.moves, open: s.open, pose: JSON.stringify(Object.values(s.pose).map(m => m.map(v => Math.round(v * 1e5) + 0))) }; });
/** Many buttons at the same moment. */
exports.press = (p, ...ids) => p.evaluate(ids => ids.forEach(i => document.getElementById(i).click()), ids);
/** Many buttons at the same moment, without the pictures on the way: a computer without a graphics card needs more than a second for one. At the end the cube is drawn. */
exports.quick = async (p, ...ids) => {
  await p.evaluate(() => { polaris.draw ||= polaris.show; polaris.show = () => {}; }); await exports.press(p, ...ids); await exports.rest(p);
  await p.evaluate(() => { polaris.show = polaris.draw; polaris.show(polaris.cube.pose); });
};
// A computer without a graphics card needs a second for a picture of the puzzle. With discs(p, url), before the page is opened, each piece is a disc; all the rest is the app's own.
const DISCS = `import { corner, on } from './cube.js';
export function scene() {}
export function draw(canvas, pose, { scale, x, y, yaw, pitch, only = null, mask = null, keep = false }) {
  const g = canvas.getContext('2d'), cam = camera(yaw, pitch), r = .12 * scale; if (!keep) g.clearRect(0, 0, canvas.width, canvas.height); g.fillStyle = mask ? '#fff' : '#777';
  for (const [q, m] of Object.entries(pose)) if (!only || only(q)) { const c = q.split(':')[0].match(/[A-Z]+$/)?.[0] || 'U', p = on(cam, on(m, AXIS[c] || corner(c))); g.beginPath(); g.arc(x + p[0] * scale * .7, y - p[1] * scale * .7, r, 0, 7); g.fill(); } return true; }`;
exports.discs = async (p, url) => { const lines = (await (await p.request.get(url + 'src/render.js')).text()).split('\n'), camera = lines.find(l => /^export (function|const) camera/.test(l)); await p.route('**/src/render.js*', r => r.fulfill({ contentType: 'text/javascript', body: `${lines.filter(l => l.startsWith('import ')).join('\n')}\n${camera}\n${DISCS}` })); };
