// Which hidden sides the guiding draws, and how large the barrel is then (#258, #268): only the sides where something is marked, and none when the reader sees it all.
// They change only where a new piece begins, so the barrel keeps its size while one piece goes home.
import { flat } from './render.js';
/** Where the hidden sides stand beside the barrel, in radii, across and up. */
export const ASIDE = { B: [2.2, -.45], D: [0, -1.42] };
/** For each page: '', 'B', 'D' or 'BD'. At the start the reader compares the whole barrel. A lesson says itself what it needs. */
export const needed = steps => steps.map((s, i) => {
  if (s.lesson) return s.sides; if (s.stage === 'start') return s.turn.length || s.none ? '' : 'BD'; if (s.done) return '';
  let a = i, z = i; while (a && steps[a - 1].round === s.round && steps[a - 1].stage === s.stage) a--; while (steps[z + 1]?.round === s.round && steps[z + 1].stage === s.stage) z++;
  return ['B', 'D'].filter(k => steps.slice(a, z + 1).some(p => p.sides.includes(k))).join('');
});
const down = ([x, y]) => [x, -y], ring = (y, r) => Array.from({ length: 16 }, (_, i) => down(flat([r * Math.sin(i * Math.PI / 8), y, r * Math.cos(i * Math.PI / 8)])));
/** A shape without a dent round these points. */
function hull(l) { const s = [...l].sort((a, b) => a[0] - b[0] || a[1] - b[1]), half = q => { const h = []; for (const p of q) { while (h.length > 1 && (h.at(-1)[0] - h.at(-2)[0]) * (p[1] - h.at(-2)[1]) - (h.at(-1)[1] - h.at(-2)[1]) * (p[0] - h.at(-2)[0]) <= 0) h.pop(); h.push(p); } return h.slice(0, -1); }; return [...half(s), ...half([...s].reverse())]; }
const aside = (l, [x, y]) => l.map(([a, b]) => [a + x, b - y]);
/** The barrel, a little larger than it is, because mixed pieces stick out; the back half; the bottom. */
const SHAPE = { body: hull([...ring(1, 1.1), ...ring(-1, 1.1)]), B: aside(hull([...ring(1, 1.2), ...ring(-1, 1.2)].filter((p, i) => Math.cos((i % 16) * Math.PI / 8) < .1)), ASIDE.B), D: aside(hull(ring(-1, 1.05)), ASIDE.D) };
export const WORD = { B: [ASIDE.B[0], .85 - ASIDE.B[1]], D: [1.45, .95 - ASIDE.D[1]] };      // the middles of the words "back" and "bottom"
/** So far a piece reaches while it turns: the edge of the picture is never nearer. */
const REACH = 1.43, EDGE = .04, boxed = ([[l, t], [r, b]]) => [[l, t], [r, t], [r, b], [l, b]], SLIDE = [.5, .25, .75, 0, 1];
const meet = (a, b) => ![a, b].some(q => q.some((p, i) => { const n = q[(i + 1) % q.length], u = [n[1] - p[1], p[0] - n[0]], on = l => l.map(([x, y]) => x * u[0] + y * u[1]), [A, B] = [on(a), on(b)]; return Math.max(...A) <= Math.min(...B) || Math.max(...B) <= Math.min(...A); }));      // two shapes without a dent lie on each other, if no side of one of them parts them
/** The largest barrel with these sides in w x h that leaves the buttons free (boxes [left, top, right, bottom]): { s: one radius, ox, oy: the middle of the barrel }. */
export function place(w, h, sides, free = []) {
  const shapes = [SHAPE.body, ...[...sides].flatMap(k => [SHAPE[k], boxed([[WORD[k][0] - .36, WORD[k][1] - .16], [WORD[k][0] + .36, WORD[k][1] + .08]])])], all = [...shapes.flat(), [-REACH, -REACH], [REACH, REACH]], xs = all.map(p => p[0]), ys = all.map(p => p[1]), x0 = Math.min(...xs) - EDGE, x1 = Math.max(...xs) + EDGE, y0 = Math.min(...ys) - EDGE, y1 = Math.max(...ys) + EDGE, boxes = free.map(([l, t, r, b]) => boxed([[l, t], [r, b]]));
  for (let s = Math.min(w / (x1 - x0), h / (y1 - y0)); s > 6; s *= .985) for (const up of [.5, .25, 0]) for (const side of SLIDE) {
    const ox = (w - (x1 - x0) * s) * side - x0 * s, oy = (h - (y1 - y0) * s) * up - y0 * s, room = boxes.map(b => b.map(([x, y], i) => [(x - ox) / s + (i % 3 ? EDGE : -EDGE), (y - oy) / s + (i > 1 ? EDGE : -EDGE)]));
    if (!room.some(b => shapes.some(q => meet(q, b)))) return { s, ox, oy };
  }
  return { s: 6, ox: w / 2, oy: h / 2 };
}
