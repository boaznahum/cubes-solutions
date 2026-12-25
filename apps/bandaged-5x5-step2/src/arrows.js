// The purple arrows before a turn: what it will do, or where the moves of a case take the piece. As in the 3x3 app: thick, tapered, with a white rim.
// An arrow is a row of points in space; draw.js puts them on the picture. ['turn', move]: the layers go this way, the whole cube too;
// ['turn', move, at]: the piece on this square goes with its face; ['to', from, to]: from one square to another, over the edge of the cube;
// ['tile', from, to]: a long tile ('F52 F42') or one square ('F52'), from the place where it lies to the one where the moves leave it, also on a face that floats next to the cube.
// A fourth word, 'swap': two change places, so each arrow has a wide bow on its own side.
import { PLACE, SPIN, spec } from './cube.js';

const LIFT = .12, row = f => Array.from({ length: 41 }, (_, i) => f(i / 40)), FLOOR = -4.6;      // FLOOR: so far down the bottom face floats (draw.js)
const out = id => PLACE[id].map((v, i) => v + SPIN[id][i] * (.5 + LIFT) + (id[0] === 'D' && i === 1 ? FLOOR : 0));
/** How far a move turns about its axis, in the direction of [i, j] in cube.js. */
const sweep = move => { const k = spec(move)[2]; return (k === 3 ? -1 : k) * Math.PI / 2; };
/** Round the cube in the height of the layers that turn. The whole cube: the face that is wanted comes to the middle of the front. Twice: a long arrow, over both faces. */
function around(move) {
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
const KIND = { turn: (move, at) => (spec(move)[0] === 1 ? around(move) : wheel(move, at)), to, tile };
export const drawn = list => list.map(([kind, ...a]) => KIND[kind](...a));

const LIGHT = '#b05cff', DEEP = '#7a1fd1';
/** Draws one: pts on the picture, s = its size. */
export function arrow(g, pts, s) {
  const len = [0]; pts.forEach((p, i) => { if (i) len.push(len[i - 1] + Math.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1])); });
  const all = len[len.length - 1], head = Math.min(.5 * s, all * .42), left = [], right = [];
  const put = (l, w) => { let i = 1; while (i < pts.length - 1 && len[i] < l) i++; const f = (l - len[i - 1]) / (len[i] - len[i - 1] || 1), a = pts[i - 1], b = pts[i], h = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, dx = (b[0] - a[0]) / h * w, dy = (b[1] - a[1]) / h * w, x = a[0] + (b[0] - a[0]) * f, y = a[1] + (b[1] - a[1]) * f; left.push([x - dy, y + dx]); right.push([x + dy, y - dx]); };
  if (!(all > 0)) return;
  for (let i = 0; i <= 28; i++) { const l = (all - head) * i / 28; put(l, s * (.05 + .075 * l / (all - head))); }
  put(all - head, .27 * s);
  const paint = g.createLinearGradient(...pts[0], ...pts[pts.length - 1]); paint.addColorStop(0, LIGHT); paint.addColorStop(1, DEEP);
  g.save(); g.lineJoin = g.lineCap = 'round'; g.beginPath(); [...left, pts[pts.length - 1], ...right.reverse()].forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.closePath();
  g.shadowColor = 'rgba(0,0,0,.45)'; g.shadowBlur = .14 * s; g.shadowOffsetY = .05 * s; g.strokeStyle = '#fff'; g.lineWidth = .15 * s; g.stroke(); g.shadowColor = 'transparent';
  g.fillStyle = paint; g.fill(); g.restore();
}
