// The whole puzzle turns (#260): the axis out of the side that is seen and a ring round it, as solid things: round rods with cones, purple with a white edge, as the arrows. Painted on the canvas of the picture, over the puzzle, so no app's render.js has to know them (the Polaris app has its own in WebGL).
// Which one it is, each app says in its src/arrows.js: { pts: the ring, axis: to the middle of the side that is seen, far: where the axis ends, in parts of axis }; whole() below makes it. In draw.js:  a.axis ? solid(g, p => this.at(p), a) : arrow(...)
import { row } from './arrow.js';
const dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0), cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], unit = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); }, plus = (a, b, k) => a.map((v, i) => v + b[i] * k);
const AROUND = 14, PURPLE = [150, 62, 236], EDGE = .045;

/** The ring for a turn of the whole puzzle about axis (from the middle of the puzzle to the middle of a side that is seen). way: 1 against the clock for who looks at that side, -1 with it. r: how wide, up: how high above that side, both in parts of axis; eye: where the reader stands. It is open at the front, where its head is. */
export function whole(axis, way, { r = .67, up = 1.3, far = 1.85, eye = [1, 1, 1] } = {}) {
  const n = unit(axis), l = Math.hypot(...axis), u = unit(plus(eye, n, -dot(eye, n))), v = cross(n, u);
  return [{ pts: row(f => { const t = way * (-245 + 285 * f) * Math.PI / 180; return axis.map((a, i) => a * up + l * r * (u[i] * Math.cos(t) + v[i] * Math.sin(t))); }, 48), axis, far }];
}
/** The flat pieces of a rod along the points, round at its start, with a cone at its end: [four corners, the direction each looks]. more: so much thicker everywhere, for the white edge. */
function rod(out, pts, r, long, wide, more) {
  const dir = pts.map((p, i) => unit(plus(pts[Math.min(i + 1, pts.length - 1)], pts[Math.max(i - 1, 0)], -1))), d = dir[dir.length - 1], end = pts[pts.length - 1], R = r + more, W = wide + more, s = W / Math.hypot(W, long); let side = null, last = null;
  const back = plus(end, d, -more), tip = plus(end, d, long + more * 2.2);      // circles round the line: [middle, direction, radius, how much its surface looks forward]
  for (const [m, e, q, slope, cut] of [...[1, .8, .4].map(k => [plus(pts[0], dir[0], -R * k), dir[0], R * Math.sqrt(1 - k * k), -k]), ...pts.map((p, i) => [p, dir[i], R, 0]), [back, d, R, -1, true], [back, d, W, -1], [back, d, W, s, true], [tip, d, 0, s]]) {
    side = unit(side ? plus(side, e, -dot(side, e)) : cross(e, Math.abs(e[1]) < .9 ? [0, 1, 0] : [1, 0, 0])); const over = cross(e, side);
    const circle = Array.from({ length: AROUND + 1 }, (_, i) => { const a = i / AROUND * 2 * Math.PI, o = side.map((v, k) => v * Math.cos(a) + over[k] * Math.sin(a)); return [plus(m, o, q), plus(o.map(v => v * Math.sqrt(1 - slope * slope)), e, slope)]; });
    if (last && !cut) for (let i = 0; i < AROUND; i++) out.push([[last[i][0], last[i + 1][0], circle[i + 1][0], circle[i][0]], plus(last[i][1], circle[i + 1][1], 1)]);
    last = circle;
  }
}
/** Draws one on g. at(p): where a point of space is on the canvas. */
export function solid(g, at, { pts, axis, far, bold = 1 }) {
  const k = Math.hypot(...axis) / 1.5, o = at([0, 0, 0]), [x, y] = [0, 1].map(j => [[1, 0, 0], [0, 1, 0], [0, 0, 1]].map(e => at(e)[j] - o[j])), eye = unit(cross(y, x)), lamp = unit(plus(unit(plus(unit(x), unit(y), -1.6)), eye, 1.3));
  const draw = more => {
    const all = [], b = bold * k; if (far) rod(all, [1, 1.1, far - .24 * Math.sqrt(bold)].map(f => axis.map(v => v * f)), .075 * b, .4 * k * Math.sqrt(bold), .19 * b, more); rod(all, pts, .062 * b, .36 * k * Math.sqrt(bold), .18 * b, more);
    const faces = all.map(([q, n]) => ({ q, n: unit(n), deep: q.reduce((s, p) => s + dot(p, eye), 0) })).filter(f => dot(f.n, eye) > -.25).sort((a, b) => a.deep - b.deep);
    for (const { q, n } of faces) {
      const l = Math.max(0, dot(n, lamp)), shine = l ** 18 * .45, c = more ? '#fff' : `rgb(${PURPLE.map(v => Math.round(Math.min(255, v * (.5 + .62 * l) + 255 * shine))).join()})`;
      g.beginPath(); q.forEach((p, i) => (i ? g.lineTo(...at(p)) : g.moveTo(...at(p)))); g.closePath(); g.fillStyle = g.strokeStyle = c; g.fill(); g.stroke();
    }
  };
  g.save(); g.lineJoin = 'round'; g.lineWidth = Math.max(.6, Math.hypot(...x) * .006 * k); draw(EDGE * k * bold); draw(0); g.restore();
}
