// The list "Moves" (#257): it has the moves of the steps, and each arrow goes the way in which the model turns the pieces.   node test/moves.mjs
import assert from 'node:assert';
import { CORNER, PLACE, PLACES, isWhole, moved, spec } from '../src/barrel.js';
import { MOVES, NAMES } from '../src/moves.js';
import { drawn } from '../src/arrows.js';
import { lessons, steps } from './sentences.mjs';
const used = new Set([...steps, ...lessons].flatMap(s => s.turn).filter(m => m.length < 3 || isWhole(m)))      /* a corner without a letter is named in words, and isn't in the list */, cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0), plus = l => l.reduce((s, v) => s.map((x, i) => x + v[i]), [0, 0, 0]), unit = v => v.map(x => x / Math.hypot(...v));
for (const m of used) assert(MOVES.includes(m) || m === "y'", `${m} is in the steps, not in the list`);      // y': the list has the other way round, y
for (const m of MOVES) { assert(used.has(m), `${m} is in the list, in no step`); assert(!isWhole(m) || NAMES[m], `${m} has no name`); } assert.equal(new Set(MOVES).size, MOVES.length);
for (const m of [...MOVES, "y'"]) {
  const axis = isWhole(m) ? (m === 'flip' ? [0, 0, 1] : [0, 1, 0]) : unit(PLACE[CORNER[m.replace("'", '')]]), way = dot(unit(plus(PLACES.map(p => cross(PLACE[p], PLACE[moved(p, m)])).concat([[1e-9, 1e-9, 1e-9]]))), axis);
  const arrows = drawn([['turn', m]]); assert(arrows.length, `${m}: no arrow`);
  for (const { pts } of arrows.filter(a => a.pts)) { const flat = pts.map(p => p.map((v, i) => v - dot(p, axis) * axis[i])), turned = dot(plus(flat.slice(1).map((p, i) => cross(flat[i], p))), axis); assert(Math.abs(turned) > .1, `${m}: the arrow isn't round the axis`); if (!/2|flip/.test(m.slice(1)) && m !== 'flip') assert(Math.sign(turned) === Math.sign(way), `${m}: the arrow goes the other way`); }
}
console.log(`ok  ${MOVES.length} moves, as in the steps, and each arrow goes the way of its move`);
