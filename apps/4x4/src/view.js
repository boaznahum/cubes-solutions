// Which hidden faces the guiding draws, and how large the cube is then (#258, #268; Boaz, 2027-01-01: only the face that matters, and none when none does; it must not jump).
import { squares } from './spot.js';
const HIDDEN = 'LBD', OUT = 2.75, C30 = Math.cos(Math.PI / 6);      // OUT: so far out the hidden faces float, as in render.js
const hidden = at => squares(at).map(id => id[0]).filter(f => HIDDEN.includes(f));
/** The faces for these outlines: a piece that the page speaks of shows all its colours; a place only if nothing of it is seen on the cube.
 *  The yellow cross (4a): only the back. Its moves take the back edge along, never the left one, and the small picture of the result has the room at the left. */
const of = (marks, s) => marks.flatMap(m => { if (m.ids) return m.colour === 'orange' ? m.ids.map(id => id[0]).filter(f => HIDDEN.includes(f)) : []; const l = hidden(m.at); return m.colour === 'orange' || l.length === m.at.length ? l.filter(f => s.stage !== 'up' || f === 'B') : []; });
const KNOWN = new WeakMap();
/** For each page of the guiding: the hidden faces, 'LD' ... ''. They change only where a new piece begins (BEGINS), never while it is on its way. */
const BEGINS = (s, was) => s.stage !== was.stage || s.round !== was.round;
export function needed(steps) {
  if (steps[0]?.lesson) return steps.map(s => s.faces);                // a lesson says itself what it needs (lesson.js)
  if (KNOWN.has(steps)) return KNOWN.get(steps);
  const runs = []; steps.forEach((s, i) => { if (!i || BEGINS(s, steps[i - 1])) runs.push({ pages: [], faces: new Set(), marked: false }); const r = runs[runs.length - 1]; r.pages.push(i);
    const lists = [s.before, ...s.acts.filter(a => a.marks).map(a => a.marks)]; if (lists.some(l => l.length)) r.marked = true; lists.forEach(l => of(l, s).forEach(f => r.faces.add(f)));
    if (s.stage === 'start') { r.fixed = true; [...HIDDEN].forEach(f => r.faces.add(f)); } if (s.done) r.fixed = true; });      // the reader compares the whole cube; the solved one needs nothing
  // a page that speaks of no piece goes with its neighbour: the words of a step with its first piece, the words at its end with the last one
  runs.forEach((r, k) => { if (r.marked || r.fixed) return; const first = steps[r.pages[0]], on = runs.slice(k + 1).find(x => x.marked && steps[x.pages[0]].stage === first.stage), back = runs.slice(0, k).reverse().find(x => x.marked); const like = first.over ? back || on : on || back; if (like) r.faces = like.faces; });
  const out = []; runs.forEach(r => r.pages.forEach(i => { out[i] = [...HIDDEN].filter(f => r.faces.has(f)).join(''); })); KNOWN.set(steps, out); return out;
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
  const all = shapes.flat(), xs = all.map(p => p[0]), ys = all.map(p => p[1]), x0 = Math.min(...xs) - EDGE, x1 = Math.max(...xs) + EDGE, y0 = Math.min(...ys) - EDGE, y1 = Math.max(...ys) + EDGE, boxes = free.map(([l, t, r, b]) => boxed([[l, t], [r, b]]));
  for (let s = Math.min(w / (x1 - x0), h / (y1 - y0)); s > 4; s *= .985) for (const up of [.5, .25, 0]) for (const side of SLIDE) {
    const ox = (w - (x1 - x0) * s) * side - x0 * s, oy = (h - (y1 - y0) * s) * up - y0 * s, room = boxes.map(b => b.map(([x, y], i) => [(x - ox) / s + (i % 3 ? EDGE : -EDGE), (y - oy) / s + (i > 1 ? EDGE : -EDGE)]));
    if (!room.some(b => shapes.some(q => meet(q, b)))) return { s, ox, oy };
  }
  return { s: 4, ox: w / 2, oy: h / 2 };
}
