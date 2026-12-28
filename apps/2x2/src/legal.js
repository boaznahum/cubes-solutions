// Can this cube be? Every corner once, and no corner twisted in its place. If not: why, in words for the reader, and the squares that it is about.
// Two corners that are swapped are no fault: on a 2x2 the turns can do that.
import { CELLS, PIECES, SOLVED, SPIN } from './cube.js';
export const NAMES = { B: 'blue', R: 'red', G: 'green', O: 'orange', Y: 'yellow', W: 'white' };
const det = (a, b, c) => a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
/** The 8 places, each with its squares always in the same direction round. The first one is up or down. */
export const SPOTS = PIECES.map(p => { const first = p.find(id => 'UD'.includes(id[0])), rest = p.filter(id => id !== first); return det(...[first, ...rest].map(id => SPIN[id])) < 0 ? [first, rest[1], rest[0]] : [first, ...rest]; });
export const HOMES = SPOTS.map(p => p.map(id => SOLVED[id]));
/** Which piece this is, and how far it is turned in its place: {home, by}, or null: no such piece. */
export function pieceIn(cols) {
  for (let home = 0; home < HOMES.length; home++) for (let by = 0; by < 3; by++) if (HOMES[home].every((c, i) => cols[(i + by) % 3] === c)) return { home, by };
  return null;
}
/** {ok} or {ok: false, why, squares}; count: a colour is there too often; unsolvable: all pieces are real ones */
export function legal(colours) {
  const count = {};
  for (const id of CELLS) count[colours[id]] = (count[colours[id]] || 0) + 1;
  const many = Object.keys(NAMES).filter(c => (count[c] || 0) > 4), few = Object.keys(NAMES).filter(c => (count[c] || 0) < 4);
  if (many.length) return { ok: false, count: true, why: `There are ${count[many[0]]} ${NAMES[many[0]]} squares and only ${count[few[0]] || 0} ${NAMES[few[0]]} ones. Each colour must be there 4 times.`, squares: CELLS.filter(id => many.includes(colours[id])) };
  const at = SPOTS.map(p => pieceIn(p.map(id => colours[id]))), say = p => p.map(id => NAMES[colours[id]]).join('-');
  const none = SPOTS.filter((_, i) => !at[i]);
  if (none.length) return { ok: false, why: `No cube has a ${say(none[0])} corner.`, squares: none.flat() };
  for (let i = 0; i < SPOTS.length; i++) for (let j = 0; j < i; j++) if (at[i].home === at[j].home) return { ok: false, why: `The ${say(SPOTS[i])} corner is there twice.`, squares: [...SPOTS[i], ...SPOTS[j]] };
  if (at.reduce((s, a) => s + a.by, 0) % 3) return { ok: false, unsolvable: true, squares: [], why: 'Every piece is there, but this cube can\'t be solved by turning: one corner is twisted in its place. If all squares are as on your cube, a corner was once turned by force or put in wrong: turn it back in its place.' };
  return { ok: true, squares: [] };
}
