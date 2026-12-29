// The arrows on the puzzle, before a movement: which way it goes. An arrow is a row of points in space; draw.js puts them on the picture.
import { AXIS, corner, dot, held, on, spin } from './cube.js';
import { row } from '../../shared/arrow.js';
const unit = v => { const l = Math.hypot(...v); return v.map(x => x / l); };
/** Part of a circle round an axis, `high` above the middle: its middle lies towards `to`, it goes `degrees` far, anticlockwise if they are more than 0. */
function arc(axis, to, high, wide, degrees) {
  const a = unit(axis), k = dot(a, to), u = unit(to.map((v, i) => v - k * a[i])), start = u.map(v => v * wide);
  return row(f => on(spin(a, degrees * (f - .5)), start).map((v, i) => v + a[i] * high));
}
/** What it goes round: straight out of the corner, at right angles to the circle (#217). */
const outward = (c, eye) => { const a = unit(c), long = Math.min(1.5, .62 / Math.sqrt(1 - dot(a, eye) ** 2)); return Object.assign([1.6, 1.6 + long].map(k => a.map(v => v * k)), { axis: true }); };
/** The arrows of a movement (a step of cube.js), seen from `eye`. A corner behind has its arrow on the side towards us: a clockwise turn would look the other way on its far side. A twist has it on the outer side of the corner, so that the leaves in front stay free. */
export function arrows({ kind, what }, eye) {
  if (kind === 'turn' || kind === 'twist') { const back = what.endsWith("'"), c = corner(what.replace("'", '')), out = ['L', 'B', 'D'].filter(f => dot(AXIS[f], c) > 0); return [arc(c, c.map((v, i) => (kind === 'twist' && out.length === 1 ? (AXIS[out[0]][i]) : i === (c[2] < 0 ? 2 : 0) ? 0 : v)), kind === 'turn' ? 1.02 : 1.35, kind === 'turn' ? 1.08 : .62, (back ? 1 : -1) * (kind === 'turn' ? 120 : 200)), outward(c, eye)]; }
  if (kind === 'all') return ['URF', 'ULF', 'URB', 'DRF'].map(corner).map(c => arc(c, eye.map((v, i) => v + AXIS.U[i]), 1.5, .5, Math.sign(what) * 230));
  const [axis, degrees] = kind === 'cube' ? [AXIS.U, what] : held(what); if (!degrees) return [];
  const near = dot(unit(axis), eye), to = Math.abs(near) > .9 ? AXIS.U : eye.map((v, i) => v - near * unit(axis)[i]);      // round the side that we see
  return [arc(axis, to, near < 0 ? -.55 : .1, 1.72, Math.sign(degrees) * 95)];
}
