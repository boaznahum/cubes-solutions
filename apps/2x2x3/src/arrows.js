// The arrows on the cube, before the first turn of an algorithm: what it will do. Thick, tapered, purple with a white rim.
// An arrow is a row of points in space; draw.js puts them on the picture.
import { PLACE, SPIN, quarters, square } from './cube.js';
import { row } from '../../shared/arrow.js';
import { whole } from '../../shared/solid.js';
const HALF = 1, LIFT = .1, out = id => PLACE[id].map((v, i) => v + SPIN[id][i] * (.5 + LIFT));      // the middle of a square, a little above it
const N = { U: [0, 1, 0], D: [0, -1, 0], F: [0, 0, 1], R: [1, 0, 0], B: [0, 0, -1], L: [-1, 0, 0] };
/** From one square to another on the same face, bowed to the side: bow > 0 to the left of the way. */
function bow(a, b, face, by = .35, trim = .14) {
  const p = out(square(a, face)), q = out(square(b, face)), n = SPIN[square(a, face)], d = q.map((v, i) => v - p[i]), side = [n[1] * d[2] - n[2] * d[1], n[2] * d[0] - n[0] * d[2], n[0] * d[1] - n[1] * d[0]];
  return row(f => { const t = trim + (1 - 2 * trim) * f; return p.map((v, j) => v + d[j] * t + side[j] * by * 4 * t * (1 - t)); });
}
/** From a square on a side over the edge of the cube to the top of the same piece. */
function roll(at, face) {
  const c = PLACE[square(at, face)];
  return row(f => { const t = (.02 + .96 * f) * Math.PI / 2, r = .6 + .32 * Math.sin(2 * t); return c.map((v, i) => v + r * (N[face][i] * Math.cos(t) + N.U[i] * Math.sin(t))); });
}
/** The planes of the turns: the two axes in it that point to a side that is seen; which way a turn about its axis goes there; the layer. A layer at the back (D, L, B) is seen as a row. */
const PLANE = Object.fromEntries([['UDy', 0, 2, -1], ['RLx', 2, 1, -1], ['FBz', 0, 1, 1]].flatMap(([l, a, b, sign]) => [...l].map((f, i) => [f, { a, b, sign, axis: 3 - a - b, layer: [HALF + LIFT, -.5, 0][i], seen: !i }])));
/** How far a turn goes in its plane. */
export const sweep = move => PLANE[move[0]].sign * quarters(move) * Math.PI / 2;
/** Along the layer that turns, from a piece to where it goes: a round on a face that is seen, or along its row, as far as that is seen. y, x: the whole cube: the face that is wanted comes to the front (y) or to the top (x, z). */
function layer(move, from, times = 1) {
  const { a, b, axis, layer: at, seen } = PLANE[move[0]], by = sweep(move) * times, way = Math.sign(by), put = (t, r) => { const p = []; p[a] = r * Math.cos(t); p[b] = r * Math.sin(t); p[axis] = at; return p; };
  const c = from ? [0, 1, 2].map(i => [...from].reduce((s, f) => s + (N[f]?.[i] ?? 0), 0)) : null, goal = c ? Math.atan2(c[b], c[a]) + by : Math.PI / 2, end = Math.atan2(Math.sin(goal), Math.cos(goal)), start = end - by;
  if (seen) return row(f => put(start + way * .06 + (by - way * .12) * f, .72));
  const trim = c ? .23 : 0, first = way < 0 ? Math.min(start - trim, Math.PI * .76) : Math.max(start + trim, -Math.PI * .26), last = end - way * trim;      // (behind the edge of the cube nothing is seen)
  return row(f => { const t = first + (last - first) * f; return put(t, (HALF + LIFT) / (Math.abs(Math.cos(t)) ** 8 + Math.abs(Math.sin(t)) ** 8) ** (1 / 8)); });
}
/** The whole cube turns (#260): the axis out of the side that is seen, and a ring round it. */
export const ring = move => whole([0, 1, 2].map(i => (i === 'xyz'.indexOf(move[0]) ? HALF : 0)), Math.sign(quarters(move)));
/** From p to q, pulled to c on the way. */
const curve = (p, c, q) => row(t => p.map((v, i) => v * (1 - t) ** 2 + 2 * c[i] * t * (1 - t) + q[i] * t * t));
/** The corner at the bottom front right goes up to its place, white from this face to the top: beside the edge of the cube. */
const rise = face => { const i = face === 'R' ? 0 : 2, put = (x, y) => { const p = [.5, y, .5]; p[i] = x; return p; }; return curve(put(1.12, -.5), put(1.45, 1.25), put(.5, 1.12)); };
/** What an algorithm does -> what is drawn: ['round', a, b, c]: each to the next, on the top; ['swap', a, b]: these two change places (two heads); ['layer', move, from, times]: the piece at `from` goes round with its layer, so many times; ['layer', move]: the whole cube turns; ['roll', at, face]: this side comes up;
 *  ['rise', face]: the corner goes up to its place, this side comes to the top; ['tip']: it stays at the bottom, and its lower side comes to the right; ['down', a, b]: a corner goes from a down to b, along the front (#265). */
const KIND = {
  round: (...l) => l.map((a, i) => ({ pts: bow(a, l[(i + 1) % l.length], 'U', -.12, .1) })),
  swap: (a, b) => [{ pts: bow(a, b, 'U', 0, a[1] === b[1] || a[2] === b[2] ? -.14 : .03), both: true }],
  layer: (move, from, times) => ('xyz'.includes(move[0]) ? ring(move) : [{ pts: layer(move, from, times) }]),
  rise: face => [{ pts: rise(face) }],
  tip: () => [{ pts: curve([.55, -1.12, .55], [1.25, -1.25, .5], [1.12, -.25, .5]) }],
  down: (a, b) => [{ pts: bow(a, b, 'F', -.12, .1) }],
  roll: (at, face) => [{ pts: roll(at, face) }],
};
export const drawn = list => list.flatMap(([kind, ...a]) => KIND[kind](...a));
