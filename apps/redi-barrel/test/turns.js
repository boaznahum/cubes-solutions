// The page of test/turns.cjs, and for the eye: turns.html: all 16 turns in five moments each; #U or #D: only the corners of the top or the bottom; #whole: the whole barrel turned and turned over; #sides: mixed barrels with outlines and the hidden sides; #play: one barrel that turns
import { Barrel, CORNERS, PLACES, ROTATIONS } from '../src/barrel.js';
import { Drawing, motion } from '../src/draw.js';
import { scramble } from '../src/bank.js';
import { ids, scene } from '../src/render.js';
const all = document.getElementById('all'), q = location.hash.slice(1), numbers = seed => () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }, mixed = seed => scramble(numbers(seed));
function put(row, text, barrel, marks = [], t = null, sides = '') { const f = document.createElement('figure'), c = document.createElement('canvas'), d = new Drawing(c); d.sides = sides; f.append(c, document.createElement('br'), text); row.append(f); d.show(barrel, marks, t); return d; }
const row = name => { const r = document.createElement('div'), b = document.createElement('b'); r.className = 'row'; b.textContent = name; r.append(b); all.append(r); return r; };
const O = at => ({ at, colour: 'orange' }), C = at => ({ at, colour: 'cyan' });
if (q === 'play') { document.body.className = 'wide'; const d = put(row(''), '', new Barrel()), b = mixed(7); (async () => { for (;;) for (const c of CORNERS) for (const m of [c, c + "'"]) await d.play(b, [m]); })(); }
else if (q === 'sides') {
  document.body.className = 'wide';
  let r = row('solved'); put(r, 'two outlines', new Barrel(), [O('UF'), C('FL')]); put(r, 'back and bottom', new Barrel(), [O('DB'), C('BL')], null, 'BD');
  r = row('mixed'); put(r, 'two outlines', mixed(5), [O('FL'), C('UL')]); put(r, 'back and bottom', mixed(5), [O('DB'), C('DF')], null, 'BD');
  r = row('grey'); const d = put(r, 'the end at the top matters', mixed(9)); d.matters = p => p[0] === 'U'; d.again(); put(r, 'turning, with outlines', mixed(9), [O('FR'), C('UR')], { ...motion('UFR'), angle: -1 });
} else if (q === 'whole') for (const [m, b] of [['y', new Barrel()], ['yi', mixed(9)], ['y2', new Barrel()], ['flip', new Barrel()], ['flip', mixed(9)]]) { const r = row(m), t = motion(m); for (const f of [0, .25, .5, .75, 1]) put(r, `${Math.round(f * 100)} %`, b, [O('UF'), C('FL')], { ...t, angle: t.angle * f }); }
else if (q !== 'none') for (const c of CORNERS.filter(p => !q || p[0] === q)) for (const m of [c, c + "'"]) { const r = row(m), t = motion(m); for (const f of [0, .25, .5, .75, 1]) put(r, `${Math.round(f * 120)}°`, new Barrel(), [], { ...t, angle: t.angle * f }); }
/** What is drawn against the labels of barrel.py: piece * 4 + part, or black, or -1. A point counts only where all its neighbours there show the same: the edges fall on other dots. */
window.compare = (ask, { size, scale, black, pieces }) => {
  const S = scene(), t = motion(ask.move), b = new Barrel(PLACES.map(p => ROTATIONS.findIndex(r => r.join() === ask.how[p].join()))); S.start(size, size, scale, size / 2, size / 2);
  const at = ids(S, size, size, b, { ...t, angle: t.angle * ask.part }), L = ask.labels; let count = 0, other = 0, example = null;
  for (let y = 1; y < size - 1; y++) for (let x = 1; x < size - 1; x++) {
    const v = L[y * size + x]; if ([-1, 0, 1].some(i => [-1, 0, 1].some(j => L[(y + i) * size + x + j] !== v))) continue;
    const a = at(x + .5, y + .5), mine = !a ? -1 : a.part === 3 ? black : pieces.indexOf(a.piece) * 4 + a.part; if (v < 0 && mine < 0) continue;
    count++; if (mine !== v) { other++; example ||= { x, y, app: a, guide: v < 0 ? 'nothing' : v === black ? 'black' : [pieces[v >> 2], v & 3] }; }
  }
  return { all: count, other, example };
};
window.ready = true;
