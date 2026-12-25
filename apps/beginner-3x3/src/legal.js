// Can this cube be? Every corner and edge once, and it can be solved. If not: why, in words for the reader, and the squares that it is about.
import { CELLS, PIECES, SOLVED, SPIN } from './cube.js';
export const NAMES = { B: 'blue', R: 'red', G: 'green', O: 'orange', Y: 'yellow', W: 'white' };
const det = (a, b, c) => a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
/** The 20 places, each with its squares always in the same direction round. The first one of a corner is up or down; of an edge up, down, front or back. */
export const SPOTS = PIECES.map(p => {
  const first = p.find(id => 'UD'.includes(id[0])) || p.find(id => 'FB'.includes(id[0])), rest = p.filter(id => id !== first);
  return p.length === 3 && det(...[first, ...rest].map(id => SPIN[id])) < 0 ? [first, rest[1], rest[0]] : [first, ...rest];
});
const HOME = SPOTS.map(p => p.map(id => SOLVED[id]));
export const HOMES = HOME;
/** Which piece this is, and how far it is turned in its place: {home, by}, or null: no such piece. */
export function pieceIn(cols) {
  for (let home = 0; home < HOME.length; home++) if (HOME[home].length === cols.length) for (let by = 0; by < cols.length; by++) if (HOME[home].every((c, i) => cols[(i + by) % cols.length] === c)) return { home, by };
  return null;
}
const odd = to => { const seen = new Set(); let n = 0; for (const a of Object.keys(to)) for (let b = +a, first = true; !seen.has(b); b = to[b]) { seen.add(b); if (!first) n++; first = false; } return n % 2; };

/** {ok} or {ok: false, why, squares}; count: a colour is there too often; unsolvable: all pieces are real ones */
export function legal(colours) {
  const count = {};
  for (const id of CELLS) count[colours[id]] = (count[colours[id]] || 0) + 1;
  const many = Object.keys(NAMES).filter(c => (count[c] || 0) > 9), few = Object.keys(NAMES).filter(c => (count[c] || 0) < 9);
  if (many.length) return { ok: false, count: true, why: `There ${count[many[0]] === 1 ? 'is' : 'are'} ${count[many[0]]} ${NAMES[many[0]]} squares and only ${count[few[0]] || 0} ${NAMES[few[0]]} ones. Each colour must be there 9 times.`, squares: CELLS.filter(id => many.includes(colours[id]) && id[1] + id[2] !== '22') };
  const at = SPOTS.map(p => pieceIn(p.map(id => colours[id]))), say = p => p.map(id => NAMES[colours[id]]).join('-'), kind = p => (p.length === 3 ? 'corner' : 'edge');
  const none = SPOTS.filter((_, i) => !at[i]);
  if (none.length) return { ok: false, why: `No cube has a ${say(none[0])} ${kind(none[0])}.`, squares: none.flat() };
  for (let i = 0; i < SPOTS.length; i++) for (let j = 0; j < i; j++) if (at[i].home === at[j].home) return { ok: false, why: `The ${say(SPOTS[i])} ${kind(SPOTS[i])} is there twice.`, squares: [...SPOTS[i], ...SPOTS[j]] };
  const corners = SPOTS.map((p, i) => i).filter(i => SPOTS[i].length === 3), edges = SPOTS.map((p, i) => i).filter(i => SPOTS[i].length === 2), swaps = l => odd(Object.fromEntries(l.map(i => [i, at[i].home])));
  const twisted = corners.reduce((s, i) => s + at[i].by, 0) % 3, flipped = edges.reduce((s, i) => s + at[i].by, 0) % 2, swapped = swaps(corners) !== swaps(edges);
  if (twisted || flipped || swapped) return { ok: false, unsolvable: true, squares: [], why: `Every piece is there, but this cube can't be solved by turning: ${[twisted && 'one corner is twisted in its place', flipped && 'one edge is flipped', swapped && 'two pieces are swapped'].filter(Boolean).join(', and ')}. If all squares are as on your cube, a piece was once put in wrong: take it out and put it in right.` };
  return { ok: true, squares: [] };
}
