// The cube entered by hand (#189): which squares a side has when the whole cube is held for it, and whether what is there so far can be a 2x2x3.
// The four sides first, two by three, the cube turned to the left between them; then the small face on top, as you look down on it; then the cube is turned over, and the other small face is on top.
// Nobody has to hold it as in the picture: when all squares are there, they go the same way as six photos (assemble.js), in any order and any way round (#203).
// The first side is F of the cube that comes out; there are no centres, so it may be any side of the real one. The rest of the page is apps/shared/byhand.js.
import { CELLS, Cube, SOLVED } from './cube.js';
import { exactly, inFront, oneName } from './assemble.js';
import { MANY, NAMES, RING, SPOTS, cornerIn, legal, pairIn } from './legal.js';
/** The turns of the whole cube from one side to the next, and what the reader does. */
export const TURNS = [
  [[], 'Hold your cube upright, any way you like. This is the side in front.'],
  ...Array(3).fill([['y'], 'Turn the whole cube to the left: the side on the right comes to the front.']),
  [['y'], 'Turn it to the left once more. Now look down on it: this is the small face on top.'],
  [['z2'], 'Turn the whole cube over, sideways: the bottom comes to the top. Look down on it again.']];
/** All turns of the whole cube from the first side to this one */
export const upTo = n => TURNS.slice(0, n + 1).flatMap(t => t[0]).join(' ');
const names = new Cube(Object.fromEntries(CELLS.map(id => [id, id])));

export const SIDES = TURNS.map(([, how], n) => {
  const at = names.copy().turn(upTo(n)).colours, small = n > 3, w = small ? .5 : 1 / 3;
  return { how, small, cells: (small ? ['11', '12', '21', '22'] : ['11', '12', '21', '22', '31', '32']).map((k, i) => [at[(small ? 'U' : 'F') + k], (small ? 0 : 1 / 6) + i % 2 * w, (i >> 1) * w, w, w]) };
});

const AWAY = Object.fromEntries(CELLS.map(id => [SOLVED[id], SOLVED[{ F: 'B', B: 'F', U: 'D', D: 'U', L: 'R', R: 'L' }[id[0]] + '11']])), big = t => t[0].toUpperCase() + t.slice(1), small = id => 'UD'.includes(id[0]), full = colours => CELLS.every(id => colours[id]);
/** {wrong, why}: the squares that can't be so, and the first reason. An empty square is no fault. early: only what is sure also when a side was held another way round: a colour that is there too often, white or yellow on a side. */
export function possible(colours, early = false) {
  const wrong = new Set(), why = [], bad = (ids, text) => { ids.forEach(id => wrong.add(id)); why.push(text); }, at = new Map(), say = l => l.map(id => NAMES[colours[id]]).join('-');
  for (const k of Object.keys(NAMES)) { const ids = CELLS.filter(id => colours[id] === k); if (ids.length > MANY[k]) bad(ids, `There are ${ids.length} ${NAMES[k]} squares. This colour is there ${MANY[k]} times.`); }
  const strange = CELLS.filter(id => colours[id] && small(id) !== 'WY'.includes(colours[id])); if (strange.length) bad(strange, 'White and yellow are only on the two small faces, never on a side.');
  if (early || strange.length) return { wrong: [...wrong], why: why[0] || '' };
  for (const [k, spot] of [...SPOTS.map(s => [-1, s]), ...RING.map((s, k) => [k, s])]) {
    const there = spot.filter(id => colours[id]), sides = there.filter(id => !small(id)), what = k < 0 ? 'corner' : 'middle piece'; if (sides.length < 2) continue;
    const [a, b] = sides.map(id => colours[id]); if (a === b || AWAY[a] === b) { bad(sides, a === b ? `No ${what} has ${NAMES[a]} twice.` : `${big(NAMES[a])} and ${NAMES[b]} are never on the same ${what}.`); continue; }
    if (k < 0 && there.length < 3) continue; const p = k < 0 ? cornerIn(there.map(id => colours[id])) : 8 + pairIn(there.map(id => colours[id]), k).home;
    if (p < 0) { bad(there, `The ${say(there)} corner is the wrong way round: two of its colours have changed places.`); continue; }
    if (at.has(p)) bad([...at.get(p), ...there], `The ${say(there)} ${what} is there twice.`); else at.set(p, there);
  }
  if (!why.length && full(colours)) { const l = legal(colours); if (!l.ok) bad(l.squares, l.why); }
  return { wrong: [...wrong], why: why[0] || '' };
}

// ---- all squares are there: the sides may have been held any way round (#203)
const sidesOf = colours => SIDES.map(s => s.cells.map(([id]) => colours[id])), ODD = (() => { const c = { ...SOLVED }, [a, b] = RING[0]; [c[a], c[b]] = [c[b], c[a]]; return legal(c).why; })();
let last = {};
/** The cubes that have exactly these six sides, as exactly() gives them: none, one, or several to choose from. */
export function cubes(colours) { const key = CELLS.map(id => colours[id]).join(''); if (last.key !== key) last = { key, ...exactly(sidesOf(colours)) }; return last; }
/** The only cube that fits, held for side n just as that side was entered. */
export function heldNow(colours, n) {
  const { cubes: [c], read, small } = cubes(colours); return legal(colours).ok && oneName(colours) === oneName(c.colours) ? new Cube(colours).turn(upTo(n)) : inFront(c, read, small, n);
}
/** No cube has these sides, however they are turned: what is wrong when they are turned so that the fewest squares are. */
function nearest(colours) {
  let best = null; const ids = SIDES.map(s => s.cells.map(([id]) => id)), FOUR = [[0, 1, 2, 3], [2, 0, 3, 1], [3, 2, 1, 0], [1, 3, 0, 2]], TWO = [[0, 1, 2, 3, 4, 5], [5, 4, 3, 2, 1, 0]];
  for (let n = 0; n < 256; n++) {
    const from = {}, c = {}; ids.forEach((l, s) => l.forEach((id, i) => { from[id] = l[s < 4 ? TWO[n >> s & 1][i] : FOUR[n >> 4 + 2 * (s - 4) & 3][i]]; c[id] = colours[from[id]]; }));
    const r = possible(c); if (!best || r.wrong.length < best.wrong.length) best = { why: r.why, wrong: r.wrong.map(id => from[id]) };
  }
  return best;
}
let told = {};
/** What the page says after each tap. While squares are missing: only what is sure. All there: whether a cube has these sides, held any way round. */
export function check(colours) {
  const sure = possible(colours, true); if (sure.wrong.length) return sure;
  if (!full(colours) || cubes(colours).cubes.length) return { wrong: [], why: '' };
  if (last.odd) return { wrong: [], why: ODD };
  if (told.key !== last.key) told = { key: last.key, ...nearest(colours) }; return { wrong: told.wrong, why: told.why };
}
/** The words of "Which one is your cube?" for a cube that was entered by hand (../../shared/none.js speaks of photos). */
export const WORDS = {
  en: { read: 'All squares are there.', fresh: 'Back to the squares', say: hold => [['Hold it as in the pictures', ` and look once more: ${hold}.`], ['Is a square wrong?', ' Go back and compare all six sides.'], ['Still none?', " Then a sticker or a piece is in a wrong place. The cube can't be solved until that is put right."]] },
  he: { read: 'כל המשבצות מלאות.', fresh: 'חזרה למשבצות', say: hold => [['החזיקו אותה כמו בתמונות שעל המסך', ` והסתכלו שוב: ${hold}.`], ['יש משבצת לא נכונה?', ' חזרו והשוו את כל שש הפאות.'], ['עדיין אף אחת?', ' אז יש מדבקה או חלק במקום לא נכון. אי אפשר לפתור את הקובייה עד שמתקנים את זה.']] },
};
