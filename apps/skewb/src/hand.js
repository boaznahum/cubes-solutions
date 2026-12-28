// The Skewb entered by hand (#188): which squares a side has when the whole Skewb is held for it, and whether what is there so far can be a Skewb.
// The first side is F of the Skewb that comes out. The centres move, so it may be any side of the real one. The rest of the page is apps/shared/byhand.js.
import { HOMES, PLACED, SETS, SPOTS, even, odd, together } from './assemble.js';
import { CELLS, Cube, FACES, SOLVED } from './cube.js';
import { NAMES } from './legal.js';
/** The turns of the whole Skewb from one side to the next, and what the reader does. */
export const TURNS = [
  [[], 'Hold your Skewb any way you like. This is the side in front.'],
  ...Array(3).fill([['y'], 'Turn the whole Skewb to the left: the side on the right comes to the front.']),
  [["x'"], 'Tilt the whole Skewb towards you: the top comes to the front.'],
  [["x'", "x'"], 'Tilt it towards you twice more: the back comes to the front.']];
/** All turns of the whole Skewb from the first side to this one */
export const upTo = n => TURNS.slice(0, n + 1).flatMap(t => t[0]).join(' ');
const names = new Cube(Object.fromEntries(CELLS.map(id => [id, id])));
const FRONT = [['FULF', 0, 0, .5, .5, 'polygon(0 0, 100% 0, 0 100%)'], ['FURF', .5, 0, .5, .5, 'polygon(0 0, 100% 0, 100% 100%)'], ['F', 0, 0, 1, 1, 'polygon(50% 0, 100% 50%, 50% 100%, 0 50%)'], ['FDLF', 0, .5, .5, .5, 'polygon(0 0, 100% 100%, 0 100%)'], ['FDRF', .5, .5, .5, .5, 'polygon(100% 0, 100% 100%, 0 100%)']];
/** For byhand.js: four triangles and the centre between them, on each side */
export const SIDES = TURNS.map(([, how], n) => { const held = names.copy().turn(upTo(n)).colours; return { how, cells: FRONT.map(([id, ...where]) => [held[id], ...where]) }; });

const AWAY = Object.fromEntries([...FACES].map(f => [SOLVED[f], SOLVED[{ F: 'B', B: 'F', U: 'D', D: 'U', L: 'R', R: 'L' }[f]]])), big = t => t[0].toUpperCase() + t.slice(1), FULL = ': no turns can solve that. Compare all squares. Or was a piece once put in wrong?';
/** {wrong, why, corners}: the squares that can't be so when each side was held as in the picture, the first reason, and how many corners can't be. An empty square is no fault. */
export function possible(colours) {
  const wrong = new Set(), why = [], bad = (ids, text) => { ids.forEach(id => wrong.add(id)); why.push(text); }, at = [], twist = []; let corners = 0;
  for (const k of Object.keys(NAMES)) { const ids = CELLS.filter(id => colours[id] === k); if (ids.length > 5) bad(ids, `There are ${ids.length} ${NAMES[k]} squares. Each colour is there 5 times.`); }
  for (const k of Object.keys(NAMES)) { const ids = [...FACES].filter(id => colours[id] === k); if (ids.length > 1) bad(ids, `${ids.length} centres are ${NAMES[k]}. Each centre has its own colour.`); }
  for (const [i, spot] of SPOTS.entries()) {
    const there = spot.filter(id => colours[id]), cols = there.map(id => colours[id]), pair = there.flatMap((a, n) => there.slice(0, n).map(b => [b, a])).find(([a, b]) => colours[a] === colours[b] || AWAY[colours[a]] === colours[b]), say = cols.map(k => NAMES[k]).join('-');
    if (pair) { const [a, b] = pair.map(id => NAMES[colours[id]]); corners++; bad(pair, a === b ? `No corner has ${a} twice.` : `${big(a)} and ${b} are never on the same corner.`); continue; }
    if (there.length < 3) continue;
    const home = HOMES.findIndex(h => { twist[i] = h.indexOf(cols[0]); return twist[i] >= 0 && cols.every((x, k) => h[(twist[i] + k) % 3] === x); });      // the colours go round a corner in one direction only
    if (home < 0) { corners++; bad(there, `The ${say} corner is the wrong way round: two of its colours have changed places.`); continue; }
    if (at.includes(home)) { corners++; bad([...SPOTS[at.indexOf(home)], ...there], `The ${say} corner is there twice.`); } else at[i] = home;
  }
  if (!why.length && SPOTS.every((_, i) => at[i] >= 0)) reach(colours, at, twist, bad);
  return { wrong: [...wrong], why: why[0] || '', corners };
}
/** All eight corners are there, each once. Which pieces are where no turn brings them? The corners are two groups of four: they never mix, in each only an even number of swaps can be, and one twist too many shows in the group. The centres follow the corners: even or odd. */
function reach(colours, at, twist, bad) {
  const of = corners => corners.flatMap(i => SPOTS[i]), most = SETS.map(set => { const n = set.filter(i => even(at[i])).length; return n === 2 ? null : n > 2; }), mixed = SETS.flatMap((set, h) => set.filter(i => most[h] === null || even(at[i]) !== most[h]));
  if (mixed.length) return bad(of(mixed), `${mixed.length === 2 ? 'Two corners' : 'Some of these corners'} have changed places${FULL}`);
  const swapped = SETS.filter(set => !PLACED.some(p => set.every(i => p.at[i] === at[i]))); if (swapped.length) return bad(of(swapped[0]), `Two of these corners have changed places${FULL}`);
  const place = PLACED.find(p => p.at.every((x, i) => x === at[i])), turned = SETS.filter((set, h) => set.reduce((s, i) => s + twist[i], 0) % 3 !== place.sums[h]);
  if (turned.length) return bad(of(turned[0]), `One of these corners is twisted in its place${FULL}`);
  if ([...FACES].every(f => colours[f]) && odd([...FACES].map(f => [...FACES].findIndex(g => SOLVED[g] === colours[f]))) !== place.swap) bad([...FACES], `Two centres have changed places${FULL}`);
}

/** All squares are there: they go the same way as six photos (assemble.js), so nobody has to hold a side as in the picture, or to take the sides in this order (#203). The Skewbs that have exactly these six sides: none, one, or several to choose from; the first side is in front, as it was entered. */
const KINDS = Object.keys(NAMES), RING = [0, 1, 4, 3];      // the four triangles of a side clockwise, as together() wants them: top left, top right, bottom right, bottom left
let last = {};
export function skewbs(colours) {
  const key = CELLS.map(id => colours[id] || '-').join(''); if (last.key === key) return last.all;
  const seen = SIDES.map(({ cells }) => [2, ...RING].map(n => colours[cells[n][0]])), r = together(seen.map(s => s.map(is => Object.fromEntries(KINDS.map(k => [k, k === is ? 0 : 100])))), seen.map(s => s[0]), 1);
  last = { key, all: r ? r.cubes : [] }; return last.all;
}
/** What the page says after each tap. While squares are missing: only what is wrong however the sides were held, a colour too often or a centre twice. All there, and no Skewb has these sides: what is wrong with them as they were entered; when several corners can't be, they were held some other way, and no square can be named. */
export function check(colours) {
  const ids = k => CELLS.filter(id => colours[id] === k), any = KINDS.some(k => ids(k).length > 5 || ids(k).filter(id => id.length === 1).length > 1);
  if (!any && (CELLS.some(id => !colours[id]) || skewbs(colours).length)) return { wrong: [], why: '' };
  if (any) { const often = KINDS.filter(k => ids(k).length > 5).flatMap(ids), twice = KINDS.map(k => ids(k).filter(id => id.length === 1)).filter(l => l.length > 1).flat(); return { wrong: [...new Set([...often, ...twice])], why: possible(colours).why }; }
  const r = possible(colours); return r.corners > 2 ? { wrong: [], why: 'No Skewb has these six sides. Compare all squares once more.' } : { wrong: r.wrong, why: r.why };
}
