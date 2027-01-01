// The axis of a corner and the ring round it as solid things: round rods with cones, for render.js, which gives them the light of the cube (#217).
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], unit = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); }, plus = (a, b, k) => a.map((v, i) => v + b[i] * k);
export const WIDE = 3.8;      // no point is farther from the middle; the numbers of a net are parts of it
const AROUND = 20;
/** Adds a body to the net: circles round a line, each [middle, direction, radius, how much its surface looks forward]. */
function sweep(net, circles) {
  let side = null; const first = net.at.length / 4;
  circles.forEach(([m, d, r, slope]) => {
    if (!side) side = unit(cross(d, Math.abs(d[1]) < .9 ? [0, 1, 0] : [1, 0, 0])); side = unit(plus(side, d, -side.reduce((s, v, i) => s + v * d[i], 0))); const up = cross(d, side);
    for (let i = 0; i <= AROUND; i++) { const a = i / AROUND * 2 * Math.PI, out = side.map((v, k) => v * Math.cos(a) + up[k] * Math.sin(a)), n = unit(plus(out.map(v => v * Math.sqrt(1 - slope * slope)), d, slope)); net.at.push(...plus(m, out, r).map(v => Math.round(v / WIDE * 32000)), 0); net.normal.push(...n.map(v => Math.round(v * 127)), 0); }
  });
  for (let j = 0; j < circles.length - 1; j++) for (let i = 0; i < AROUND; i++) { const k = first + j * (AROUND + 1) + i, l = k + AROUND + 1; net.index.push(k, k + 1, l + 1, k, l + 1, l); }
}
/** A rod along the points, round at its start, with a cone at its end: long and wide. more: so much thicker everywhere, for the white edge. */
function rod(net, pts, r, long, wide, more) {
  const dir = pts.map((p, i) => unit(plus(pts[Math.min(i + 1, pts.length - 1)], pts[Math.max(i - 1, 0)], -1))), n = pts.length - 1, R = r + more, W = wide + more, s = W / Math.hypot(W, long), end = pts[n], d = dir[n];
  sweep(net, [...[1, .8, .5, .2].map(k => [plus(pts[0], dir[0], -R * k), dir[0], R * Math.sqrt(1 - k * k), -k]), ...pts.map((p, i) => [p, dir[i], R, 0])]);
  const back = plus(end, d, -more), tip = plus(end, d, long + more * 2.2); sweep(net, [[back, d, 0, -1], [back, d, W, -1]]); sweep(net, [[back, d, W, s], [plus(tip, d, -.06), d, W * .06 / (long + more), s], [tip, d, 0, s]]);
}
/** The net of one arrow of arrows.js that has an axis; far 0: the ring alone. */
export function solid({ pts, axis: c, far, bold: b = 1 }, more = 0) {
  const net = { at: [], normal: [], index: [] }, line = [.9, .95, 1, far - .22].map(k => c.map(v => v * k)); if (far) rod(net, line, .055 * b, .4 * Math.sqrt(b), .13 * b, more); rod(net, pts, .045 * b, .29 * Math.sqrt(b), .12 * b, more); return net;
}
