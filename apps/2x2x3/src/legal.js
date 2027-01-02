// Can this cube be? White and yellow only on the two small faces, every piece once, and no middle piece turned round alone. If not: why, in words for the reader, and the squares that it is about.
// A corner can't be twisted here: its white or yellow always looks up or down. Any order of the corners is good. So are middle pieces that look flipped, if the turns can do it (the guide, "Why a middle piece can look flipped").
import { CELLS, CORNERS, SOLVED, SPIN, square } from './cube.js';
export const NAMES = { B: 'blue', R: 'red', G: 'green', O: 'orange', Y: 'yellow', W: 'white' };
/** How many squares of each colour: white and yellow 4, the colours of the sides 6. */
export const MANY = Object.fromEntries(Object.keys(NAMES).map(c => [c, CELLS.filter(id => SOLVED[id] === c).length]));
const det = (a, b, c) => a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
/** The 8 corners, each with its squares always in the same direction round; the first one is up or down. */
export const SPOTS = CORNERS.map(at => { const [first, ...rest] = [...at].map(f => square(at, f)); return det(...[first, ...rest].map(id => SPIN[id])) < 0 ? [first, rest[1], rest[0]] : [first, ...rest]; });
/** The 4 middle places, one after the other round the cube, each with its two squares in that direction too. */
export const RING = [['FR', 'F', 'R'], ['BR', 'R', 'B'], ['BL', 'B', 'L'], ['FL', 'L', 'F']].map(([at, a, b]) => [square(at, a), square(at, b)]);
export const HOMES = SPOTS.map(p => p.map(id => SOLVED[id])), PAIRS = RING.map(p => p.map(id => SOLVED[id]));
/** Which corner this is, -1: none (or it is the wrong way round, as in a mirror). */
export const cornerIn = cols => HOMES.findIndex(h => h.every((c, i) => cols[i] === c));
/** Which middle piece this is at place number k, {home, way}, or null. All four pieces of a cube that turns can solve have the same way: with the layer alone a piece goes one place further and stays as it is,
 *  with a side it goes one place further and looks the other way. */
export function pairIn(cols, k) {
  for (let home = 0; home < 4; home++) for (const back of [0, 1]) if (PAIRS[home].every((c, i) => cols[back ? 1 - i : i] === c)) return { home, way: (home + k + back) % 2 };
  return null;
}
const SMALL = id => 'UD'.includes(id[0]);
/** {ok} or {ok: false, why, squares}; count: a colour is there too often; unsolvable: all pieces are real ones */
export function legal(colours) {
  const count = c => CELLS.filter(id => colours[id] === c).length, all = Object.keys(NAMES), many = all.filter(c => count(c) > MANY[c]), few = all.filter(c => count(c) < MANY[c]);
  if (many.length) return { ok: false, count: true, why: `There are ${count(many[0])} ${NAMES[many[0]]} squares and only ${count(few[0])} ${NAMES[few[0]]} ones. White and yellow must be there 4 times, each other colour 6 times.`, squares: CELLS.filter(id => many.includes(colours[id])) };
  const strange = CELLS.filter(id => SMALL(id) !== 'WY'.includes(colours[id])); if (strange.length) return { ok: false, why: 'White and yellow are only on the two small faces, never on a side.', squares: strange };
  const say = p => p.map(id => NAMES[colours[id]]).join('-'), at = SPOTS.map(p => cornerIn(p.map(id => colours[id]))), mid = RING.map((p, k) => pairIn(p.map(id => colours[id]), k));
  const none = SPOTS.filter((_, i) => at[i] < 0); if (none.length) return { ok: false, why: `No cube has a ${say(none[0])} corner.`, squares: none.flat() };
  for (let i = 0; i < 8; i++) for (let j = 0; j < i; j++) if (at[i] === at[j]) return { ok: false, why: `The ${say(SPOTS[i])} corner is there twice.`, squares: [...SPOTS[i], ...SPOTS[j]] };
  const no = RING.filter((_, i) => !mid[i]); if (no.length) return { ok: false, why: `No cube has a ${say(no[0])} middle piece.`, squares: no.flat() };
  for (let i = 0; i < 4; i++) for (let j = 0; j < i; j++) if (mid[i].home === mid[j].home) return { ok: false, why: `The ${say(RING[i])} middle piece is there twice.`, squares: [...RING[i], ...RING[j]] };
  const odd = [0, 1].map(w => RING.filter((_, i) => mid[i].way === w)).sort((a, b) => a.length - b.length)[0];
  if (odd.length) return { ok: false, unsolvable: true, squares: odd.flat(), why: odd.length === 1 ? 'Every piece is there, but this cube can\'t be solved by turning: one middle piece is the wrong way round. If all squares are as on your cube, it was once put in wrong: take it out and put it back the other way round.'
    : 'Every piece is there, but this cube can\'t be solved by turning: two middle pieces are the wrong way round. If all squares are as on your cube, they were once put in wrong: take them out and put them back the other way round.' };
  return { ok: true, squares: [] };
}
