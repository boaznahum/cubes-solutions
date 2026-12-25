// The arrows on the cube, before the first turn of an algorithm: what it will do. Thick, tapered, purple with a white rim.
// An arrow is a row of points in space; draw.js puts them on the picture.
import { PLACE, SPIN, square } from './cube.js';
const LIFT = .1, out = id => PLACE[id].map((v, i) => v + SPIN[id][i] * (.5 + LIFT));      // the middle of a square, a little above it
const row = f => Array.from({ length: 33 }, (_, i) => f(i / 32)), N = { U: [0, 1, 0], F: [0, 0, 1], R: [1, 0, 0], B: [0, 0, -1], L: [-1, 0, 0] };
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
/** From p to q, pulled to c on the way. */
const curve = (p, c, q) => row(t => p.map((v, i) => v * (1 - t) ** 2 + 2 * c[i] * t * (1 - t) + q[i] * t * t));
/** What an algorithm does -> what is drawn: ['swap', a, b]: they change places; ['round', a, b, c]: each to the next, on the top; ['in', side]: the top front edge goes down to the right (1) or the left (-1);
 *  ['pop']: out of the front right to the top, dashed: it only gets out; ['roll', at, face]: this side comes up; ['drop', at, face]: the top goes down to this side; ['glow', ...squares]: the next shape; ['dim', ...squares]: not in it any more. */
const KIND = {
  swap: (a, b) => [{ pts: half(a, b), both: true }],
  round: (...l) => l.map((a, i) => ({ pts: bow(a, l[(i + 1) % l.length], 'U', -.12, .1) })),
  in: side => [{ pts: curve([0, 1.6, 1.1], side > 0 ? [.25, 1.1, 1.9] : [-.55, 1.2, 1.9], [side, -.05, 1.6]) }],
  pop: () => [{ pts: curve([1.62, .1, 1], [1.75, 2.1, .55], [.12, 1.6, -.9]), dash: true }],
  roll: (at, face) => [{ pts: roll(at, face) }],
  drop: (at, face) => [{ pts: roll(at, face).reverse() }],
  glow: (...ids) => ids.map(id => ({ glow: flat(id) })),
  dim: (...ids) => ids.map(id => ({ glow: flat(id), dim: true })),
};
/** The corners of a square. */
function flat(id) { const m = PLACE[id].map((v, i) => v + SPIN[id][i] * .5), [i, j] = [0, 1, 2].filter(k => !SPIN[id][k]); return [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([a, b]) => { const c = [...m]; c[i] += .4 * a; c[j] += .4 * b; return c; }); }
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
/** A square of the top that will be in the next shape: yellow light with a purple rim. */
export function glow(g, pts, s, { strength = 1, dim = false } = {}) {
  g.save(); g.globalAlpha = strength; g.lineJoin = 'round'; g.beginPath(); pts.forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.closePath();
  if (dim) { g.fillStyle = 'rgba(120,118,110,.75)'; g.fill(); g.restore(); return; }
  g.shadowColor = '#fff27a'; g.shadowBlur = .5 * s; g.fillStyle = 'rgba(255,236,60,.8)'; g.fill(); g.shadowColor = 'transparent';
  g.strokeStyle = '#fff'; g.lineWidth = .15 * s; g.stroke(); g.strokeStyle = PURPLE[1]; g.lineWidth = .08 * s; g.stroke(); g.restore();
}
