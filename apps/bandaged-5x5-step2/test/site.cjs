// For the tests that look at the app from outside, as a reader does: the page of this checkout, another copy, or the one on the site.   (from the beginner 3x3 app)
//   const { open } = require('./site.cjs');  const { url, page, close } = await open(address);      address: 'live', any https address, or nothing: this checkout (ROOT=DIR: another copy of the repository)
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = process.env.ROOT ? path.resolve(process.env.ROOT) : path.join(__dirname, '../../..');
const APP = 'apps/bandaged-5x5-step2/', LIVE = 'https://boaznahum.github.io/cubes-solutions/' + APP, KEEP = 'bandaged-step2', TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', svg: 'image/svg+xml', json: 'application/json' };
exports.LIVE = LIVE; exports.root = root;
/** The clips are .m4a, which the test browser can't play: a silence of so many seconds stands in for each. */
const silence = seconds => { const n = Math.round(8000 * seconds), b = Buffer.alloc(44 + n * 2); b.write('RIFF', 0); b.writeUInt32LE(36 + n * 2, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22); b.writeUInt32LE(8000, 24); b.writeUInt32LE(16000, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 2, 40); return b; };
exports.open = async address => {
  let url = address === 'live' ? LIVE : address, server = null;
  if (!url) {
    server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
    await new Promise(r => server.listen(0, r)); url = `http://localhost:${server.address().port}/${APP}`;
  }
  const b = await chromium.launch(server || !process.env.HTTPS_PROXY ? {} : { proxy: { server: process.env.HTTPS_PROXY } });
  /** The page has started: its buttons do something. */
  const started = p => p.waitForFunction(() => document.getElementById('choose')?.onclick, null, { timeout: 20000 });
  /** A phone that has never seen the page. errors: what went wrong in it. clip: seconds of each clip. */
  const page = async (query = '', look = devices['iPhone 13'], clip = 0) => {
    const p = await (await b.newContext(look)).newPage(); p.errors = []; p.on('pageerror', e => p.errors.push(e.message)); p.on('response', r => { if (r.status() >= 400) p.errors.push(`${r.status()} ${r.url()}`); });
    if (typeof clip === 'function') { await clip(p); clip = 0; }      // as the shared tests ask: what to do before the page opens
    if (clip) { const body = silence(clip); await p.route(/\.m4a$/, r => r.fulfill({ contentType: 'audio/wav', body })); }
    // played: the clips that were asked for; media: the one player
    if (process.env.PLAIN) await p.addInitScript(() => { const get = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (kind, ...more) { return /webgl/.test(kind) ? null : get.call(this, kind, ...more); }; });      // PLAIN=1: the flat drawing (src/plain.js), much faster on a computer without a graphics card
    await p.addInitScript(() => { window.played = []; const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { window.media = this; if (/m4a$/.test(this.src)) window.played.push(this.src); return play.call(this); }; });
    await p.goto(url + query); await started(p); return p;
  };
  return { url, page, started, close: async () => { await b.close(); if (server) server.close(); } };
};
/** What the page keeps: the cube, the way, the step. */
exports.kept = p => p.evaluate(k => JSON.parse(localStorage.getItem(k)), KEEP);
/** Ready cube number n (from 0) of the page's list, and its first step. */
exports.ready = async (p, n) => { await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(n).click(); await p.waitForSelector('#guide:not([hidden])'); };
/** To the next step: while the page speaks Next is off, so Pause first. */
exports.next = p => p.evaluate(async key => {
  const $ = id => document.getElementById(id), at = () => JSON.parse(localStorage.getItem(key)).at, was = at();
  for (let k = 0; at() === was; k++) { if (k > 400) throw new Error('Next does not work'); if (!$('next').disabled) $('next').click(); else if (!$('pause').disabled && /^(Pause|השהיה|עצירה|הפסקה)/.test($('pause').textContent)) $('pause').click(); await new Promise(r => setTimeout(r, 10)); }
}, KEEP);

// ---- made-up photos of a cube: flat faces with black lines on a table
/** The six faces of ready cube n: {letters: 25 colours, joins: pairs of squares that are one long tile}, and the cube itself. change: {square: colour}. */
exports.facesOf = (p, n, change = {}) => p.evaluate(async ([n, change]) => {
  const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { ready } = await load('bank.js'), { pieceOf } = await load('cube.js'), cube = ready((await (await fetch('cubes.json')).json())[n]);
  while (cube.colours.F33 !== 'B') cube.turn('y');      // as a cube from photos is held
  const c = { ...cube.colours, ...change }, k = id => (id[1] - 1) * 5 + +id[2] - 1, joins = {};
  for (const [a, b] of cube.tiles) for (const x of pieceOf(a)) for (const y of pieceOf(b)) if (x[0] === y[0]) (joins[x[0]] = joins[x[0]] || new Set()).add([k(x), k(y)].sort((a, b) => a - b).join());
  return { colours: c, tiles: cube.look(), faces: [...'UDFBRL'].map(f => ({ letters: [1, 2, 3, 4, 5].flatMap(r => [1, 2, 3, 4, 5].map(k => c[f + r + k])).join(''), joins: [...(joins[f] || [])].map(t => t.split(',').map(Number)) })) };
}, [n, change]);
/** light: for each photo how strong its red, green and blue are (1 = plain light). */
exports.photosOf = (p, faces, light = []) => p.evaluate(([faces, light]) => faces.map(({ letters, joins }, n) => {
  const c = document.createElement('canvas'), g = c.getContext('2d'), C = { Y: [228, 223, 53], W: [220, 218, 216], B: [90, 164, 216], G: [47, 159, 80], R: [189, 47, 69], O: [238, 122, 44] }, q = light[n] || [1, 1, 1], u = 118;
  const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }, back = v => { v = Math.min(1, v); return Math.round(255 * (v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055)); }, ink = rgb => `rgb(${rgb.map((v, k) => back(lin(v) * q[k])).join()})`;
  c.width = 900; c.height = 1200; g.fillStyle = ink([168, 154, 134]); g.fillRect(0, 0, 900, 1200); g.translate(450, 600); g.rotate((n - 2.5) * .03 + (n % 4) * Math.PI / 2);
  g.fillStyle = ink([26, 26, 28]); g.fillRect(-302, -302, 604, 604); const box = (a, b) => { const [r, k, R, K] = [Math.floor(a / 5), a % 5, Math.floor(b / 5), b % 5]; g.fillRect(-295 + k * u + 8, -295 + r * u + 8, (K - k + 1) * u - 16, (R - r + 1) * u - 16); };
  [...letters].forEach((x, i) => { g.fillStyle = ink(C[x]); box(i, i); }); for (const [a, b] of joins) { g.fillStyle = ink(C[letters[a]]); box(a, b); }
  return c.toDataURL('image/png').split(',')[1];
}), [faces, light]).then(l => l.map((b, i) => ({ name: `${i + 1}.png`, mimeType: 'image/png', buffer: Buffer.from(b, 'base64') })));
/** A cube turned at random from the solved one, as no bandaged turn forbids it: its six faces, as facesOf gives them. */
exports.scrambled = p => p.evaluate(async () => {
  const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { ready } = await load('bank.js'), { Cube, CELLS, pieceOf } = await load('cube.js'), C = { F: 'B', R: 'R', B: 'G', L: 'O', U: 'Y', D: 'W' }, tiles = [...'FRBL'].flatMap(f => [1, 2, 3, 4, 5].map(k => [`${f}1${k}`, `${f}2${k}`]));
  const cube = new Cube(Object.fromEntries(CELLS.map(id => [id, C[id[0]]])), tiles); let s = 5, n = 0; const rnd = k => { s = (s * 48271) % 2147483647; return s % k; };
  for (let t = 0; t < 4000 && n < 80; t++) { const m = ['U', 'D', 'F', 'B', 'R', 'L', 'Uw', 'Dw', 'Fw', 'Bw', 'Rw', 'Lw'][rnd(12)] + ['', "'", '2'][rnd(3)]; if (!cube.blocked(m)) { cube.turn(m); n++; } }
  const c = cube.colours, k = id => (id[1] - 1) * 5 + +id[2] - 1, joins = {}; for (const [a, b] of cube.tiles) for (const x of pieceOf(a)) for (const y of pieceOf(b)) if (x[0] === y[0]) (joins[x[0]] = joins[x[0]] || new Set()).add([k(x), k(y)].sort((a, b) => a - b).join());
  return { colours: c, faces: [...'UDFBRL'].map(f => ({ letters: [1, 2, 3, 4, 5].flatMap(r => [1, 2, 3, 4, 5].map(k => c[f + r + k])).join(''), joins: [...(joins[f] || [])].map(t => t.split(',').map(Number)) })) };
});
/** Next, until the page has nothing more to say: {title, colours: the cube at the end, steps}. way: quick = Advanced, learn = Step by step, null = as it is */
exports.toTheEnd = async (p, way = 'quick') => {
  await p.waitForTimeout(300); const skip = p.locator('#beside button', { hasText: /^(Skip intro|לדלג על ההיכרות)$/ }); if (await skip.count() && await skip.first().isVisible()) { await skip.first().click(); await p.waitForTimeout(300); }      // a new cube begins with the introduction (#230)
  if (way) await p.click(`[data-way=${way}]`);
  return p.evaluate(async key => {
    const $ = id => document.getElementById(id), keep = () => JSON.parse(localStorage.getItem(key)), t0 = performance.now(); let still = 0;
    while (performance.now() - t0 < 900000) {      // (without a graphics card each picture takes a while)
      const was = keep().at; if (!$('next').disabled) $('next').click(); else if (/^(Pause|השהיה|עצירה|הפסקה)/.test($('pause').textContent) && !$('pause').disabled) $('pause').click();
      await new Promise(r => setTimeout(r, 5)); still = keep().at === was ? still + 1 : 0; if (still > 60) break;
    }
    const k = keep(), sorted = [...'BDFLRU'].flatMap(f => [1, 2, 3, 4, 5].flatMap(r => [1, 2, 3, 4, 5].map(c => f + r + c))), all = k.look.slice(-150);      // look: the title and the colours of B11, B12, ... U55
    return { title: $('title').textContent.trim(), steps: k.at, colours: Object.fromEntries(sorted.map((id, i) => [id, all[i]])) };
  }, KEEP);
};
/** How far the guide's steps are done, by the cube alone, with yellow on top or at the bottom. */
exports.done = c => {
  const row = (f, r) => [1, 2, 3, 4, 5].map(k => c[`${f}${r}${k}`]), one = (l, x) => l.every(v => v === x), all = f => Object.keys(c).filter(id => id[0] === f).every(id => c[id] === 'Y'), under = all('D'), yellow = under || all('U');
  const tiles = f => (under ? [5, 4] : [1, 2]).every(r => one(row(f, r), c[f + '33'])), nine = f => ['11', '13', '15', '31', '33', '35', '51', '53', '55'].every(k => c[f + k] === c[f + '33']);
  return { 'steps 3 and 4': yellow && [...'FRBL'].every(tiles), 'step 5': yellow && [...'FRBLUD'].every(nine), 'step 6': [...'FRBLUD'].every(f => Object.keys(c).every(id => id[0] !== f || c[id] === c[f + '33'])) };
};
/** Adds the photos; what the page says then, and whether it lets the reader start. */
exports.shown = async (p, photos) => {
  await p.setInputFiles('#files', photos); await exports.readAll(p, 6);
  return p.evaluate(() => { const at = ['photos', 'which', 'check'].map(x => document.getElementById(x)).find(x => x && !x.hidden) || document.querySelector('main'), yes = document.getElementById('yes'); return { screen: at.id, text: at.innerText.replace(/\s+/g, ' '), says: [...document.querySelectorAll('[role=alert]')].map(x => (x.offsetParent ? x.textContent : '')).join(' ').trim(), start: at.id === 'check' && !yes.hidden && !yes.disabled }; });
};
/** Waits until n photos are read. */
exports.readAll = async (p, n) => { await p.waitForFunction(n => document.querySelectorAll('#thumbs > div').length === n && !document.getElementById('problem').classList.contains('busy') && !/^Reading/.test(document.getElementById('problem').textContent) && !document.getElementById('warn').classList.contains('clock'), n, { timeout: 90000 }); await p.waitForTimeout(400); };
/** "Yes, start": the cube that the page goes on with. {colours, tiles: the 8 long tiles of step 2} */
exports.taken = async p => { await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); return exports.kept(p); };
/** Where square id is on "Is this your cube?" (from the left top corner of the canvas), by the drawing's own geometry; and a tap on it. */
const spot = (p, id) => p.evaluate(async id => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing } = await load('draw.js'), { PLACE, SPIN } = await load('cube.js'), e = document.getElementById('checkCube'), d = new Drawing(e); d.size(); const f = { L: [-4.6, 0, 0], B: [0, 0, -4.6], D: [0, -4.6, 0] }[id[0]] || [0, 0, 0], [x, y] = d.at(PLACE[id].map((v, i) => v + SPIN[id][i] * .5 + f[i])); return { x: x * e.clientWidth / e.width, y: y * e.clientWidth / e.width }; }, id);
exports.tap = async (p, id) => p.click('#checkCube', { position: await spot(p, id) });
/** What "Is this your cube?" says, after the sand clock (#67). */
exports.warned = async p => { await p.waitForFunction(() => !document.getElementById('warn').classList.contains('clock')); return p.textContent('#warn'); };
