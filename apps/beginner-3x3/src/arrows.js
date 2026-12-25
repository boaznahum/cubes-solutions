// The arrows on the cube: thick, tapered, with a white rim, in the colour of what they speak of (orange: the piece, cyan: its place).
// An arrow is a row of points in space; draw.js puts them on the picture.
import { PLACE, SPIN, spec, square } from './cube.js';
const LIFT = .1, out = id => PLACE[id].map((v, i) => v + SPIN[id][i] * (.5 + LIFT));      // the middle of a square, a little above it
const spun = ([x, y, z], axis, a) => { const c = Math.cos(a), s = Math.sin(a); return axis === 0 ? [x, y * c - z * s, y * s + z * c] : axis === 1 ? [x * c + z * s, y, z * c - x * s] : [x * c - y * s, x * s + y * c, z]; };
const seen = id => 'URF'.includes(id[0]);
/** The way of the piece at `at` in this turn: the square of it that stays in sight, on the round of the turn. from, to: the part of it that is drawn. */
export function ride(at, move, from = .16, to = .86) {
  const [axis, , k] = spec(move), full = (k === 3 ? -1 : k) * Math.PI / 2, ids = [...at].map(f => square(at, f)), id = ids.find(i => SPIN[i][axis] && seen(i)) || ids.find(seen) || ids[0];
  return Array.from({ length: 33 }, (_, i) => spun(out(id), axis, full * (from + (to - from) * i / 32)));
}
/** From one square to another on the same face, bowed to the side: bow > 0 to the left of the way. */
export function bow(a, b, face, by = .35, trim = .14) {
  const p = out(square(a, face)), q = out(square(b, face)), n = SPIN[square(a, face)], d = q.map((v, i) => v - p[i]), side = [n[1] * d[2] - n[2] * d[1], n[2] * d[0] - n[0] * d[2], n[0] * d[1] - n[1] * d[0]];
  return Array.from({ length: 33 }, (_, i) => { const t = trim + (1 - 2 * trim) * i / 32; return p.map((v, j) => v + d[j] * t + side[j] * by * 4 * t * (1 - t)); });
}
/** What a whole algorithm does, before its first turn: list of [from, to] on the top. Two that change places are one arrow with a head at each end. */
export const onTop = list => list.filter(([a, b], i) => !list.slice(0, i).some(([c, d]) => c === b && d === a)).map(([a, b]) => { const both = list.some(([c, d]) => c === b && d === a); return { pts: both ? half(a, b) : bow(a, b, 'U', .34, .1), colour: 'purple', both }; });
/** Half of a round from one square of the top to another, by the outside: clockwise from a to b. */
function half(a, b, r = .98, gap = .12) {
  const p = out(square(a, 'U')), q = out(square(b, 'U')), mid = p.map((v, i) => (v + q[i]) / 2), from = Math.atan2(p[2] - mid[2], p[0] - mid[0]);
  return Array.from({ length: 33 }, (_, i) => { const t = from + gap + (Math.PI - 2 * gap) * i / 32; return [mid[0] + r * Math.cos(t), mid[1], mid[2] + r * Math.sin(t)]; });
}
export const COLOUR = { orange: ['#ff8a1f', '#e25f00'], cyan: ['#29d3f2', '#0091b8'], purple: ['#b05cff', '#7a1fd1'] };
/** Draws one: pts on the picture, s = the length of a cubie there. both: a head at each end, for two that change places. */
export function arrow(g, pts, s, colour = 'orange', both = false) {
  const [light, deep] = COLOUR[colour], len = [0]; pts.forEach((p, i) => { if (i) len.push(len[i - 1] + Math.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1])); });
  const all = len[len.length - 1], head = Math.min(.5 * s, all * .42), at = l => { let i = 1; while (i < pts.length - 1 && len[i] < l) i++; const f = (l - len[i - 1]) / (len[i] - len[i - 1] || 1), a = pts[i - 1], b = pts[i], h = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, (b[0] - a[0]) / h, (b[1] - a[1]) / h]; };
  const left = [], right = [], N = 28, l0 = both ? head : 0, put = (l, w) => { const [x, y, dx, dy] = at(l); left.push([x - dy * w, y + dx * w]); right.push([x + dy * w, y - dx * w]); };
  if (both) { left.push(at(0).slice(0, 2)); put(head, .27 * s); }
  for (let i = 0; i <= N; i++) { const t = i / N; put(l0 + (all - head - l0) * t, s * (both ? .115 : .05 + .075 * t)); }
  put(all - head, .27 * s);
  // the point goes on in the direction of the last bit of the shaft
  const end = pts[pts.length - 1], shape = [...left, end, ...right.reverse()], path = () => { g.beginPath(); shape.forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.closePath(); };
  const paint = g.createLinearGradient(...pts[0], ...end); paint.addColorStop(0, both ? deep : light); paint.addColorStop(1, deep);
  g.save(); g.lineJoin = g.lineCap = 'round';
  g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = .14 * s; g.shadowOffsetY = .05 * s; g.strokeStyle = '#fff'; g.lineWidth = .15 * s; path(); g.stroke(); g.shadowColor = 'transparent';
  g.fillStyle = paint; g.fill(); g.strokeStyle = 'rgba(0,0,0,.25)'; g.lineWidth = .015 * s; g.stroke(); g.restore();
}
