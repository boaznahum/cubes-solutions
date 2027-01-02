// The arrows on the barrel, before the first turn: what will happen. Thick, tapered, purple with a white rim; a ring with its axis when the whole barrel turns (#260).
// An arrow is a row of points in space; draw.js puts them on the picture. Without a page: the tests use it too.
import { PLACE, isWhole, spec } from './barrel.js';
import { middle } from './shape.js';
import { EYE, round as spin } from './render.js';
import { row } from '../../shared/arrow.js';
import { whole } from '../../shared/solid.js';

const LIFT = 1.07, unit = v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); }, dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0), cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
/** In this direction from the middle of the barrel, a little above its surface; softly over the rim. */
const over = d => { const k = LIFT / (Math.hypot(d[0], d[2]) ** 10 + Math.abs(d[1]) ** 10) ** .1; return d.map(v => v * k); };
/** A turn of one corner: round this corner, on the side of it that the reader sees best. */
function turn(move) {
  const { corner } = spec(move), n = unit(PLACE[corner]), u = unit(EYE.map((v, i) => v - dot(EYE, n) * n[i])), w = cross(n, u), way = move.endsWith("'") ? 1 : -1, wide = .62;
  return { pts: row(f => { const t = way * (f - .5) * 2.25; return over(n.map((v, i) => v * Math.cos(wide) + (u[i] * Math.cos(t) + w[i] * Math.sin(t)) * Math.sin(wide))); }) };
}
/** From the piece in one place to another place, the shortest way over the surface. short: so much is left free at both ends. */
function to(a, b, more = {}, short = .1) {
  const p = unit(middle(a)), q = unit(middle(b)), all = Math.acos(Math.max(-1, Math.min(1, dot(p, q))));
  return { pts: row(f => { const t = short + (1 - 2 * short) * f; return over(p.map((v, i) => (v * Math.sin((1 - t) * all) + q[i] * Math.sin(t * all)) / Math.sin(all))); }), ...more };
}
/** The whole barrel turns: its axis and a ring. */
export const ring = move => (move === 'flip' ? whole([0, 0, 1], 1, { r: .8, up: 1.35, far: 1.8, eye: EYE }) : whole([0, 1, 0], move === "y'" ? -1 : 1, { r: .62, up: 1.3, far: 1.75, eye: EYE }));
/** ['turn', move]: a corner, or the whole barrel; ['to', from, to]: a piece goes there; ['round', a, b, c]: each of them to the next place; ['swap', a, b]: these two change places. */
const KIND = { turn: move => (isWhole(move) ? ring(move) : [turn(move)]), to: (a, b) => [to(a, b)], swap: (a, b) => [to(a, b, { both: true })], round: (...l) => l.map((a, i) => to(a, l[(i + 1) % l.length], {}, .16)) };
export const drawn = list => list.flatMap(([kind, ...a]) => KIND[kind](...a));
