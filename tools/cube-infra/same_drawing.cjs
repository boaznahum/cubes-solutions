// Is a puzzle drawn exactly as before, point by point? For code of the drawing that only moves (#140). Two checkouts, every app: outlines that come, go and flash, arrows of every kind, turns, small pictures, a tap on every spot,
// and the pictures after the phone took the canvas away. The clock is not the computer's: each picture is made at the same moment in both.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/same_drawing.cjs OLD_CHECKOUT [APP ...] [--out DIR: the last picture of each part, old and new]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const args = process.argv.slice(2), o = args.indexOf('--out'), out = o < 0 ? null : args.splice(o, 2)[1], [old, ...only] = args, ROOTS = { old: path.resolve(old), new: path.join(__dirname, '../..') }, TYPE = { js: 'text/javascript', html: 'text/html', json: 'application/json', css: 'text/css' };
const O = 'orange', C = 'cyan';
// a, b: two lists of outlines; moves; arrows: what grow() takes
const APPS = {
  'beginner-3x3': { a: [{ at: 'DFL', colour: O }, { at: 'UR', colour: C, trip: true }], b: [{ at: 'UFR', colour: O }, { at: 'UR', colour: C, trip: true }, { at: 'UF', colour: C, rides: true }, { at: 'DBL', colour: O }], moves: ['R', "U'", 'F2', 'y', "R'"],
    arrows: [[['swap', 'UF', 'UB']], [['round', 'UF', 'UR', 'UB']], [['in', 1], ['pop']], [['in', -1]], [['layer', 'R', 'UFR']], [['layer', "U'", null]], [['roll', 'UF', 'F'], ['drop', 'UR', 'R']]] },
  '2x2': { a: [{ at: 'DFL', colour: O }, { at: 'UFL', colour: C }], b: [{ at: 'UFR', colour: O }, { at: 'UFL', colour: C }, { at: 'DBL', colour: O }], moves: ['R', "U'", 'F2', 'y', "R'"], arrows: [[['round', 'UFL', 'UBR', 'UBL']], [['swap', 'UFL', 'UFR']], [['swap', 'UFL', 'UBR']], [['layer', 'R', 'UFR']], [['roll', 'UFR', 'F']]] },
  skewb: { a: [{ at: 'DLF', colour: O }, { at: 'F', colour: C }], b: [{ at: 'URF', colour: O }, { at: 'F', colour: C }, { at: 'DLB', colour: O }], moves: ['R', "L'", 'y', 'y2'], arrows: [[['turn', 'R']], [['turn', "L'"]], [['hands', 'y']], [['hands', 'side']], [['centre', 'U', 'F']], [['centre', 'B', 'U']]] },
  'bandaged-5x5-step2': { a: [{ place: 'F14 F24', colour: O }, { place: 'U55', colour: C }], b: [{ place: 'R11', colour: O }, { place: 'U55', colour: C }, { place: 'F33', colour: 'red' }, { place: 'L33', colour: 'purple' }], moves: ['R', "Uw'", 'F2', 'y'],
    arrows: [[['turn', 'R']], [['turn', "U'"]], [['turn', 'F']], [['to', 'F22', 'U42']], [['tile', 'F14 F24', 'U44 U54']], [['swap', 'U53', 'U13']], [['round', 'U53', 'U35', 'U13']], [['in', 1], ['pop']], [['roll', 'F13', 'U53'], ['drop', 'R13', 'U35']]] },
  'polaris-cube': { a: [{ piece: 'star:F', colour: O }], b: [{ piece: 'corner:URF', colour: O }, { place: 'U', colour: C }], moves: [{ kind: 'turn', what: 'URF' }, { kind: 'cube', what: 90 }], arrows: [{ kind: 'turn', what: 'URF' }, { kind: 'twist', what: "DRF'" }, { kind: 'all', what: 60 }, { kind: 'cube', what: 90 }], start: { kind: 'all', what: 60 } },
};
const page = async ([app, { a, b, moves, arrows, start }, keep]) => {
  // the clock of the page: it goes on only when everything waits
  let now = 1000, n = 0; const queue = []; performance.now = () => now; const real = MessageChannel;
  window.setTimeout = (f, ms = 0) => { queue.push([now + Math.max(0, +ms || 0), ++n, f]); return n; }; window.clearTimeout = i => { const k = queue.findIndex(q => q[1] === i); if (k >= 0) queue.splice(k, 1); }; window.requestAnimationFrame = f => setTimeout(() => f(now), 1000 / 60);
  const rest = () => new Promise(r => { const c = new real(); c.port1.onmessage = r; c.port2.postMessage(0); }), run = async what => { let done = false; const p = Promise.resolve(what).finally(() => { done = true; }); p.catch(() => {}); await rest(); while (!done) { if (!queue.length) throw new Error('nothing goes on'); queue.sort((x, y) => x[0] - y[0] || x[1] - y[1]); const [t, , f] = queue.shift(); now = Math.max(now, t); f(); await rest(); } return p; };
  const m = await import('./src/cube.js'), { Drawing } = await import('./src/draw.js'), log = [], shots = {}, S = m.SOLVED;
  const cube = m.solved ? (start ? m.step(m.solved(), start).next : m.solved()) : S ? new m.Cube(S) : new m.Cube(Object.fromEntries(m.CELLS.map(id => [id, { F: 'B', R: 'R', B: 'G', L: 'O', U: 'Y', D: 'W' }[id[0]]])), [['F14', 'F24']]);
  const make = (w, small) => { const c = document.createElement('canvas'); c.style.cssText = `width:${w}px;${m.solved ? `height:${w}px;` : ''}display:block`; document.body.append(c); const d = new Drawing(c, small); d.name = small ? 'small' : 'big'; if (m.solved) d.faces = ['L']; return d; };
  const hash = d => { const p = d.g.getImageData(0, 0, d.el.width, d.el.height).data, w = new Uint32Array(p.buffer); let h = 2166136261, inked = 0; for (const v of w) { h = Math.imul(h ^ v, 16777619); if (v) inked++; } return `${d.el.width}x${d.el.height} ${inked} ${h >>> 0}`; };
  let part = ''; for (const k of ['show', 'mix']) { const f = Drawing.prototype[k]; if (f) Drawing.prototype[k] = function (...l) { const r = f.apply(this, l); log.push(`${part} ${k} ${this.name} ${Math.round((now - from) * 1000)} ${hash(this)}`); if (keep) shots[part] = [this, null]; return r; }; }
  let from = 0; const does = async (name, what) => { part = name; from = now; const r = await run(what()); log.push(`${part} end ${Math.round((now - from) * 1000)} ${typeof r === 'boolean' ? r : ''}`); if (keep && shots[part]) shots[part] = shots[part][0].el.toDataURL(); };
  const d = make(app === 'polaris-cube' ? 200 : 300), few = app === 'polaris-cube';
  await does('still', () => d.show(cube, a)); await does('fade', () => d.fade(cube, a, b, few ? 100 : 300)); d.rate = 3; await does('fade fast', () => d.fade(cube, b, [], 300)); d.rate = 1;
  for (const l of arrows) { await does('arrow ' + JSON.stringify(l), () => d.grow(cube, a, l, few ? 90 : 200)); d.arrows = []; }
  const flash = d.glow ? 'glow' : 'flash', end = () => now > from + 500, held = () => now > from + 200 && now < from + 300; await does('flash', () => d[flash](cube, b, 'cyan', end, held));
  if (d.glow) await does('its own flash', () => d.flash(cube, b, 'cyan', new Promise(r => setTimeout(r, 700)), held));
  if (few) { let c = cube; for (const x of moves) { await does('turn ' + JSON.stringify(x), () => d.play(c, x, a, ['L'])); c = m.step(c, x).next; } } else await does('turns', () => d.play(cube, moves, b));
  await does('stopped', () => { const p = d.fade(cube, a, b, 300); setTimeout(() => d.stop(), 90); return p; });
  d.matters = few ? q => q.startsWith('star') : (x, colour) => colour === 'W'; await does('grey', () => d.show(cube, a)); d.matters = null; if (app.startsWith('bandaged')) { d.pale = 'white'; await does('pale', () => d.show(cube, a)); d.pale = null; }
  const s = make(90, true); await does('small', () => s.show(cube, a.slice(0, 1)));
  if (d.squareAt) { part = 'tap'; const hit = []; for (let y = 4; y < 306; y += 7) for (let x = 4; x < 300; x += 7) hit.push(d.squareAt(x, y)); log.push('tap ' + hit); }
  if (app.startsWith('bandaged')) { const { flat } = await import('./src/draw.js'), c = document.createElement('canvas'); c.style.width = '150px'; document.body.append(c); flat(c, cube, 'F'); log.push('flat ' + hash({ el: c, g: c.getContext('2d') })); c.width = 0; window.one = c; }
  // the phone empties every canvas, and the page comes back; then it also takes the WebGL away
  const wait = ms => new Promise(r => setTimeout(r, ms)), empty = () => { for (const x of [d, s]) x.g.clearRect(0, 0, x.el.width, x.el.height); }; empty(); await does('back in the page', () => { dispatchEvent(new Event('pageshow')); return wait(20); }); log.push(`back ${hash(d)} ${hash(s)}`); if (window.one) log.push('flat again ' + hash({ el: one, g: one.getContext('2d') }));
  const { scene } = await import('./src/render.js'), gl = scene(); empty(); gl.g.getExtension('WEBGL_lose_context').loseContext(); for (let i = 0; i < 50; i++) await rest(); await does('picture lost', () => wait(600)); log.push(`lost ${hash(d)} ${hash(s)} ${scene() !== gl}`);
  return { log, shots };
};
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const [app, what] of Object.entries(APPS).filter(([a]) => !only.length || only.includes(a))) for (const [how, set] of Object.entries({ light: { viewport: { width: 400, height: 900 } }, 'dark, 2 points': { viewport: { width: 400, height: 900 }, deviceScaleFactor: 2, colorScheme: 'dark' } })) {
    if (app === 'polaris-cube' && how !== 'light') continue;      // a second for each picture without a graphics card
    const got = {}; for (const [k, root] of Object.entries(ROOTS)) {
      const site = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) { r.setHeader('content-type', 'text/html'); return r.end('<!DOCTYPE html><html lang="en"><body style="margin:0"></body></html>'); } fs.readFile(f, (e, d) => { r.statusCode = e ? 404 : 200; r.setHeader('content-type', TYPE[f.split('.').pop()] || 'application/octet-stream'); r.end(d); }); }).listen(0);
      const p = await b.newPage(set); await p.goto(`http://localhost:${site.address().port}/apps/${app}/`); got[k] = await p.evaluate(page, [app, what, !!out]).catch(e => ({ log: ['ERROR ' + e.message], shots: {} })); await p.close(); site.close();
      if (out) for (const [n, url] of Object.entries(got[k].shots)) if (typeof url === 'string') { fs.mkdirSync(out, { recursive: true }); fs.writeFileSync(path.join(out, `${app} ${how} ${n.replace(/[^\w]+/g, '-')} ${k}.png`), Buffer.from(url.split(',')[1], 'base64')); }
    }
    const x = got.old.log, y = got.new.log, at = x.findIndex((l, i) => l !== y[i]), error = [...x, ...y].find(l => l.startsWith('ERROR')), same = at < 0 && x.length === y.length && !error; if (!same) bad++;
    console.log(same ? `ok: ${app}, ${how}: ${x.filter(l => / (show|mix) /.test(l)).length} pictures, all the same` : `WRONG: ${app}, ${how}: ${error || ''} ${x.length} and ${y.length} lines, the first other one:\n  old ${String(x[at] ?? x[y.length]).slice(0, 300)}\n  new ${String(y[at] ?? y[x.length]).slice(0, 300)}`);
  }
  await b.close(); process.exit(+!!bad);
})();
