// The arrow on the cube before the first turn of a page: where the layer, or the whole cube, goes. Thick, tapered, purple with a white rim (../../shared/arrow.js). An arrow is a row of points in space; draw.js puts them on the picture.
// A turn of the whole cube: an axis and a ring round it (../../shared/solid.js, #260). And the way of a piece to its place, before the moves (#265).
import { PLACE, SPIN, kind, quarters } from './cube.js';
import { OUT, hidden } from './render.js';
import { row } from '../../shared/arrow.js';
import { whole } from '../../shared/solid.js';
const HALF = 1.5, LIFT = .1;
// The planes of the turns: the two axes in it that point to a side that is seen; which way a turn about its axis goes there; the layer. A layer at the back (D, L, B) is seen as a row; y, x, z: the whole cube, along its middle.
const PLANE = Object.fromEntries([['UDy', 0, 2, -1], ['RLx', 2, 1, -1], ['FBz', 0, 1, 1]].flatMap(([l, a, b, sign]) => [...l].map((f, i) => [f, { a, b, sign, axis: 3 - a - b, layer: [HALF + LIFT, -1, 0][i], seen: !i }])));
/** A round on a face that is seen, or along the row of the layer, as far as that is seen. */
function way(move) {
  const { a, b, axis, layer, seen, sign } = PLANE[move[0]], by = sign * quarters(move) * Math.PI / 2, to = Math.sign(by), put = (t, r) => { const p = []; p[a] = r * Math.cos(t); p[b] = r * Math.sin(t); p[axis] = layer; return p; };
  const end = Math.atan2(Math.sin(Math.PI / 2 + by), Math.cos(Math.PI / 2 + by)), start = end - by;
  if (seen) return row(f => put(start + to * .06 + (by - to * .12) * f, 1.08));
  const first = to < 0 ? Math.min(start, Math.PI * .76) : Math.max(start, -Math.PI * .26);      // (behind the edge of the cube nothing is seen)
  return row(f => { const t = first + (end - first) * f; return put(t, (HALF + LIFT) / (Math.abs(Math.cos(t)) ** 8 + Math.abs(Math.sin(t)) ** 8) ** (1 / 8)); });
}
/** The arrows of a turn: the axis and the ring when the whole cube turns, whose head comes to the front */
export const turning = move => { if (!'xyz'.includes(move[0])) return [{ pts: way(move) }]; const { axis } = PLANE[move[0]]; return whole([0, 1, 2].map(i => (i === axis ? HALF : 0)), Math.sign(quarters(move))); };
/** Where a square is seen: on the cube, or on its floating face. */
const seenAt = id => PLACE[id].map((v, i) => (SPIN[id][i] ? SPIN[id][i] * (HALF + LIFT + (hidden(id) ? OUT : 0)) : v)), far = (a, b) => Math.hypot(...a.map((v, i) => v - b[i]));
/** The arrow of a corner from its place to another one (both as squares): on the cube if both are seen there, else on a floating face; on one face if it can, else the short way. faces: the hidden ones that are drawn (view.js). Empty: there is no corner, or it is there already. */
export function goes(from, to, faces = 'LBD') {
  let [A, B] = [from, to].map(l => l.filter(id => kind(id) === 'corner' && (!hidden(id) || faces.includes(id[0])))); const [a1, b1] = [A, B].map(l => l.filter(id => !hidden(id))); if (a1.length && b1.length) [A, B] = [a1, b1]; if (!A.length || !B.length || A.some(id => B.includes(id))) return [];
  const cost = (a, b) => (a[0] === b[0] ? 0 : 10) + far(seenAt(a), seenAt(b)), [a, b] = A.flatMap(x => B.map(y => [x, y])).sort((x, y) => cost(...x) - cost(...y))[0], p = seenAt(a), q = seenAt(b);
  const n = SPIN[a].map((v, i) => v + SPIN[b][i]), same = a[0] === b[0], mid = PLACE[a].map((v, i) => (v + PLACE[b][i]) / 2), out = same ? mid.map((v, i) => (SPIN[a][i] ? 0 : v * .45)) : n.map(v => v * .55);      // bowed to the outside of its face; over an edge: away from the cube
  const c = p.map((v, i) => (v + q[i]) / 2 + out[i]), at = t => p.map((v, i) => v * (1 - t) ** 2 + 2 * c[i] * t * (1 - t) + q[i] * t * t);
  return [{ pts: row(f => at(.04 + .92 * f)) }];
}
