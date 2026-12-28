// The cube entered by hand (#189): which squares a side has when the whole cube is held for it, and whether what is there so far can be a 2x2.
// Nobody has to hold a side as in the picture: when all squares are there, they go the same way as six photos (assemble.js), in any order and any way round (#203).
// The first side is F of the cube that comes out; there are no centres, so it may be any side of the real one. The rest of the page is apps/shared/byhand.js.
import { CELLS, Cube, SOLVED } from './cube.js';
import { exactly, inFront, oneName } from './assemble.js';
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
/** {wrong, why}: the squares that can't be so when every side was held as in the picture, and the first reason. An empty square is no fault. */
export function possible(colours) {
  const wrong = new Set(), why = [], bad = (ids, text) => { ids.forEach(id => wrong.add(id)); why.push(text); }, at = new Map();
  for (const k of Object.keys(NAMES)) { const ids = CELLS.filter(id => colours[id] === k); if (ids.length > 4) bad(ids, `There are ${ids.length} ${NAMES[k]} squares. Each colour is there 4 times.`); }
  for (const spot of SPOTS) {
    const there = spot.filter(id => colours[id]), cols = there.map(id => colours[id]), pair = there.flatMap((a, i) => there.slice(0, i).map(b => [b, a])).find(([a, b]) => colours[a] === colours[b] || AWAY[colours[a]] === colours[b]), say = cols.map(k => NAMES[k]).join('-');
    if (pair) { const [a, b] = pair.map(id => NAMES[colours[id]]); bad(pair, a === b ? `No corner has ${a} twice.` : `${big(a)} and ${b} are never on the same corner.`); continue; }
    if (there.length < 3) continue;
    const p = pieceIn(cols); if (!p) { bad(there, `The ${say} corner is the wrong way round: two of its colours have changed places.`); continue; }
    if (at.has(p.home)) { bad([...at.get(p.home), ...there], `The ${say} corner is there twice.`); } else at.set(p.home, there);
  }
  if (!why.length && CELLS.every(id => colours[id])) { const l = legal(colours); if (!l.ok) bad(l.squares, l.why); }
  return { wrong: [...wrong], why: why[0] || '' };
}

// ---- all squares are there: the sides may have been held any way round (#203)
const sidesOf = colours => SIDES.map(s => s.cells.map(([id]) => colours[id])), full = colours => CELLS.every(id => colours[id]), TWISTED = (() => { const c = { ...SOLVED }, [a, b, d] = SPOTS[0]; [c[a], c[b], c[d]] = [c[b], c[d], c[a]]; return legal(c).why; })();
let last = {};
/** The cubes that have exactly these six sides, as exactly() gives them: none, one, or several to choose from. */
export function cubes(colours) { const key = CELLS.map(id => colours[id]).join(''); if (last.key !== key) last = { key, ...exactly(sidesOf(colours)) }; return last; }
/** The only cube that fits, held for side n just as that side was entered. */
export function heldNow(colours, n) {
  const { cubes: [c], read } = cubes(colours); return legal(colours).ok && oneName(colours) === oneName(c.colours) ? new Cube(colours).turn(upTo(n)) : inFront(c, read, n);
}
/** No cube has these sides, however they are turned: what is wrong when they are turned so that the fewest squares are. */
function nearest(colours) {
  let best = null; const ids = SIDES.map(s => s.cells.map(([id]) => id)), WAYS = [[0, 1, 2, 3], [2, 0, 3, 1], [3, 2, 1, 0], [1, 3, 0, 2]];
  for (let n = 0; n < 4 ** 6; n++) {
    const from = {}, c = {}; ids.forEach((l, s) => l.forEach((id, i) => { from[id] = l[WAYS[n >> 2 * s & 3][i]]; c[id] = colours[from[id]]; }));
    const r = possible(c); if (!best || r.wrong.length < best.wrong.length) best = { why: r.why, wrong: r.wrong.map(id => from[id]) };
  }
  return best;
}
let told = {};
/** What the page says after each tap. While squares are missing: only whether a colour is there too often. All there: whether a cube has these sides, held any way round. */
export function check(colours) {
  const many = CELLS.filter(id => colours[id] && CELLS.filter(x => colours[x] === colours[id]).length > 4); if (many.length) return { wrong: many, why: possible(colours).why };
  if (!full(colours) || cubes(colours).cubes.length) return { wrong: [], why: '' };
  if (last.twisted) return { wrong: [], why: TWISTED };
  if (told.key !== last.key) told = { key: last.key, ...nearest(colours) }; return { wrong: told.wrong, why: told.why };
}
/** The words of "Which one is your cube?" for a cube that was entered by hand (../../shared/none.js speaks of photos). */
export const WORDS = {
  en: { read: 'All squares are there.', fresh: 'Back to the squares', say: hold => [['Hold it as in the pictures', ` and look once more: ${hold}.`], ['Is a square wrong?', ' Go back and compare all six sides.'], ['Still none?', " Then a sticker or a piece is in a wrong place. The cube can't be solved until that is put right."]] },
  he: { read: 'כל המשבצות מלאות.', fresh: 'חזרה למשבצות', say: hold => [['החזיקו אותה כמו בתמונות שעל המסך', ` והסתכלו שוב: ${hold}.`], ['יש משבצת לא נכונה?', ' חזרו והשוו את כל שש הפאות.'], ['עדיין אף אחת?', ' אז יש מדבקה או חלק במקום לא נכון. אי אפשר לפתור את הקובייה עד שמתקנים את זה.']] },
};
