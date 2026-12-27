// The arrows on the Skewb, before a turn: which way it goes. Thick, tapered, purple with a white rim.
// An arrow is a row of points, in space or on the picture (two numbers); draw.js puts them in the canvas.
import { AXIS, spec, spun } from './cube.js';
import { FLOAT, onPicture } from './render.js';
const LIFT = 1.1, row = f => Array.from({ length: 33 }, (_, i) => f(i / 32));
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
/** A centre goes to another face. From the back: from the face that floats there, over the edge to the top. */
function centre(a, b) {
  const [p, q] = [AXIS[a], AXIS[b]], go = t => over(p.map((v, i) => v * Math.cos(t) + q[i] * Math.sin(t)));
  if (a !== 'B') return row(f => go((.1 + .8 * f) * Math.PI / 2));
  const from = FLOAT.B.map((v, i) => v - [.35, -.1][i]), to = onPicture(q).map((v, i) => v + [.12, .08][i]), mid = [1.15, 1.95];
  return row(f => [0, 1].map(i => from[i] * (1 - f) ** 2 + 2 * mid[i] * f * (1 - f) + to[i] * f * f));
}
const KIND = { turn: m => [{ pts: turn(m) }], hands: m => [{ pts: hands(m) }], centre: (a, b) => [{ pts: centre(a, b) }] };
/** ['turn', move]; ['hands', move]: the whole Skewb; ['centre', from, to] */
export const drawn = list => list.flatMap(([kind, ...a]) => KIND[kind](...a));

const PURPLE = ['#b05cff', '#7a1fd1'];
/** Draws one: pts on the picture, s = a third of the Skewb there. both: a head at each end, for two that change places. */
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
