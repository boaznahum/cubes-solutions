// The arrows on the cube, before the first turn of an algorithm: what it will do. Thick, tapered, purple with a white rim.
// An arrow is a row of points in space; draw.js puts them on the picture.
import { quarters, spec } from './cube.js';
import { STEP, looks, middle } from './spot.js';
import { row } from '../../shared/arrow.js';
import { whole } from '../../shared/solid.js';
const OUT = 2.75;      // so far out the hidden faces float, as in render.js
const LIFT = .1, FAR = 3 * STEP, out = (at, f) => middle(at, f).map((v, i) => v + looks(f)[i] * (STEP + LIFT));      // the middle of what a place shows on a face, a little above it; FAR: how far out an outer layer is
const N = { U: [0, 1, 0], D: [0, -1, 0], F: [0, 0, 1], R: [1, 0, 0], B: [0, 0, -1], L: [-1, 0, 0] };
/** From one square to another on the same face, bowed to the side: bow > 0 to the left of the way. */
function bow(a, b, face, by = .35, trim = .14) {
  const p = out(a, face), q = out(b, face), n = looks(face), d = q.map((v, i) => v - p[i]), side = [n[1] * d[2] - n[2] * d[1], n[2] * d[0] - n[0] * d[2], n[0] * d[1] - n[1] * d[0]];
  return row(f => { const t = trim + (1 - 2 * trim) * f; return p.map((v, j) => v + d[j] * t + side[j] * by * 4 * t * (1 - t)); });
}
/** Half of a round from one square of the top to another, by the outside: clockwise from a to b. */
function half(a, b, r = 1.06, gap = .12) {
  const p = out(a, 'U'), q = out(b, 'U'), mid = p.map((v, i) => (v + q[i]) / 2), from = Math.atan2(p[2] - mid[2], p[0] - mid[0]);
  return row(f => { const t = from + gap + (Math.PI - 2 * gap) * f; return [mid[0] + r * Math.cos(t), mid[1], mid[2] + r * Math.sin(t)]; });
}
/** From a square on a side over the edge of the cube to the top of the same piece. */
function roll(at, face) {
  const c = middle(at, face);
  return row(f => { const t = (.02 + .96 * f) * Math.PI / 2, r = .48 + .3 * Math.sin(2 * t); return c.map((v, i) => v + r * (N[face][i] * Math.cos(t) + N.U[i] * Math.sin(t))); });
}
/** The planes of the turns: the two axes in it that point to a side that is seen; which way a turn about its axis goes there; the layer. A layer at the back (D, L, B) is seen as a row. */
const PLANE = Object.fromEntries([['UuDdy', 0, 2, -1], ['RrLlx', 2, 1, -1], ['FfBbz', 0, 1, 1]].flatMap(([l, a, b, sign]) => [...l].map(f => [f, { a, b, sign, axis: 3 - a - b }])));
/** How far a turn goes in its plane. */
export const sweep = move => PLANE[move[0]].sign * quarters(move) * Math.PI / 2;
/** Along the layer that turns, from a piece to where it goes: a round on a face that is seen, or along its row, as far as that is seen. y, x: the whole cube: the face that is wanted comes to the front (y) or to the top (x). */
function layer(move, from, times = 1) {
  const { a, b, axis } = PLANE[move[0]], layers = spec(move)[1], seen = layers.includes(3), at = seen ? 1.5 + LIFT : layers.reduce((s, v) => s + v, 0) / layers.length * STEP, by = sweep(move) * times, way = Math.sign(by), put = (t, r) => { const p = []; p[a] = r * Math.cos(t); p[b] = r * Math.sin(t); p[axis] = at; return p; };
  const c = from ? [0, 1, 2].map(i => [...from].reduce((s, f) => s + (N[f]?.[i] ?? 0), 0)) : null, goal = c ? Math.atan2(c[b], c[a]) + by : move[0] === 'y' || way > 0 ? Math.PI / 2 : 0, end = Math.atan2(Math.sin(goal), Math.cos(goal)), start = end - by;
  if (seen) return row(f => put(start + way * .06 + (by - way * .12) * f, 1.08));
  const trim = !c ? 0 : from.length === 3 ? .23 : .1, first = way < 0 ? Math.min(start - trim, Math.PI * .76) : Math.max(start + trim, -Math.PI * .26), last = end - way * trim;      // (behind the edge of the cube nothing is seen)
  return row(f => { const t = first + (last - first) * f; return put(t, (1.5 + LIFT) / (Math.abs(Math.cos(t)) ** 8 + Math.abs(Math.sin(t)) ** 8) ** (1 / 8)); });
}
/** The whole cube turns (#260): the axis out of the side that is seen, and a ring round it, whose head comes to the front. */
export const ring = move => { const { axis } = PLANE[{ x: 'R', y: 'U', z: 'F' }[move[0]]]; return whole([0, 1, 2].map(i => (i === axis ? 1.5 : 0)), Math.sign(quarters(move))); };
/** From p to q, pulled to c on the way. */
const curve = (p, c, q) => row(t => p.map((v, i) => v * (1 - t) ** 2 + 2 * c[i] * t * (1 - t) + q[i] * t * t));
/** A corner goes from one place to another along a face that both have; a hidden face: on its picture, which floats beside the cube (#265). */
function along(a, b) {
  const face = [...'FRLB'].find(f => a.includes(f) && b.includes(f)), far = 'LB'.includes(face) ? OUT : 0, n = looks(face);
  return bow(a, b, face, -.12, .1).map(p => p.map((v, i) => v + n[i] * far));
}
/** The way of one colour of an edge of the top: from its square at a to its square at b, out round the cube; to the other side of the top: round by the left, clear of the two other ways. */
function go(a, fa, b, fb) {
  const at = (p, f) => [0, 1, 2].map(i => [...p].reduce((s, x) => s + N[x][i] * FAR, 0) + N[f][i] * .48), s = at(a, fa), e = at(b, fb), over = N[a[1]].every((v, i) => v === -N[b[1]][i]), tops = [fa, fb].filter(f => f === 'U').length;
  const side = over ? [-1.1, 0, 0] : N[a[1]].map((v, i) => v + N[b[1]][i]), [wide, high] = tops === 2 ? [.75, .3] : over ? [1, .9] : tops ? [.25, .95] : [.55, .7];
  const c = s.map((v, i) => (v + e[i]) / 2 + (i === 1 ? high : side[i] * wide)), cut = (x, f) => x.map((v, i) => v + (c[i] - v) * f);
  return curve(cut(s, fa === 'B' ? .3 : .08), c, cut(e, .06));      // (a yellow at the back is not seen: the arrow begins where it comes over the edge)
}
/** The corner at the bottom front right goes up to its place, white from this face to the top: beside the edge of the cube. */
const rise = face => { const i = face === 'R' ? 0 : 2, put = (x, y) => { const p = [FAR, y, FAR]; p[i] = x; return p; }; return curve(put(1.62, -FAR), put(1.95, 1.75), put(FAR, 1.62)); };
/** What an algorithm does -> what is drawn: ['swap', a, b]: they change places; ['round', a, b, c]: each to the next, on the top; ['in', side]: the top front edge goes down to the right (1) or the left (-1);
 *  ['layer', move, from, times]: the piece at `from` goes round with its layer, so many times; ['layer', move]: the whole cube turns; ['pop']: out of the front right to the top, dashed: it only gets out; ['roll', at, face]: this side comes up; ['go', a, face, b, face]: an edge of the top goes from a to b, and its yellow from this face of a to that face of b;
 *  ['up', place]: from the bottom to this point of the front (a centre piece);  ['rise', face]: the corner goes up to its place, this side comes to the top; ['tip']: it stays at the bottom, and its lower side comes to the right; ['down', a, b]: a corner goes from a down to b. */
const KIND = {
  swap: (a, b) => [{ pts: half(a, b), both: true }],
  round: (...l) => l.map((a, i) => ({ pts: bow(a, l[(i + 1) % l.length], 'U', -.12, .1) })),
  in: side => [{ pts: curve([0, 1.6, 1.1], side > 0 ? [.25, 1.1, 1.9] : [-.55, 1.2, 1.9], [side, -.05, 1.6]) }],
  layer: (move, from, times) => 'xyz'.includes(move[0]) ? ring(move) : [{ pts: layer(move, from, times) }],
  pop: () => [{ pts: curve([1.62, .1, 1], [1.75, 2.1, .55], [.12, 1.6, -.9]), dash: true }],
  roll: (at, face) => [{ pts: roll(at, face) }],
  rise: face => [{ pts: rise(face) }],
  tip: () => [{ pts: curve([1.05, -1.62, 1.05], [1.75, -1.75, 1], [1.62, -.75, 1]) }],
  down: (a, b) => [{ pts: along(a, b) }],
  up: to => { const p = to.map((v, i) => (i === 2 ? 1.5 + LIFT : v)); return [{ pts: curve([p[0], -1.62, 1.1], [p[0], -1.5, 2.3], [p[0], p[1] - .1, p[2]]) }]; },
  go: (a, fa, b, fb) => { const pts = go(a, fa, b, fb); return [{ pts, over: (fa === 'U') !== (fb === 'U') ? pts[AT] : null }]; },
};
const AT = 14;      // where on its arrow the sign stands
/** The sign on an arrow whose piece turns over on its way (a.over: where it stands): a round arrow in a white disc, when the arrow has grown past it. s: one cubie. */
export function turnsOver(g, [x, y], s) {
  const r = .2 * s, q = .52 * r, end = -.9;
  g.save(); g.translate(x, y); g.beginPath(); g.arc(0, 0, r, 0, 7); g.fillStyle = '#fff'; g.fill(); g.strokeStyle = g.fillStyle = '#6a14bd'; g.lineWidth = .13 * r; g.stroke();
  g.lineWidth = .24 * r; g.beginPath(); g.arc(0, 0, q, .2, end + 2 * Math.PI - .25); g.stroke();
  g.translate(q * Math.cos(end), q * Math.sin(end)); g.rotate(end); g.beginPath(); g.moveTo(-.42 * r, -.2 * r); g.lineTo(.42 * r, -.2 * r); g.lineTo(0, .42 * r); g.fill(); g.restore();
}
export const grown = a => a.over && a.pts.length > AT + 4;
export const drawn = list => list.flatMap(([kind, ...a]) => KIND[kind](...a));
