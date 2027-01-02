// The shape of the pieces, as in the guide's barrel.py: a cylinder, radius 1, height 2, cut from the middle outwards. A piece is the cone over its own field of the surface.
// Three nets are enough, each for one place: the corner UFR, the end edge UF, the long edge FR; home() turns or mirrors them to the others.
// On the surface there are two charts: the flat end [across, out], and the side [angle from the front, height].
import { PLACE, kind } from './barrel.js';

const DEG = Math.PI / 180, H = Math.PI / 2;
/** One half of an end edge, from its point over the rim, where both parts of its line meet (A). END: on the flat end; SIDE: on the side. DROP: half of the widest place of a long edge. */
const A = 19.5 * DEG;
export const END = [[0, .0481], [.3819, .43], [Math.sin(A), Math.cos(A)]], SIDE = [[0, .08], [.4782, .53], [A, 1]], DROP = .34, POWER = 2.2;
/** A wall has the piece's colour down to here; below it is black. */
export const DEEP = .62;
export const drop = a => DROP * (1 - Math.abs(Math.min(Math.abs(a), H) / (H / 2) - 1) ** POWER);

const onEnd = ([x, z]) => [x, 1, z], onSide = ([a, h]) => [Math.sin(a), h, Math.cos(a)];
const row = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n)), other = l => l.map(([x, z]) => [z, x]).reverse(), left = l => l.map(([x, y]) => [-x, y]).reverse(), beyond = l => l.map(([a, h]) => [H - a, h]).reverse();
const rim = (from, to) => row(Math.ceil(Math.abs(to - from) / (3 * DEG)), t => { const a = from + (to - from) * t; return [Math.sin(a), Math.cos(a)]; }).slice(1, -1);
const curve = row(36, t => [t * H, drop(t * H)]), DOWN = [...SIDE].reverse();
/** The fields, each on the flat end and on the side; and the line round both together. */
const FIELDS = {
  corner: { end: [[0, 0], ...END, ...rim(A, H - A), ...other(END)], side: [...DOWN, [0, 0], ...curve.slice(1, -1), [H, 0], ...beyond(DOWN)], round: [[0, 1, 0], ...END.map(onEnd), ...DOWN.map(onSide), ...curve.map(onSide), ...beyond(DOWN).map(onSide), ...other(END).map(onEnd)] },
  'end edge': { end: [...END, ...rim(A, -A), ...left(END).slice(0, -1)], side: [...DOWN, ...left(DOWN).slice(1)], round: [...END.map(onEnd), ...DOWN.map(onSide), ...left(DOWN).slice(1).map(onSide), ...left(END).slice(0, -1).map(onEnd)] },
  'long edge': { end: [], side: [...curve, ...curve.slice(1, -1).map(([a, h]) => [a, -h]).reverse()], round: [...curve, ...curve.slice(1, -1).map(([a, h]) => [a, -h]).reverse()].map(onSide) },
};
/** A field in triangles: cut into narrow strips from left to right, each strip into pieces with four corners. So a round side stays round. */
function strips(field, width) {
  const edges = field.map((p, i) => [p, field[(i + 1) % field.length]]).filter(([p, q]) => Math.abs(p[0] - q[0]) > 1e-9), xs = field.map(p => p[0]), lo = Math.min(...xs), hi = Math.max(...xs), out = [];
  const n = Math.ceil((hi - lo) / width), cuts = [...xs, ...row(n, t => lo + (hi - lo) * t)].sort((a, b) => a - b).filter((x, i, l) => !i || x - l[i - 1] > 1e-7);
  const at = ([p, q], x) => Math.round((p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0])) * 1e6) / 1e6;
  const quads = [], on = new Map(cuts.map(x => [x, []]));             // on each cut all corners of both strips: else light falls through where only one of them has a corner
  for (let i = 1; i < cuts.length; i++) {
    const [l, r] = [cuts[i - 1], cuts[i]], m = (l + r) / 2, over = edges.filter(([p, q]) => (p[0] < m) !== (q[0] < m)).sort((a, b) => at(a, m) - at(b, m));
    for (let k = 0; k + 1 < over.length; k += 2) { const q = [[l, at(over[k], l), at(over[k + 1], l)], [r, at(over[k], r), at(over[k + 1], r)]]; quads.push(q); for (const [x, lo_, hi_] of q) on.get(x).push(lo_, hi_); }
  }
  for (const q of quads) {
    const [L, R] = q.map(([x, a, b]) => [a, ...on.get(x).filter(y => y > a + 1e-7 && y < b - 1e-7).sort((u, v) => u - v).filter((y, i, l) => !i || y - l[i - 1] > 1e-7), b].map(y => [x, y]));
    for (let i = 0, j = 0; i < L.length - 1 || j < R.length - 1;) { const up = j === R.length - 1 || i < L.length - 1 && L[i + 1][1] <= R[j + 1][1]; out.push(L[i], R[j], up ? L[i + 1] : R[j + 1]); if (up) i++; else j++; }
  }
  return out;
}
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], unit = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); };
/** The net of a kind of piece: for each point its place, its direction, and 0 = on the flat end, 1 = on the side, 2 = a wall. */
export function net(name) {
  const { end, side, round } = FIELDS[name], V = [], put = (p, n, part) => V.push(...p, ...n, part);
  if (end.length) for (const p of strips(end, 9)) put(onEnd(p), [0, 1, 0], 0);
  for (const p of strips(side, 3 * DEG)) put(onSide(p), [Math.sin(p[0]), 0, Math.cos(p[0])], 1);
  const next = i => round[(i + 1) % round.length], mid = round.reduce((s, p) => s.map((v, k) => v + p[k])), way = round.reduce((s, p, i) => { const c = cross(p, next(i)); return s + c[0] * mid[0] + c[1] * mid[1] + c[2] * mid[2]; }, 0) > 0 ? -1 : 1;      // the walls look outwards
  round.forEach((p, i) => { const q = next(i), n = unit(cross(p, q)).map(v => v * way), P = p.map(v => v * .05), Q = q.map(v => v * .05); for (const v of [p, q, Q, p, Q, P]) put(v, n, 2); });
  return V;
}
/** From the place of the net to the home of a piece, by columns, as WebGL takes it. */
export function home(place) {
  const [x, y, z] = PLACE[place];
  return kind(place) === 'end edge' && x ? [0, 0, 1, 0, y, 0, x, 0, 0] : [x || 1, 0, 0, 0, y || 1, 0, 0, 0, z || 1];
}
/** The line round the field of a place, in space. */
export const outline = place => { const m = home(place); return FIELDS[kind(place)].round.map(p => [0, 1, 2].map(i => m[i] * p[0] + m[3 + i] * p[1] + m[6 + i] * p[2])); };
/** The field of a place as it lies before who looks at it: of the upper end from above (front down), or of a long place at the side in front; all from -1 to 1, across and down. */
export function field(place) { const m = home(place); return kind(place) === 'long edge' ? FIELDS['long edge'].round.map(p => [m[0] * p[0] + m[6] * p[2], -p[1]]) : FIELDS[kind(place)].end.map(([x, z]) => [m[0] * x + m[6] * z, m[2] * x + m[8] * z]); }
/** A point in the middle of a place: where an arrow begins or ends. */
export function middle(place) { const [x, y, z] = PLACE[place]; return x && y && z ? [x * .707, y * .74, z * .707] : !y ? [x * .707, 0, z * .707] : y > 0 ? [x * .62, 1, z * .62] : [x, -.66, z]; }
