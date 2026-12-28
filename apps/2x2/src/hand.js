// The cube entered by hand (#189): which squares a side has when the whole cube is held for it, and whether what is there so far can be a 2x2.
// The first side is F of the cube that comes out; there are no centres, so it may be any side of the real one. The rest of the page is apps/shared/byhand.js.
import { CELLS, Cube, SOLVED } from './cube.js';
import { NAMES, SPOTS, legal, pieceIn } from './legal.js';
/** The turns of the whole cube from one side to the next, and what the reader does. */
export const TURNS = [
  [[], 'Hold your cube any way you like. This is the side in front.'],
  ...Array(3).fill([['y'], 'Turn the whole cube to the left: the side on the right comes to the front.']),
  [["x'"], 'Tilt the whole cube towards you: the top comes to the front.'],
  [["x'", "x'"], 'Tilt it towards you twice more: the back comes to the front.']];
/** All turns of the whole cube from the first side to this one */
export const upTo = n => TURNS.slice(0, n + 1).flatMap(t => t[0]).join(' ');
const names = new Cube(Object.fromEntries(CELLS.map(id => [id, id])));
export const SIDES = TURNS.map(([, how], n) => { const held = names.copy().turn(upTo(n)).colours; return { how, cells: ['11', '12', '21', '22'].map((k, i) => [held['F' + k], i % 2 / 2, (i >> 1) / 2, .5, .5]) }; });

const AWAY = Object.fromEntries(CELLS.map(id => [SOLVED[id], SOLVED[{ F: 'B', B: 'F', U: 'D', D: 'U', L: 'R', R: 'L' }[id[0]] + '11']])), big = t => t[0].toUpperCase() + t.slice(1);
/** {wrong, why}: the squares that can't be so, and the first reason. An empty square is no fault. */
export function possible(colours) {
  const wrong = new Set(), why = [], bad = (ids, text) => { ids.forEach(id => wrong.add(id)); why.push(text); }, at = new Map(); let corners = 0;
  for (const k of Object.keys(NAMES)) { const ids = CELLS.filter(id => colours[id] === k); if (ids.length > 4) bad(ids, `There are ${ids.length} ${NAMES[k]} squares. Each colour is there 4 times.`); }
  for (const spot of SPOTS) {
    const there = spot.filter(id => colours[id]), cols = there.map(id => colours[id]), pair = there.flatMap((a, i) => there.slice(0, i).map(b => [b, a])).find(([a, b]) => colours[a] === colours[b] || AWAY[colours[a]] === colours[b]), say = cols.map(k => NAMES[k]).join('-');
    if (pair) { const [a, b] = pair.map(id => NAMES[colours[id]]); corners++; bad(pair, a === b ? `No corner has ${a} twice.` : `${big(a)} and ${b} are never on the same corner.`); continue; }
    if (there.length < 3) continue;
    const p = pieceIn(cols); if (!p) { corners++; bad(there, `The ${say} corner is the wrong way round: two of its colours have changed places.`); continue; }
    if (at.has(p.home)) { corners++; bad([...at.get(p.home), ...there], `The ${say} corner is there twice.`); } else at.set(p.home, there);
  }
  if (corners > 1) why[0] += ' Was each side held as in the picture?';
  if (!why.length && CELLS.every(id => colours[id])) { const l = legal(colours); if (!l.ok) bad(l.squares, l.why); }
  return { wrong: [...wrong], why: why[0] || '' };
}
