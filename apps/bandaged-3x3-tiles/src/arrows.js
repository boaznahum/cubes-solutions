// The arrow on the cube before the first turn of a page: where the layer, or the whole cube, goes. Thick, tapered, purple with a white rim (../../shared/arrow.js). An arrow is a row of points in space; draw.js puts them on the picture.
import { quarters } from './cube.js';
import { row } from '../../shared/arrow.js';
const HALF = 1.5, LIFT = .1;
// The planes of the turns: the two axes in it that point to a side that is seen; which way a turn about its axis goes there; the layer. A layer at the back (D, L, B) is seen as a row; y, x, z: the whole cube, along its middle.
const PLANE = Object.fromEntries([['UDy', 0, 2, -1], ['RLx', 2, 1, -1], ['FBz', 0, 1, 1]].flatMap(([l, a, b, sign]) => [...l].map((f, i) => [f, { a, b, sign, axis: 3 - a - b, layer: [HALF + LIFT, -1, 0][i], seen: !i }])));
/** A round on a face that is seen, or along the row of the layer, as far as that is seen. */
export function way(move) {
  const { a, b, axis, layer, seen, sign } = PLANE[move[0]], by = sign * quarters(move) * Math.PI / 2, to = Math.sign(by), put = (t, r) => { const p = []; p[a] = r * Math.cos(t); p[b] = r * Math.sin(t); p[axis] = layer; return p; };
  const end = Math.atan2(Math.sin(Math.PI / 2 + by), Math.cos(Math.PI / 2 + by)), start = end - by;
  if (seen) return row(f => put(start + to * .06 + (by - to * .12) * f, 1.08));
  const first = to < 0 ? Math.min(start, Math.PI * .76) : Math.max(start, -Math.PI * .26);      // (behind the edge of the cube nothing is seen)
  return row(f => { const t = first + (end - first) * f; return put(t, (HALF + LIFT) / (Math.abs(Math.cos(t)) ** 8 + Math.abs(Math.sin(t)) ** 8) ** (1 / 8)); });
}
