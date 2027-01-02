// The arrows on the Skewb, before a turn: which way it goes. Thick, tapered, purple with a white rim.
// An arrow is a row of points, in space or on the picture (two numbers); draw.js puts them in the canvas.
import { AXIS, spec, spun } from './cube.js';
import { FLOAT, onPicture } from './render.js';
import { row } from '../../shared/arrow.js';
import { whole } from '../../shared/solid.js';
const LIFT = 1.1;
/** Out from the middle to just above the surface, round over the edges. */
const over = p => { const l = p.reduce((s, v) => s + Math.abs(v) ** 9, 0) ** (1 / 9); return p.map(v => v * LIFT / l); };
/** Right down, Left up: over the edge between the top and the front, round the corner that turns. */
function turn(move) {
  const t = spec(move), right = move[0] === 'R', up = move === 'R' || move === "L'", start = [right ? .2 : -.2, ...(up ? [.2, 1] : [1, .2])];
  return row(f => over(spun(t, start, .06 + .88 * f)));
}
/** The whole Skewb: round its sides, to the front (y); on its side: round on the front face. */
function hands(move) {
  if (move === 'side') return row(f => { const a = Math.PI * (.72 - .84 * f); return [.62 * Math.cos(a), .62 * Math.sin(a), LIFT]; });
  const from = { y: [1, 0, -.1], "y'": [-.1, 0, 1], y2: [1, 0, -.8] }[move], part = move === 'y2' ? .8 : 1;
  return row(f => over(spun(spec(move), from, part * f)));
}
/** A corner goes to another place: across the face that both show (#265). */
function corner(a, b) {
  const f = [...a].find(x => b.includes(x) && 'URF'.includes(x)), spot = at => [...at].reduce((s, x) => s.map((v, i) => v + AXIS[x][i] * (x === f ? LIFT : .64)), [0, 0, 0]), [p, q] = [spot(a), spot(b)];
  return row(t => p.map((v, i) => v + (q[i] - v) * t));
}
/** A way on the picture, bent towards `mid`. */
const bent = (from, mid, to) => row(f => [0, 1].map(i => from[i] * (1 - f) ** 2 + 2 * mid[i] * f * (1 - f) + to[i] * f * f));
/** A centre goes to another face. From the back: from the face that floats there, over the edge to the top. To the back: round the right side. */
function centre(a, b) {
  if (b === 'B') return bent(onPicture([.25, -.2, LIFT]), [2.7, -1.75], FLOAT.B.map((v, i) => v + [.05, -.3][i]));
  const [p, q] = [AXIS[a], AXIS[b]], go = t => over(p.map((v, i) => v * Math.cos(t) + q[i] * Math.sin(t)));
  if (a !== 'B') return row(f => go((.1 + .8 * f) * Math.PI / 2));
  const from = FLOAT.B.map((v, i) => v - [.35, -.1][i]), to = onPicture(q).map((v, i) => v + [.12, .08][i]), mid = [1.15, 1.95];
  return bent(from, mid, to);
}
/** Where the reader stands: the direction that is a point on the picture. */
const EYE = (([x, y]) => [x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2], x[0] * y[1] - x[1] * y[0]])([0, 1].map(j => [[1, 0, 0], [0, 1, 0], [0, 0, 1]].map(e => onPicture(e)[j])));
/** The whole Skewb turns (#260): the axis out of the side that is seen, and a ring round it. */
export const ring = move => { const { axis, by } = spec(move); return whole(axis, Math.sign(by), { eye: EYE }); };
const KIND = { turn: m => [{ pts: turn(m) }], hands: ring, corner: (a, b) => [{ pts: corner(a, b) }], centre: (a, b) => [{ pts: centre(a, b) }] };
/** ['turn', move]; ['hands', move]: the whole Skewb; ['centre', from, to]; ['corner', from, to] */
export const drawn = list => list.flatMap(([kind, ...a]) => KIND[kind](...a));
