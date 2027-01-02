// The purple arrows before a turn: what it will do, or where the moves of a case take the piece. As in the 3x3 app: thick, tapered, with a white rim.
// An arrow is a row of points in space; draw.js puts them on the picture. ['turn', move]: the layers go this way, the whole cube too;
// ['turn', move, at]: the piece on this square goes with its face; ['to', from, to]: from one square to another, over the edge of the cube;
// ['tile', from, to]: a long tile ('F52 F42') or one square ('F52'), from the place where it lies to the one where the moves leave it, also on a face that floats next to the cube.
// A fourth word, 'swap': two change places, so each arrow has a wide bow on its own side.
// Step 5 has the arrows of the 3x3 app (#81), on the big 3x3: ['swap', a, b]: two on the top change places; ['round', a, b, c]: each to the next, on the top; ['in', side]: the top front edge goes down to the right (1) or the left (-1);
// ['turn', move, at, times]: the same turn so many times, one long arrow; ['go', a, b]: one colour of an edge goes from square a to square b, and where its piece turns over on the way a round sign stands on the arrow; ['tip']: the corner stays at the bottom front right, and its lower side comes to the right;
// ['pop']: out of the front right to the top, dashed: it only gets out; ['roll', side, top]: this side comes up; ['drop', side, top]: the top goes down to this side. a, b, side, top: squares.
import { PLACE, SPIN, moved, pieceOf, spec } from './cube.js';
import { row as points } from '../../shared/arrow.js';
import { whole } from '../../shared/solid.js';

const LIFT = .12, row = f => points(f, 40), FLOOR = -4.6;      // FLOOR: so far down the bottom face floats (draw.js)
const out = id => PLACE[id].map((v, i) => v + SPIN[id][i] * (.5 + LIFT) + (id[0] === 'D' && i === 1 ? FLOOR : 0));
/** How far a move turns about its axis, in the direction of [i, j] in cube.js. */
const sweep = move => { const k = spec(move)[2]; return (k === 3 ? -1 : k) * Math.PI / 2; };
/** Round the cube in the height of the layers that turn. The whole cube: the face that is wanted comes to the middle of the front. Twice: a long arrow, over both faces. */
function around(move, at, times = 1) {
  if (at) {                                                              // a piece with its layer: from where it is, as far as that is seen, to where it goes
    const [, layers] = spec(move), by = sweep(move) * times, way = Math.sign(by), [x, , z] = PLACE[at], goal = Math.atan2(x, z) + by, end = Math.atan2(Math.sin(goal), Math.cos(goal)), trim = x && z && Math.abs(x) === Math.abs(z) ? .23 : .1;
    const first = way < 0 ? Math.min(end - by - trim, 2.33) : Math.max(end - by + trim, -.76), last = end - way * trim, high = layers.reduce((a, b) => a + b, 0) / layers.length;
    return row(f => { const t = first + (last - first) * f, r = (2.5 + LIFT) / (Math.abs(Math.cos(t)) ** 8 + Math.abs(Math.sin(t)) ** 8) ** (1 / 8); return [r * Math.sin(t), high, r * Math.cos(t)]; });
  }
  const [ax, layers] = spec(move), by = sweep(move), way = Math.sign(by), whole = layers.length === 5, high = whole ? 0 : layers.reduce((a, b) => a + b, 0) / layers.length;
  const half = Math.abs(by) > 2, start = half ? (way < 0 ? 2.25 : -.7) : whole ? -by : way < 0 ? Math.PI / 2 : 0, end = half ? (way < 0 ? -.55 : 2.1) : whole ? 0 : start + by;
  const put = (a, b) => { const p = [0, 0, 0]; p[ax] = high; p[(ax + 1) % 3] = a; p[(ax + 2) % 3] = b; return p; }, first = Math.max(-.76, Math.min(2.33, start));                   // behind the edges of the cube nothing is seen
  return row(f => { const t = first + (end - first) * f, r = (2.5 + LIFT) / (Math.abs(Math.cos(t)) ** 8 + Math.abs(Math.sin(t)) ** 8) ** (1 / 8); return put(r * Math.cos(t), r * Math.sin(t)); });
}
/** On the front, about its centre: a piece with its face. Next to the centre a little further out, else the arrow is too short to see. */
function wheel(move, at) {
  const by = sweep(move), way = Math.sign(by), [x, y] = PLACE[at], r = Math.max(1.6, Math.hypot(x, y)), start = Math.atan2(y, x);
  return row(f => { const t = start + by * f; return [r * Math.cos(t), r * Math.sin(t), 2.5 + LIFT]; });
}
/** From one square to another, pulled out on the way. */
function to(a, b) {
  const p = out(a), q = out(b), c = a[0] === 'D' ? [-.9, -1.2, 2.6] : p.map((v, i) => Math.max(v, q[i]) + (i ? .35 : -.35));
  return row(t => p.map((v, i) => v * (1 - t) ** 2 + 2 * c[i] * t * (1 - t) + q[i] * t * t));
}
/** The middle of a long tile or of a square, where it is drawn; and an even bow between two of them on the picture (right and up as the reader sees them). */
const FLOATS = { L: [FLOOR, 0, 0], B: [0, 0, FLOOR], D: [0, FLOOR, 0] }, dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0);
const middle = tile => { const [a, b = a] = tile.split(' '); return PLACE[a].map((v, i) => (v + PLACE[b][i]) / 2 + SPIN[a][i] * (.5 + LIFT) + (FLOATS[a[0]] || [0, 0, 0])[i]); };
const RIGHT = [1, 0, -1].map(v => v / Math.SQRT2), UPWARD = [-1, 2, -1].map(v => v / Math.sqrt(6));
/** How far apart they are on the picture. */
export const far = (a, b) => { const [p, q] = [a, b].map(middle), d = p.map((v, i) => v - q[i]); return Math.hypot(dot(d, RIGHT), dot(d, UPWARD)); };
function tile(a, b, swap) {
  const [p, q] = [a, b].map(t => { const m = middle(t); return [dot(m, RIGHT), dot(m, UPWARD)]; }), d = [q[0] - p[0], q[1] - p[1]], way = swap ? .75 : d[0] < 0 ? -.22 : .22, c = [(p[0] + q[0]) / 2 - way * d[1], (p[1] + q[1]) / 2 + way * d[0]];
  return row(t => { const [x, y] = p.map((v, i) => v * (1 - t) ** 2 + 2 * c[i] * t * (1 - t) + q[i] * t * t); return RIGHT.map((r, i) => r * x + UPWARD[i] * y); });
}
/** The arrows of the 3x3 app. bow: from one square of the top to another, a little to the side; half: half of a round, by the outside; roll: from a side over the edge to the top of the same piece; curve: from p to q, pulled to c. */
function bow(a, b, by = -.12, trim = .1) { const p = out(a), d = out(b).map((v, i) => v - p[i]); return row(f => { const t = trim + (1 - 2 * trim) * f, k = by * 4 * t * (1 - t); return [p[0] + d[0] * t + d[2] * k, p[1], p[2] + d[2] * t - d[0] * k]; }); }
function half(a, b, r = 1.96, gap = .12) { const p = out(a), m = out(b).map((v, i) => (v + p[i]) / 2), from = Math.atan2(p[2] - m[2], p[0] - m[0]); return row(f => { const t = from + gap + (Math.PI - 2 * gap) * f; return [m[0] + r * Math.cos(t), m[1], m[2] + r * Math.sin(t)]; }); }
function roll(side, top) { return row(f => { const t = (.02 + .96 * f) * Math.PI / 2, r = .5 + LIFT + .5 * Math.sin(2 * t); return PLACE[side].map((v, i) => v + r * (SPIN[side][i] * Math.cos(t) + SPIN[top][i] * Math.sin(t))); }); }
const curve = (p, c, q) => row(t => p.map((v, i) => v * (1 - t) ** 2 + 2 * c[i] * t * (1 - t) + q[i] * t * t));
const SIDE = { U: [0, 1, 0], D: [0, -1, 0], F: [0, 0, 1], R: [1, 0, 0], B: [0, 0, -1], L: [-1, 0, 0] }, AT = 17;      // AT: where on its arrow the round sign stands
/** The way of one colour of an edge of the top, out round the cube; to the other side of the top: round by the left, clear of the two other ways. (The 3x3 app's, on the big 3x3.) */
function go(a, b) {
  const end = id => { const at = pieceOf(id).map(x => x[0]), to = at.find(f => f !== 'U'); return [[0, 1, 2].map(i => 2 * at.reduce((s, f) => s + SIDE[f][i], 0) + SIDE[id[0]][i] * .62), SIDE[to]]; }, [s, from] = end(a), [e, to] = end(b), over = from.every((v, i) => v === -to[i]), tops = [a, b].filter(id => id[0] === 'U').length;
  const side = over ? [-1.1, 0, 0] : from.map((v, i) => v + to[i]), [wide, high] = tops === 2 ? [.75, .3] : over ? [1, .9] : tops ? [.25, .95] : [.55, .7];
  const c = s.map((v, i) => (v + e[i]) / 2 + (i === 1 ? high : side[i] * wide) * 5 / 3), cut = (x, f) => x.map((v, i) => v + (c[i] - v) * f);
  const pts = curve(cut(s, a[0] === 'B' ? .3 : .08), c, cut(e, .06)); return Object.assign(pts, tops === 1 ? { over: pts[AT] } : {});      // (a colour at the back is not seen: the arrow begins where it comes over the edge)
}
/** The round sign: a round arrow in a white disc, when the arrow has grown past it. s: one cubie of the big 3x3. */
export function turnsOver(g, [x, y], s) {
  const r = .2 * s, q = .52 * r, end = -.9;
  g.save(); g.translate(x, y); g.beginPath(); g.arc(0, 0, r, 0, 7); g.fillStyle = '#fff'; g.fill(); g.strokeStyle = g.fillStyle = '#6a14bd'; g.lineWidth = .13 * r; g.stroke();
  g.lineWidth = .24 * r; g.beginPath(); g.arc(0, 0, q, .2, end + 2 * Math.PI - .25); g.stroke();
  g.translate(q * Math.cos(end), q * Math.sin(end)); g.rotate(end); g.beginPath(); g.moveTo(-.42 * r, -.2 * r); g.lineTo(.42 * r, -.2 * r); g.lineTo(0, .42 * r); g.fill(); g.restore();
}
export const grown = a => a.over && a.pts.length > AT + 4;
/** From each of these pieces to the place where the moves leave it: a piece has two or three squares, and the arrow takes one that is in view before and after, and the shortest way. None for a piece that comes back to its place. */
export function leads(from, moves) {
  const seen = id => 'FRU'.includes(id[0]), end = p => moves.reduce(moved, p);
  return from.filter(p => !pieceOf(p.split(' ')[0]).includes(end(p).split(' ')[0])).map(p => {
    const ways = (p.includes(' ') ? [p] : [p, ...pieceOf(p).filter(id => id !== p)]).map(a => [a, end(a)]), cost = ([a, b]) => 100 * (!seen(a) + !seen(b)) + far(a, b);
    return ['tile', ...ways.sort((a, b) => cost(a) - cost(b))[0]];
  });
}
const KIND = { turn: (move, at, times) => (spec(move)[0] === 1 || !at ? around(move, at, times) : wheel(move, at)), to, tile, go, tip: () => curve([2.05, -2.62, 2.05], [2.85, -2.85, 2], [2.62, -1.6, 2]),
  swap: (a, b) => Object.assign(half(a, b), { both: true }), in: side => curve([0, 2.7, 1.8], side > 0 ? [.4, 1.8, 3.2] : [-.9, 2, 3.2], [1.67 * side, -.1, 2.7]), pop: () => Object.assign(curve([2.7, .15, 1.67], [2.9, 3.5, .9], [.2, 2.7, -1.5]), { dash: true }),
  roll: (side, top) => roll(side, top), drop: (side, top) => roll(side, top).reverse() };
/** Each: its points; both: a head at each end; dash: in pieces. */
export const drawn = list => list.flatMap(([kind, ...a]) => (kind === 'round' ? a.map((p, i) => bow(p, a[(i + 1) % a.length])) : [KIND[kind](...a)]));
/** The whole cube turns (#260): the axis out of the side that is seen, and a ring round it. */
export const ring = move => { const [ax] = spec(move); return whole([0, 1, 2].map(i => (i === ax ? 2.5 : 0)), Math.sign(sweep(move))); };
/** The same list for the Drawing: { pts, both, dash }, and for the whole cube its ring. */
export const arrows = list => list.flatMap(a => (a[0] === 'turn' && 'xyz'.includes(a[1][0]) ? ring(a[1]) : drawn([a]).map(pts => ({ pts, both: pts.both, dash: pts.dash, over: pts.over }))));
