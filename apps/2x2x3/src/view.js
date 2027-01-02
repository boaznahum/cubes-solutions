// Which hidden faces the guiding draws, and how large the cube is then (#258, #268): only the faces that matter in this step, and none when none does. They change only where a new step begins.
// place() is that of the 3x3 app (its src/view.js), with the shape of the tower.
import { C30, FAR, HALVES } from './render.js';
/** Step 1 looks at the whites at the bottom; Step 2 at the pairs and Step 3 at the middle pieces of all four sides. At the start the reader compares the whole cube; the solved one needs nothing. */
const FACES = { start: 'LBD', white: 'D', first: 'LB', last: 'LB', middle: 'LB' };
/** For each page of the guiding: the hidden faces, 'LBD', 'LB' ... ''. A lesson says itself what it needs (lesson.js). */
export const needed = steps => steps.map(s => (s.lesson ? s.faces : s.done ? '' : FACES[s.stage]));

const flat = ([x, y, z]) => [(x - z) * C30, (x + z) / 2 - y], [A, H] = HALVES, L = A + FAR.L + .06, D = H + FAR.D + .06;
const SHAPE = { cube: [[-A, H, -A], [A, H, -A], [A, -H, -A], [A, -H, A], [-A, -H, A], [-A, H, A]], L: [[-L, H, -A], [-L, H, A], [-L, -H, A], [-L, -H, -A]], B: [[-A, H, -L], [A, H, -L], [A, -H, -L], [-A, -H, -L]], D: [[-A, -D, -A], [A, -D, -A], [A, -D, A], [-A, -D, A]] };
for (const k in SHAPE) SHAPE[k] = SHAPE[k].map(flat);
const EDGE = .1, WORD = { D: [[.9, 4.16], [1.82, 4.5]], L: [[-3.2, .1], [-2.3, .5]], B: [[2.3, .1], [3.2, .5]] };      // EDGE: the room round it, for the rim, an outline and the axis of a turn; WORD: the boxes of "bottom", "left" and "back" (draw.js)
const boxed = ([[l, t], [r, b]]) => [[l, t], [r, t], [r, b], [l, b]], SLIDE = [.5, .25, .75, 0, 1];
/** Two shapes without a dent lie on each other, if no side of one of them parts them. */
const meet = (a, b) => ![a, b].some(q => q.some((p, i) => { const n = q[(i + 1) % q.length], u = [n[1] - p[1], p[0] - n[0]], on = l => l.map(([x, y]) => x * u[0] + y * u[1]), [A, B] = [on(a), on(b)]; return Math.max(...A) <= Math.min(...B) || Math.max(...B) <= Math.min(...A); }));
/** The largest cube with these faces in w x h that leaves the buttons free (boxes [left, top, right, bottom]): { s: one piece, ox, oy: the middle of the cube }. In the middle if it can be, else it slides to a side. */
export function place(w, h, faces, free = []) {
  const shapes = ['cube', ...faces].map(k => SHAPE[k]); for (const f of faces) shapes.push(boxed(WORD[f]));
  const all = shapes.flat(), xs = all.map(p => p[0]), ys = all.map(p => p[1]), x0 = Math.min(...xs) - EDGE, x1 = Math.max(...xs) + EDGE, y0 = Math.min(...ys) - EDGE, y1 = Math.max(...ys) + EDGE, boxes = free.map(([l, t, r, b]) => boxed([[l, t], [r, b]]));
  for (let s = Math.min(w / (x1 - x0), h / (y1 - y0)); s > 6; s *= .985) for (const up of [.5, .25, 0]) for (const side of SLIDE) {
    const ox = (w - (x1 - x0) * s) * side - x0 * s, oy = (h - (y1 - y0) * s) * up - y0 * s, room = boxes.map(b => b.map(([x, y], i) => [(x - ox) / s + (i % 3 ? EDGE : -EDGE), (y - oy) / s + (i > 1 ? EDGE : -EDGE)]));
    if (!room.some(b => shapes.some(q => meet(q, b)))) return { s, ox, oy };
  }
  return { s: 6, ox: w / 2, oy: h / 2 };
}
