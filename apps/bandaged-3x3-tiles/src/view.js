// Which hidden faces the guiding draws, and how large the cube is then (#258, #268): only those that matter, and none when none does; they change only where a new corner begins. place() and its geometry are those of the 3x3 app (its src/view.js).
import { marks } from './guide.js';
import { kind } from './cube.js';
import { cubeAt } from './parts.js';
const HIDDEN = 'LBD', OUT = 2.75, C30 = Math.cos(Math.PI / 6);      // OUT: so far out the hidden faces float, as in render.js
/** What these outlines ask for: [[hidden faces, how many of them are needed]]. The corner that the page speaks of shows two of its colours, its place one, and an arrow that can't lie on the cube has its face. */
function asks(l) {
  const at = c => l.filter(m => m.colour === c).map(m => m.ids.filter(id => kind(id) === 'corner').map(id => id[0])).filter(f => f.length), low = f => f.filter(x => HIDDEN.includes(x)), pink = at('orange'), cyan = at('cyan'), need = (f, n) => [low(f), n - f.length + low(f).length];
  const both = pink.flatMap(a => cyan.filter(b => low(a).length === a.length || low(b).length === b.length).map(b => [low(a).filter(x => b.includes(x)), 1]));
  return [...pink.map(f => need(f, 2)), ...cyan.map(f => need(f, 1)), ...both].filter(([f, n]) => n > 0 && f.length);
}
const SETS = ['', 'L', 'B', 'D', 'LB', 'LD', 'BD', HIDDEN], fewest = all => SETS.find(s => all.every(([f, n]) => f.filter(x => s.includes(x)).length >= n));      // SETS: the larger cube first
const KNOWN = new WeakMap(), ALL = ['puzzle', 'moves', 'shape'];      // ALL: lessons that speak of the whole cube
/** For each page of the guiding: the hidden faces, 'LBD', 'LD' ... ''. Step 1: all, a tile on any side can hold a face; so also the opening words of a step and the turn of the whole cube before it, where the reader compares. A corner: one answer from its first page to its home. A lesson: one answer. */
export function needed(pages, E) {
  if (KNOWN.has(pages)) return KNOWN.get(pages);
  const runs = {};
  const name = p => (p.says ? 'lesson' : p.pair && `${p.pair}`), add = p => { const r = runs[name(p)] ||= []; r.push(...(p.says ? p.says.flatMap((_, n) => asks(marks(p, p.before, E, 0, n))) : asks(marks(p, p.before, E, 0))), ...asks(marks(p, cubeAt(p), E, p.moves.length))); }; pages.forEach(p => name(p) && add(p));
  const near = i => { const p = [...pages.slice(0, i).reverse(), ...pages.slice(i)].find(p => p.pair); return p ? fewest(runs[name(p)]) : ''; };
  const out = pages.map((p, i) => (p.says ? ALL.includes(p.lesson) ? HIDDEN : fewest(runs.lesson) : p.end ? '' : p.pair ? fewest(runs[name(p)]) : p.stage === 'top' || p.kind === 'done' && p.stage === 'bottom' ? near(i) : HIDDEN));
  KNOWN.set(pages, out); return out;
}

const flat = ([x, y, z]) => [(x - z) * C30, (x + z) / 2 - y], FAR = 1.5 + OUT + .1, H = 1.5;
const SHAPE = { cube: [[-H, H, -H], [H, H, -H], [H, -H, -H], [H, -H, H], [-H, -H, H], [-H, H, H]], L: [[-FAR, H, -H], [-FAR, H, H], [-FAR, -H, H], [-FAR, -H, -H]], B: [[-H, H, -FAR], [H, H, -FAR], [H, -H, -FAR], [-H, -H, -FAR]], D: [[-H, -FAR, -H], [H, -FAR, -H], [H, -FAR, H], [-H, -FAR, H]] };
for (const k in SHAPE) SHAPE[k] = SHAPE[k].map(flat);
const EDGE = .15, WORD = [[1.28, 5.6], [2.55, 5.85]];      // EDGE: the room round it, for the rim, an outline and the axis of a turn; WORD: the box of "bottom", right of that face (draw.js)
const boxed = ([[l, t], [r, b]]) => [[l, t], [r, t], [r, b], [l, b]], SLIDE = [.5, .25, .75, 0, 1];
/** Two shapes without a dent lie on each other, if no side of one of them parts them. */
const meet = (a, b) => ![a, b].some(q => q.some((p, i) => { const n = q[(i + 1) % q.length], u = [n[1] - p[1], p[0] - n[0]], on = l => l.map(([x, y]) => x * u[0] + y * u[1]), [A, B] = [on(a), on(b)]; return Math.max(...A) <= Math.min(...B) || Math.max(...B) <= Math.min(...A); }));
/** The largest cube with these faces in w x h that leaves the buttons free (boxes [left, top, right, bottom]): { s: one cubie, ox, oy: the middle of the cube }. In the middle if it can be, else it slides to a side. */
export function place(w, h, faces, free = []) {
  const shapes = ['cube', ...faces].map(k => SHAPE[k]); if (faces.includes('D')) shapes.push(boxed(WORD));
  const all = shapes.flat(), xs = all.map(p => p[0]), ys = all.map(p => p[1]), x0 = Math.min(...xs) - EDGE, x1 = Math.max(...xs) + EDGE, y0 = Math.min(...ys) - EDGE, y1 = Math.max(...ys) + EDGE, boxes = free.map(([l, t, r, b]) => boxed([[l, t], [r, b]])), least = faces === HIDDEN ? { s: 4, ox: w / 2, oy: h / 2 } : place(w, h, HIDDEN, free);      // least: with fewer faces never smaller than with all
  for (let s = Math.min(w / (x1 - x0), h / (y1 - y0)); s > least.s; s *= .985) for (const up of [.5, .25, 0]) for (const side of SLIDE) {
    const ox = (w - (x1 - x0) * s) * side - x0 * s, oy = (h - (y1 - y0) * s) * up - y0 * s, room = boxes.map(b => b.map(([x, y], i) => [(x - ox) / s + (i % 3 ? EDGE : -EDGE), (y - oy) / s + (i > 1 ? EDGE : -EDGE)]));
    if (!room.some(b => shapes.some(q => meet(q, b)))) return { s, ox, oy };
  }
  return least;
}
