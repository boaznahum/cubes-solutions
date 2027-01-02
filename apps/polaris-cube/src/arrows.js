// The arrows on the puzzle, before a movement: which way it goes. An arrow is a row of points in space; draw.js puts them on the picture.
import { AXIS, corner, dot, held, on, spin } from './cube.js';
import { row } from '../../shared/arrow.js';
const unit = v => { const l = Math.hypot(...v); return v.map(x => x / l); };
/** A turn or a twist: a ring round the axis of the corner, open at the front, where its head is; draw.js puts the axis through it (#217). Seen from its edge a ring is only a line: then it leans a little towards the reader, as in the guide. Wide for half the puzzle, narrow for the corner alone. */
function round(c, eye, back, wide, high = RING) {
  const lean = Math.abs(dot(unit(c), unit(eye))) < .2 ? .36 : 0, a = unit(unit(c).map((v, i) => v + lean * unit(eye)[i])), k = dot(a, eye), u = unit((k > .97 ? [-1, -1, 1] : eye).map((v, i) => v - (k > .97 ? dot(a, [-1, -1, 1]) : k) * a[i])).map(v => v * wide), way = back ? 1 : -1;
  return Object.assign(row(f => on(spin(a, way * (-245 + 285 * f)), u).map((v, i) => v + c[i] * high), 60), { axis: c, far: .97 + Math.max(.53, Math.min(1.05, .35 / Math.sqrt(1 - k * k))) });      // far: the end of the axis; longer if it points at us
}
/** What a run of moves does with the stars, before it begins: from each star to the face where it comes, as in the guide (#217). list: [from, to, along], two points in space (draw.js, flown); along: what only moves along has a broken arrow. */
export function flights(list, cam, near = 9) {      // near: at most so far from the middle of each end
  const [right, up] = [cam.slice(0, 3), cam.slice(3, 6)], middle = [0, 1, 2].map(i => list.reduce((s, [p]) => s + p[i], 0) / list.length);
  return list.map(([p, q, along]) => {
    const d = q.map((v, i) => v - p[i]), x = dot(d, right), y = dot(d, up), gap = Math.min(.12, near / Math.hypot(x, y)), side = up.map((v, i) => x * v - y * right[i]), out = list.length > 2 && dot(side, p.map((v, i) => (v + q[i]) / 2 - middle[i])) < 0 ? -1 : 1, pull = p.map((v, i) => (v + q[i]) / 2 + .34 * out * side[i]);      // bowed to the left of its way; the three of a run outwards: a loop, open in the middle
    return { pts: row(f => { const t = gap + (1 - 2 * gap) * f; return p.map((v, i) => v * (1 - t) ** 2 + 2 * pull[i] * t * (1 - t) + q[i] * t * t); }), dash: !!along };
  });
}
const RING = 1.24;      // where the ring is, in corners from the middle
/** The same, ready for a drawing. bold: so many times thicker; in a small picture the arrow is hard to see otherwise (#218). */
export const SMALL = 1.5;
export const bodies = (m, eye, bold = 1) => arrows(m, eye, bold > 1 ? 1.2 : 1).map(pts => ({ pts, axis: pts.axis, far: pts.far, bold }));
/** The arrows of a movement (a step of cube.js), seen from `eye`. */
export function arrows({ kind, what }, eye, k = 1) {
  if (kind === 'turn' || kind === 'twist') { return [round(corner(what.replace("'", '')), eye, what.endsWith("'"), kind === 'turn' ? .66 * k : .42 * k ** 1.7)]; }
  if (kind === 'all') return ['URF', 'ULF', 'ULB', 'DLF', 'DRF'].map(corner).map(c => Object.assign(round(c, eye, what < 0, .36, 1.1), { far: 0 }));      // every corner: the ring alone, the axes would hide the puzzle
  const [axis, degrees] = kind === 'cube' ? [AXIS.U, what] : held(what); if (!degrees) return [];
  const a = unit(axis), side = dot(a, eye) < 0 ? -1 : 1;      // the whole puzzle: the same axis and ring, out of the side that we see (#218)
  return [round(a.map(v => v * side * 1.2), eye, degrees * side < 0, .8)];
}
