// The arrows on the puzzle, before a movement: which way it goes. An arrow is a row of points in space; draw.js puts them on the picture.
import { AXIS, corner, dot, held, on, spin } from './cube.js';
const unit = v => { const l = Math.hypot(...v); return v.map(x => x / l); }, row = f => Array.from({ length: 33 }, (_, i) => f(i / 32));
/** Part of a circle round an axis, `high` above the middle: its middle lies towards `to`, it goes `degrees` far, anticlockwise if they are more than 0. */
function arc(axis, to, high, wide, degrees) {
  const a = unit(axis), k = dot(a, to), u = unit(to.map((v, i) => v - k * a[i])), start = u.map(v => v * wide);
  return row(f => on(spin(a, degrees * (f - .5)), start).map((v, i) => v + a[i] * high));
}
/** The arrows of a movement (a step of cube.js), seen from `eye`. A corner behind has its arrow on the side towards us: a clockwise turn would look the other way on its far side. A twist has it on the outer side of the corner, so that the leaves in front stay free. */
export function arrows({ kind, what }, eye) {
  if (kind === 'turn' || kind === 'twist') { const back = what.endsWith("'"), c = corner(what.replace("'", '')), out = ['L', 'B', 'D'].filter(f => dot(AXIS[f], c) > 0); return [arc(c, c.map((v, i) => (kind === 'twist' && out.length === 1 ? (AXIS[out[0]][i]) : i === (c[2] < 0 ? 2 : 0) ? 0 : v)), kind === 'turn' ? 1.02 : 1.35, kind === 'turn' ? 1.08 : .62, (back ? 1 : -1) * (kind === 'turn' ? 120 : 200))]; }
  if (kind === 'all') return ['URF', 'ULF', 'URB', 'DRF'].map(corner).map(c => arc(c, eye.map((v, i) => v + AXIS.U[i]), 1.5, .5, Math.sign(what) * 230));
  const [axis, degrees] = kind === 'cube' ? [AXIS.U, what] : held(what); if (!degrees) return [];
  const near = dot(unit(axis), eye), to = Math.abs(near) > .9 ? AXIS.U : eye.map((v, i) => v - near * unit(axis)[i]);      // round the side that we see
  return [arc(axis, to, near < 0 ? -.55 : .1, 1.72, Math.sign(degrees) * 95)];
}
const PURPLE = ['#b05cff', '#7a1fd1'];
/** Draws one, thick, growing and purple with a white rim: pts on the picture, s: how big. */
export function arrow(g, pts, s) {
  const [light, deep] = PURPLE, len = [0]; pts.forEach((p, i) => { if (i) len.push(len[i - 1] + Math.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1])); });
  const all = len[len.length - 1], head = Math.min(.5 * s, all * .42), left = [], right = [], K = 28;
  const at = l => { let i = 1; while (i < pts.length - 1 && len[i] < l) i++; const f = (l - len[i - 1]) / (len[i] - len[i - 1] || 1), a = pts[i - 1], b = pts[i], h = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, (b[0] - a[0]) / h, (b[1] - a[1]) / h]; };
  const put = (l, w) => { const [x, y, dx, dy] = at(l); left.push([x - dy * w, y + dx * w]); right.push([x + dy * w, y - dx * w]); };
  for (let i = 0; i <= K; i++) { const l = (all - head) * i / K; put(l, s * (.05 + .075 * l / (all - head))); } put(all - head, .27 * s);
  const shape = [...left, pts[pts.length - 1], ...right.reverse()], paint = g.createLinearGradient(...pts[0], ...pts[pts.length - 1]); paint.addColorStop(0, light); paint.addColorStop(1, deep);
  g.save(); g.lineJoin = g.lineCap = 'round'; g.beginPath(); shape.forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.closePath();
  g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = .14 * s; g.shadowOffsetY = .05 * s; g.strokeStyle = '#fff'; g.lineWidth = .15 * s; g.stroke(); g.shadowColor = 'transparent';
  g.fillStyle = paint; g.fill(); g.strokeStyle = 'rgba(0,0,0,.25)'; g.lineWidth = .015 * s; g.stroke(); g.restore();
}
