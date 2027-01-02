// Which hidden faces the guiding draws, and how large the Skewb is then (#258, #268): only the faces that matter, and none when none does. They change only where a new piece or case begins.
// After apps/2x2/src/view.js. What is other here: the half that turns comes out of the Skewb, so the picture has room for every turn.
import { AXIS, CORNERS, PLACE, spec, spun, squares } from './cube.js';
import { drawn } from './arrows.js';
import { onPicture } from './render.js';
const HIDDEN = 'LBD';
/** The faces for these outlines: every outlined square can be seen. */
const of = marks => marks.flatMap(m => (m.ids || squares(m.at)).map(id => id[0]).filter(f => HIDDEN.includes(f)));
const KNOWN = new WeakMap(), BEGINS = (s, was) => s.stage !== was.stage || s.round !== was.round;
/** For each page of the guiding: the hidden faces, 'LBD', 'LB' ... ''. */
export function needed(steps) {
  if (steps[0]?.lesson) return steps.map(s => s.faces);                // a lesson says itself what it needs (lesson.js)
  if (KNOWN.has(steps)) return KNOWN.get(steps);
  const runs = []; steps.forEach((s, i) => {
    if (!i || BEGINS(s, steps[i - 1])) runs.push({ pages: [], faces: new Set(), marked: false }); const r = runs[runs.length - 1]; r.pages.push(i);
    const lists = [s.before, s.marks, ...s.acts.filter(a => a.marks).map(a => a.marks)]; if (lists.some(l => l.length)) r.marked = true; lists.forEach(l => of(l).forEach(f => r.faces.add(f)));
    if (s.stage === 'start') { r.fixed = true; [...HIDDEN].forEach(f => r.faces.add(f)); } if (s.done) r.fixed = true;      // the reader compares the whole Skewb; the solved one needs nothing
  });
  // a page that speaks of no piece goes with its neighbour: the words of a step with its first piece, the words at its end with the last one
  runs.forEach((r, k) => { if (r.marked || r.fixed) return; const first = steps[r.pages[0]], on = runs.slice(k + 1).find(x => x.marked && steps[x.pages[0]].stage === first.stage), back = runs.slice(0, k).reverse().find(x => x.marked), like = first.over ? back || on : on || back; if (like) r.faces = like.faces; });
  const out = []; runs.forEach(r => r.pages.forEach(i => { out[i] = [...HIDDEN].filter(f => r.faces.has(f)).join(''); })); KNOWN.set(steps, out); return out;
}

/** The shape round these points, without a dent (x to the right, y down). */
function hull(points) {
  const l = [...points].sort((a, b) => a[0] - b[0] || a[1] - b[1]), half = l => { const o = []; for (const p of l) { while (o.length > 1 && (o.at(-1)[0] - o.at(-2)[0]) * (p[1] - o.at(-2)[1]) - (o.at(-1)[1] - o.at(-2)[1]) * (p[0] - o.at(-2)[0]) <= 0) o.pop(); o.push(p); } o.pop(); return o; };
  return [...half(l), ...half(l.reverse())];
}
const flat = (p, face) => { const [x, y] = p.length === 2 ? p : onPicture(p, face); return [x, -y]; }, END = CORNERS.map(at => PLACE[at[0] + at]);
/** All that the Skewb reaches in its turns, and the arrows of the whole Skewb. */
const MOVES = ['R', 'L', 'y', 'side'], SWEPT = MOVES.flatMap(m => { const t = spec(m); return Array.from({ length: 21 }, (_, i) => END.filter(p => !t.half || p.reduce((s, v, k) => s + v * t.axis[k], 0) > 0).map(p => spun(t, p, i / 20))).flat(); });
const RINGS = ['y', "y'", 'side'].flatMap(m => drawn([['hands', m]]).flatMap(a => [...a.pts, a.axis.map(v => v * (a.far + .12))]));
const SHAPE = { cube: hull([...END, ...SWEPT, ...RINGS].map(p => flat(p))), ...Object.fromEntries([...HIDDEN].map(f => [f, hull(END.map(p => flat(p.map((v, i) => (AXIS[f][i] ? 0 : v)), f)))])) };
/** The small words: where each stands on the picture, [x, y] with y up, and its face. */
export const NAMED = { left: [[-1.98, 1.86], 'L'], back: [[2.38, 2.3], 'B'], front: [[-1.02, -1.62], null], right: [[1.3, -1.36], null], bottom: [[1.35, -3.1], 'D'] };
const EDGE = .06, boxed = ([l, t, r, b]) => [[l, t], [r, t], [r, b], [l, b]], SLIDE = [.5, .25, .75, 0, 1];      // EDGE: the room round it all, for an outline
const WORD = Object.fromEntries(Object.values(NAMED).filter(([, f]) => f).map(([[x, y], f]) => [f, boxed([x - .42, -y - .2, x + .42, -y + .08])]));
/** Two shapes without a dent lie on each other, if no side of one of them parts them. */
const meet = (a, b) => ![a, b].some(q => q.some((p, i) => { const n = q[(i + 1) % q.length], u = [n[1] - p[1], p[0] - n[0]], on = l => l.map(([x, y]) => x * u[0] + y * u[1]), [A, B] = [on(a), on(b)]; return Math.max(...A) <= Math.min(...B) || Math.max(...B) <= Math.min(...A); }));
/** The largest Skewb with these faces in w x h that leaves the buttons free (boxes [left, top, right, bottom]): { s: one unit, ox, oy: the middle of the Skewb }. In the middle if it can be, else it slides to a side. */
export function place(w, h, faces, free = []) {
  const shapes = [SHAPE.cube, ...[...faces].flatMap(f => [SHAPE[f], WORD[f]])], all = shapes.flat(), xs = all.map(p => p[0]), ys = all.map(p => p[1]);
  const x0 = Math.min(...xs) - EDGE, x1 = Math.max(...xs) + EDGE, y0 = Math.min(...ys) - EDGE, y1 = Math.max(...ys) + EDGE;
  for (let s = Math.min(w / (x1 - x0), h / (y1 - y0)); s > 10; s *= .985) for (const up of [.5, .25, 0, .75, 1]) for (const side of SLIDE) {
    const ox = (w - (x1 - x0) * s) * side - x0 * s, oy = (h - (y1 - y0) * s) * up - y0 * s, room = free.map(([l, t, r, b]) => boxed([(l - ox) / s - EDGE, (t - oy) / s - EDGE, (r - ox) / s + EDGE, (b - oy) / s + EDGE]));
    if (!room.some(b => shapes.some(q => meet(q, b)))) return { s, ox, oy };
  }
  return { s: 10, ox: w / 2, oy: h / 2 };
}
