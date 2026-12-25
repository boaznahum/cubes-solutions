// The arrows on the cube, before the first turn of an algorithm: what it will do. Thick, tapered, purple with a white rim.
// An arrow is a row of points in space; draw.js puts them on the picture.
import { PLACE, SPIN, quarters, square } from './cube.js';
const LIFT = .1, out = id => PLACE[id].map((v, i) => v + SPIN[id][i] * (.5 + LIFT));      // the middle of a square, a little above it
const row = f => Array.from({ length: 33 }, (_, i) => f(i / 32)), N = { U: [0, 1, 0], D: [0, -1, 0], F: [0, 0, 1], R: [1, 0, 0], B: [0, 0, -1], L: [-1, 0, 0] };
/** From one square to another on the same face, bowed to the side: bow > 0 to the left of the way. */
function bow(a, b, face, by = .35, trim = .14) {
  const p = out(square(a, face)), q = out(square(b, face)), n = SPIN[square(a, face)], d = q.map((v, i) => v - p[i]), side = [n[1] * d[2] - n[2] * d[1], n[2] * d[0] - n[0] * d[2], n[0] * d[1] - n[1] * d[0]];
  return row(f => { const t = trim + (1 - 2 * trim) * f; return p.map((v, j) => v + d[j] * t + side[j] * by * 4 * t * (1 - t)); });
}
/** Half of a round from one square of the top to another, by the outside: clockwise from a to b. */
function half(a, b, r = .98, gap = .12) {
  const p = out(square(a, 'U')), q = out(square(b, 'U')), mid = p.map((v, i) => (v + q[i]) / 2), from = Math.atan2(p[2] - mid[2], p[0] - mid[0]);
  return row(f => { const t = from + gap + (Math.PI - 2 * gap) * f; return [mid[0] + r * Math.cos(t), mid[1], mid[2] + r * Math.sin(t)]; });
}
/** From a square on a side over the edge of the cube to the top of the same piece. */
function roll(at, face) {
  const c = PLACE[square(at, face)];
  return row(f => { const t = (.02 + .96 * f) * Math.PI / 2, r = .6 + .32 * Math.sin(2 * t); return c.map((v, i) => v + r * (N[face][i] * Math.cos(t) + N.U[i] * Math.sin(t))); });
}
/** The planes of the turns: the two axes in it that point to a side that is seen; which way a turn about its axis goes there; the layer. A layer at the back (D, L, B) is seen as a row. */
const PLANE = Object.fromEntries([['UDy', 0, 2, -1], ['RLx', 2, 1, -1], ['FBz', 0, 1, 1]].flatMap(([l, a, b, sign]) => [...l].map((f, i) => [f, { a, b, sign, axis: 3 - a - b, layer: [1.5 + LIFT, -1, 0][i], seen: !i }])));
/** How far a turn goes in its plane. */
export const sweep = move => PLANE[move[0]].sign * quarters(move) * Math.PI / 2;
/** Along the layer that turns, from a piece to where it goes: a round on a face that is seen, or along its row, as far as that is seen. y, x: the whole cube: the face that is wanted comes to the front (y) or to the top (x). */
function layer(move, from) {
  const { a, b, axis, layer: at, seen } = PLANE[move[0]], by = sweep(move), way = Math.sign(by), put = (t, r) => { const p = []; p[a] = r * Math.cos(t); p[b] = r * Math.sin(t); p[axis] = at; return p; };
  const c = from ? [0, 1, 2].map(i => [...from].reduce((s, f) => s + (N[f]?.[i] ?? 0), 0)) : null, goal = c ? Math.atan2(c[b], c[a]) + by : move[0] === 'y' || way > 0 ? Math.PI / 2 : 0, end = Math.atan2(Math.sin(goal), Math.cos(goal)), start = end - by;
  if (seen) return row(f => put(start + way * .06 + (by - way * .12) * f, 1.08));
  const trim = !c ? 0 : from.length === 3 ? .23 : .1, first = way < 0 ? Math.min(start - trim, Math.PI * .76) : Math.max(start + trim, -Math.PI * .26), last = end - way * trim;      // (behind the edge of the cube nothing is seen)
  return row(f => { const t = first + (last - first) * f; return put(t, (1.5 + LIFT) / (Math.abs(Math.cos(t)) ** 8 + Math.abs(Math.sin(t)) ** 8) ** (1 / 8)); });
}
/** From p to q, pulled to c on the way. */
const curve = (p, c, q) => row(t => p.map((v, i) => v * (1 - t) ** 2 + 2 * c[i] * t * (1 - t) + q[i] * t * t));
/** What an algorithm does -> what is drawn: ['swap', a, b]: they change places; ['round', a, b, c]: each to the next, on the top; ['in', side]: the top front edge goes down to the right (1) or the left (-1);
 *  ['layer', move, from]: the piece at `from` goes round with its layer; ['layer', move]: the whole cube turns; ['pop']: out of the front right to the top, dashed: it only gets out; ['roll', at, face]: this side comes up; ['drop', at, face]: the top goes down to this side. */
const KIND = {
  swap: (a, b) => [{ pts: half(a, b), both: true }],
  round: (...l) => l.map((a, i) => ({ pts: bow(a, l[(i + 1) % l.length], 'U', -.12, .1) })),
  in: side => [{ pts: curve([0, 1.6, 1.1], side > 0 ? [.25, 1.1, 1.9] : [-.55, 1.2, 1.9], [side, -.05, 1.6]) }],
  layer: (move, from) => [{ pts: layer(move, from) }],
  pop: () => [{ pts: curve([1.62, .1, 1], [1.75, 2.1, .55], [.12, 1.6, -.9]), dash: true }],
  roll: (at, face) => [{ pts: roll(at, face) }],
  drop: (at, face) => [{ pts: roll(at, face).reverse() }],
};
export const drawn = list => list.flatMap(([kind, ...a]) => KIND[kind](...a));

const PURPLE = ['#b05cff', '#7a1fd1'];
/** Draws one: pts on the picture, s = the length of a cubie there. both: a head at each end, for two that change places. */
export function arrow(g, pts, s, { both = false, dash = false } = {}) {
  const [light, deep] = PURPLE, len = [0]; pts.forEach((p, i) => { if (i) len.push(len[i - 1] + Math.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1])); });
  const all = len[len.length - 1], head = Math.min(.5 * s, all * .42), at = l => { let i = 1; while (i < pts.length - 1 && len[i] < l) i++; const f = (l - len[i - 1]) / (len[i] - len[i - 1] || 1), a = pts[i - 1], b = pts[i], h = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, (b[0] - a[0]) / h, (b[1] - a[1]) / h]; };
  /** The outline of the piece from l0 to l1, with a head at the end, at the start, or without. */
  const shape = (l0, l1, tip, tail) => {
    const left = [], right = [], K = 28, put = (l, w) => { const [x, y, dx, dy] = at(l); left.push([x - dy * w, y + dx * w]); right.push([x + dy * w, y - dx * w]); }, a = l0 + (tail ? head : 0), b = l1 - (tip ? head : 0);
    if (tail) { left.push(at(l0).slice(0, 2)); put(a, .27 * s); }
    for (let i = 0; i <= K; i++) { const l = a + (b - a) * i / K; put(l, s * (both || dash ? .115 : .05 + .075 * l / (all - head))); }
    if (tip) put(b, .27 * s);
    return [...left, ...(tip ? [pts[pts.length - 1]] : []), ...right.reverse()];
  };
  const shapes = []; if (dash) { const n = Math.max(1, Math.round((all - head) / (.62 * s))), one = (all - head) / n; for (let i = 0; i < n; i++) shapes.push(shape(i * one, (i + .56) * one)); shapes.push(shape(all - head, all, true)); } else shapes.push(shape(0, all, true, both));
  const paint = g.createLinearGradient(...pts[0], ...pts[pts.length - 1]); paint.addColorStop(0, both ? deep : light); paint.addColorStop(1, deep);
  const path = () => { g.beginPath(); for (const l of shapes) { l.forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.closePath(); } };
  g.save(); g.lineJoin = g.lineCap = 'round';
  g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = .14 * s; g.shadowOffsetY = .05 * s; g.strokeStyle = '#fff'; g.lineWidth = .15 * s; path(); g.stroke(); g.shadowColor = 'transparent';
  g.fillStyle = paint; g.fill(); g.strokeStyle = 'rgba(0,0,0,.25)'; g.lineWidth = .015 * s; g.stroke(); g.restore();
}
