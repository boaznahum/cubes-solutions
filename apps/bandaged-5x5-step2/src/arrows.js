// The purple arrows before a turn: what it will do, or where the moves of a case take the piece. As in the 3x3 app: thick, tapered, with a white rim.
// An arrow is a row of points in space; draw.js puts them on the picture. ['turn', move]: the layers go this way, the whole cube too;
// ['turn', move, at]: the piece on this square goes with its face; ['to', from, to]: from one square to another, over the edge of the cube;
// ['tile', from, to]: a long tile ('F52 F42') or one square ('F52'), from the place where it lies to the one where the moves leave it, also on a face that floats next to the cube.
// A fourth word, 'swap': two change places, so each arrow has a wide bow on its own side.
// Step 5 has the arrows of the 3x3 app (#81), on the big 3x3: ['swap', a, b]: two on the top change places; ['round', a, b, c]: each to the next, on the top; ['in', side]: the top front edge goes down to the right (1) or the left (-1);
// ['pop']: out of the front right to the top, dashed: it only gets out; ['roll', side, top]: this side comes up; ['drop', side, top]: the top goes down to this side. a, b, side, top: squares.
import { PLACE, SPIN, spec } from './cube.js';

const LIFT = .12, row = f => Array.from({ length: 41 }, (_, i) => f(i / 40)), FLOOR = -4.6;      // FLOOR: so far down the bottom face floats (draw.js)
const out = id => PLACE[id].map((v, i) => v + SPIN[id][i] * (.5 + LIFT) + (id[0] === 'D' && i === 1 ? FLOOR : 0));
/** How far a move turns about its axis, in the direction of [i, j] in cube.js. */
const sweep = move => { const k = spec(move)[2]; return (k === 3 ? -1 : k) * Math.PI / 2; };
/** Round the cube in the height of the layers that turn. The whole cube: the face that is wanted comes to the middle of the front. Twice: a long arrow, over both faces. */
function around(move, at) {
  if (at) {                                                              // a piece with its layer: from where it is, as far as that is seen, to where it goes
    const [, layers] = spec(move), by = sweep(move), way = Math.sign(by), [x, , z] = PLACE[at], goal = Math.atan2(x, z) + by, end = Math.atan2(Math.sin(goal), Math.cos(goal)), trim = x && z && Math.abs(x) === Math.abs(z) ? .23 : .1;
    const first = way < 0 ? Math.min(end - by - trim, 2.33) : Math.max(end - by + trim, -.76), last = end - way * trim, high = layers.reduce((a, b) => a + b, 0) / layers.length;
    return row(f => { const t = first + (last - first) * f, r = (2.5 + LIFT) / (Math.abs(Math.cos(t)) ** 8 + Math.abs(Math.sin(t)) ** 8) ** (1 / 8); return [r * Math.sin(t), high, r * Math.cos(t)]; });
  }
  const [, layers] = spec(move), by = sweep(move), way = Math.sign(by), whole = layers.length === 5, high = whole ? 0 : layers.reduce((a, b) => a + b, 0) / layers.length;
  const half = Math.abs(by) > 2, start = half ? (way < 0 ? 2.25 : -.7) : whole ? -by : way < 0 ? Math.PI / 2 : 0, end = half ? (way < 0 ? -.55 : 2.1) : whole ? 0 : start + by;
  const first = Math.max(-.76, Math.min(2.33, start));                   // behind the edges of the cube nothing is seen
  return row(f => { const t = first + (end - first) * f, r = (2.5 + LIFT) / (Math.abs(Math.cos(t)) ** 8 + Math.abs(Math.sin(t)) ** 8) ** (1 / 8); return [r * Math.sin(t), high, r * Math.cos(t)]; });
}
/** On the front, about its centre: a piece with its face, or the whole cube over (z2). Next to the centre a little further out, else the arrow is too short to see. */
function wheel(move, at) {
  const by = sweep(move), way = Math.sign(by), [x, y] = at ? PLACE[at] : [-way * 1.9, 0], r = Math.max(1.6, Math.hypot(x, y)), start = Math.atan2(y, x), gap = at ? 0 : .12;
  return row(f => { const t = start + way * gap + (by - 2 * way * gap) * f; return [r * Math.cos(t), r * Math.sin(t), 2.5 + LIFT]; });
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
const KIND = { turn: (move, at) => (spec(move)[0] === 1 ? around(move, at) : wheel(move, at)), to, tile,
  swap: (a, b) => Object.assign(half(a, b), { both: true }), in: side => curve([0, 2.7, 1.8], side > 0 ? [.4, 1.8, 3.2] : [-.9, 2, 3.2], [1.67 * side, -.1, 2.7]), pop: () => Object.assign(curve([2.7, .15, 1.67], [2.9, 3.5, .9], [.2, 2.7, -1.5]), { dash: true }),
  roll: (side, top) => roll(side, top), drop: (side, top) => roll(side, top).reverse() };
/** Each: its points; both: a head at each end; dash: in pieces. */
export const drawn = list => list.flatMap(([kind, ...a]) => (kind === 'round' ? a.map((p, i) => bow(p, a[(i + 1) % a.length])) : [KIND[kind](...a)]));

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
