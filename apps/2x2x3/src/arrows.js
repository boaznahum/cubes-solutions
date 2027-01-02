// The arrows on the cube, before the first turn of an algorithm: what it will do. Thick, tapered, purple with a white rim.
// An arrow is a row of points in space; draw.js puts them on the picture.
import { HALVES, PLACE, SPIN, quarters, square } from './cube.js';
import { row } from '../../shared/arrow.js';
import { whole } from '../../shared/solid.js';
const LIFT = .1, SIDE = HALVES[0] + LIFT, out = id => PLACE[id].map((v, i) => v + SPIN[id][i] * (.5 + LIFT));      // the middle of a square, a little above it
const ANGLE = at => Math.atan2(at.includes('F') ? 1 : at.includes('B') ? -1 : 0, at.includes('R') ? 1 : at.includes('L') ? -1 : 0);      // where a piece stands round the cube: right 0, front a quarter
/** From one square to another on the same face, bowed to the side: bow > 0 to the left of the way. */
function bow(a, b, face, by = .35, trim = .14) {
  const p = out(square(a, face)), q = out(square(b, face)), n = SPIN[square(a, face)], d = q.map((v, i) => v - p[i]), side = [n[1] * d[2] - n[2] * d[1], n[2] * d[0] - n[0] * d[2], n[0] * d[1] - n[1] * d[0]];
  return row(f => { const t = trim + (1 - 2 * trim) * f; return p.map((v, j) => v + d[j] * t + side[j] * by * 4 * t * (1 - t)); });
}
/** Round the cube in a row at the height y, from one angle to another: along its sides, round its edges. */
const round = (from, to, y) => row(f => { const t = from + (to - from) * f, r = SIDE / (Math.abs(Math.cos(t)) ** 8 + Math.abs(Math.sin(t)) ** 8) ** (1 / 8); return [r * Math.cos(t), y, r * Math.sin(t)]; });
/** How far a layer turns, as an angle from the right side to the front. */
export const sweep = move => -quarters(move) * Math.PI / 2;
/** Along the layer that turns, from a piece to where it goes: U a round on the top, D and E along their row, as far as that is seen. */
function layer(move, from, times = 1) {
  const by = sweep(move) * times, way = Math.sign(by), goal = from ? ANGLE(from) + by : Math.PI / 2, end = Math.atan2(Math.sin(goal), Math.cos(goal)), start = end - by;
  if (move[0] === 'U') return row(f => { const t = start + way * .06 + (by - way * .12) * f; return [.72 * Math.cos(t), HALVES[1] + LIFT, .72 * Math.sin(t)]; });
  const trim = from ? .23 : 0, first = way < 0 ? Math.min(start - trim, Math.PI * .76) : Math.max(start + trim, -Math.PI * .26), last = end - way * trim;      // (behind the edge of the cube nothing is seen)
  if ((last - first) * way < .5) return round(way < 0 ? Math.PI * .7 : -Math.PI * .2, way < 0 ? -Math.PI * .2 : Math.PI * .7, move[0] === 'E' ? 0 : -1);      // it ends behind the cube: the way of the turn is enough
  return round(first, last, move[0] === 'E' ? 0 : -1);
}
/** Half a turn of a side that is seen: on that side, from the piece at the bottom front (R) or the bottom left (F) up and over to the top, as the side turns. */
function half(move) {
  const i = move[0] === 'R' ? 0 : 2, j = 2 - i, s = i ? -1 : 1, A = [s * .5, -.95], B = [s * .78, .4];      // (along the side, up): where it begins, and a quarter of a turn later
  return row(f => { const t = (.07 + .86 * f) * Math.PI, p = [0, A[1] * Math.cos(t) + B[1] * Math.sin(t), 0]; p[i] = SIDE; p[j] = A[0] * Math.cos(t) + B[0] * Math.sin(t); return p; });
}
/** The whole cube turns (#260): the axis out of the side that is seen, and a ring round it. */
export const ring = move => (move[0] === 'y' ? whole([0, HALVES[1], 0], Math.sign(quarters(move)), { r: .62, up: 1.25, far: 1.6 }) : whole([0, 0, HALVES[2]], Math.sign(quarters(move)), { r: 1, up: 1.45, far: 2.1 }));
/** What an algorithm does -> what is drawn: ['swap', a, b]: these two change places (two heads), corners on the top, middle pieces on the side that they share, or round the front edge when they are across from each other;
 *  ['round', a, b, c]: middle pieces, each to the next one; ['layer', move, from, times]: the piece at `from` goes round with its layer, so many times; ['layer', 'y']: the whole cube turns; ['half', move]: this side turns by half. */
const KIND = {
  swap: (a, b) => {
    if (a.length === 3) return [{ pts: bow(a, b, 'U', 0, a[1] === b[1] || a[2] === b[2] ? -.14 : .03), both: true }];
    const face = [...a].find(f => b.includes(f)); return [{ pts: face ? bow(a, b, face, 0, -.1) : round(Math.PI * .7, -Math.PI * .2, 0), both: true }];
  },
  round: (...l) => l.map((a, i) => [a, l[(i + 1) % l.length]]).map(([a, b]) => { const face = [...a].find(f => b.includes(f)); return { pts: face ? bow(a, b, face, 0, -.06) : a === 'FL' ? round(Math.PI * .7, -Math.PI * .2, -.42) : round(-Math.PI * .2, Math.PI * .7, -.42) }; }),
  layer: (move, from, times) => ('yz'.includes(move[0]) ? ring(move) : [{ pts: layer(move, from, times) }]),
  half: move => [{ pts: half(move) }],
};
export const drawn = list => list.flatMap(([kind, ...a]) => KIND[kind](...a));
