// The cube entered by hand (#190): which squares a side has when the whole cube is held for it, and whether what is there so far can be a 3x3.
// The first side is held as the guiding begins: white on top, blue in front. The six middle squares are there from the start, and each turn says which one comes to the front. The rest of the page is apps/shared/byhand.js.
import { CELLS, Cube, FACES, SOLVED } from './cube.js';
import { assemble } from './assemble.js';
import { NAMES, SPOTS, legal, pieceIn } from './legal.js';
/** The middle squares: they name the faces, nobody has to enter them. */
export const CENTRES = Object.fromEntries([...FACES].map(f => [f + '22', SOLVED[f + '22']]));
const MOVES = [['z2'], ['y'], ['y'], ['y'], ["x'"], ["x'", "x'"]], names = new Cube(Object.fromEntries(CELLS.map(id => [id, id])));
/** All turns of the whole cube from the squares as they are named (yellow on top, blue in front) to this side */
export const upTo = n => MOVES.slice(0, n + 1).flat().join(' ');
const SAYS = [() => 'Hold your cube with the white middle square on top and the blue one in front.', ...Array(3).fill(c => `Turn the whole cube to the left: the ${c} middle square comes to the front.`), c => `Tilt the whole cube towards you: the ${c} middle square comes to the front.`, c => `Tilt it towards you twice more: the ${c} middle square comes to the front.`];
export const SIDES = SAYS.map((says, n) => {
  const held = names.copy().turn(upTo(n)).colours;
  return { how: says(NAMES[SOLVED[held.F22]]), cells: [0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => [held[`F${Math.floor(i / 3) + 1}${i % 3 + 1}`], i % 3 / 3, Math.floor(i / 3) / 3, 1 / 3, 1 / 3]) };
});
/** The turns of the whole cube from one side to the next, and what the reader does. */
export const TURNS = MOVES.map((m, n) => [m, SIDES[n].how]);
/** A cube held any way, as the squares are named: yellow on top, blue in front */
export const asNamed = cube => { for (const up of ['', 'x', 'x2', "x'", 'z', "z'"]) for (const round of ['', 'y', 'y2', "y'"]) { const c = cube.copy().turn(`${up} ${round}`); if (c.colours.U22 === SOLVED.U22 && c.colours.F22 === SOLVED.F22) return c; } return cube.copy(); };

const AWAY = Object.fromEntries([...FACES].map(f => [SOLVED[f + '22'], SOLVED[{ F: 'B', B: 'F', U: 'D', D: 'U', L: 'R', R: 'L' }[f] + '22']])), big = t => t[0].toUpperCase() + t.slice(1);
/** {wrong, why}: the squares that can't be so, and the first reason. An empty square is no fault. */
export function possible(colours) {
  const wrong = new Set(), why = [], bad = (ids, text) => { ids.forEach(id => CENTRES[id] || wrong.add(id)); why.push(text); }, at = new Map(); let pieces = 0;
  for (const k of Object.keys(NAMES)) { const ids = CELLS.filter(id => colours[id] === k); if (ids.length > 9) bad(ids, `There are ${ids.length} ${NAMES[k]} squares. Each colour is there 9 times.`); }
  for (const spot of SPOTS) {
    const kind = spot.length === 3 ? 'corner' : 'edge', there = spot.filter(id => colours[id]), cols = there.map(id => colours[id]), say = cols.map(k => NAMES[k]).join('-');
    const pair = there.flatMap((a, i) => there.slice(0, i).map(b => [b, a])).find(([a, b]) => colours[a] === colours[b] || AWAY[colours[a]] === colours[b]);
    if (pair) { const [a, b] = pair.map(id => NAMES[colours[id]]); pieces++; bad(pair, a === b ? `No ${kind} has ${a} twice.` : `${big(a)} and ${b} are never on the same ${kind}.`); continue; }
    if (there.length < spot.length) continue;
    const p = pieceIn(cols); if (!p) { pieces++; bad(there, `The ${say} corner is the wrong way round: two of its colours have changed places.`); continue; }
    if (at.has(p.home)) { pieces++; bad([...at.get(p.home), ...there], `The ${say} ${kind} is there twice.`); } else at.set(p.home, there);
  }
  if (pieces > 1) why[0] += ' Was each side held as in the picture?';
  if (!why.length && CELLS.every(id => colours[id])) { const l = legal(colours), what = /by turning: (.*?)\. If all/.exec(l.why); if (!l.ok) bad(l.squares, what ? `${big(what[1])}: no turns can solve that. Compare all squares. Or was a piece once put in wrong?` : l.why); }
  return { wrong: [...wrong], why: why[0] || '' };
}

/** All squares are there: they go the same way as six photos (assemble.js), so nobody has to hold a side as in the picture (#203). The cubes that have exactly these squares: none, one, or several to choose from. */
const PURE = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 90, 200], G: [55, 165, 80], R: [190, 40, 55], O: [242, 125, 40] };
let last = {};
export function cubes(colours) {
  const key = CELLS.map(id => colours[id] || '-').join(''); if (last.key === key) return last.all;
  const r = assemble(SIDES.map(s => ({ squares: s.cells.map(([id]) => PURE[colours[id]]) })));
  last = { key, all: r.error || r.moved || !r.solvable || r.unsure.length ? [] : r.cubes }; return last.all;
}
/** What the page says after each tap: while squares are missing only whether a colour is there too often. When all are there and no cube has them: what is wrong with them as they were entered. */
export function check(colours) {
  const many = Object.keys(NAMES).some(k => CELLS.filter(id => colours[id] === k).length > 9);
  if (!many && (CELLS.some(id => !colours[id]) || cubes(colours).length)) return { wrong: [], why: '' };
  const r = possible(colours); r.why = r.why.replace(/ Was each side.*/, ''); if (!many) return r;      // how a side was held doesn't matter
  const ids = CELLS.filter(id => !CENTRES[id] && CELLS.filter(x => colours[x] === colours[id]).length > 9); return { wrong: ids, why: r.why };
}
