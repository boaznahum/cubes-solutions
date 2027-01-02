// The small signs on the pieces (#266): a tick: right for this step; a cross: not yet; a lock: finished, or the corner that stays while the others go round. Step 3: on the long tiles; Step 5: on the last layer, as in the 3x3 app; Steps 6a and 6b: on the edge halves. None in the other steps: there the colours say it already, and the signs would cover small squares.
// Each goes with its piece while the cube turns (#276). What it says changes only when all moves of a case are made. The picture of a sign is ../../shared/signs.js. Without a page: the tests use it too.
import { UP, moved, pieceOf, spot } from './cube.js';
const CROSS = ['UB', 'UR', 'UF', 'UL'], CORNERS = ['UBR', 'UFR', 'UFL', 'UBL'], STAYS = spot('UFR', 'U'), SIDE = ['F25', 'R25', 'B25', 'L25'], WHITE = ['U54', 'U52', 'U14', 'U12', 'U41', 'U21', 'U45', 'U25'];
const centre = (c, id) => c.colours[id[0] + '33'], fits = (c, id) => pieceOf(id).every(x => c.colours[x] === centre(c, x)), sorted = l => l.sort().join();
/** What is right in each part of step 5 (the square on top), and the part's own pieces. */
const TOP = { up: [CROSS, (c, id) => c.colours[id] === centre(c, id)], sides: [CROSS, fits], places: [CORNERS, (c, id) => sorted(pieceOf(id).map(x => c.colours[x])) === sorted(pieceOf(id).map(x => centre(c, x)))], twist: [CORNERS, (c, id) => c.colours[id] === centre(c, id)] };
/** [{ids: the squares that it stands on, kind}] for the cube of a page while nothing of its case is turned, or when all of it is. lock: the corner at the front right stays. */
export function signs(s, cube, lock = false) {
  const { part, stage } = s.place || {}, say = (list, right) => list.map(id => ({ ids: id.split(' '), kind: right(id) ? 'yes' : 'no' }));
  if (s.mend || s.end || s.ends || s.lesson) return [];
  if (part === 3) return say(UP, id => cube.colours[id.split(' ')[0]] === centre(cube, id));
  if (part === 6) return stage === 'side' ? say(SIDE, id => fits(cube, id)) : stage === 'white' ? say(WHITE, id => fits(cube, id)) : [];
  if (part !== 5 || !TOP[stage]) return [];
  const on = [...CROSS, ...CORNERS].map(at => spot(at, 'U')), [its, right] = TOP[stage]; if (on.some(id => !pieceOf(id).some(x => cube.colours[x] === centre(cube, id)))) return [];      // in the middle of a row of moves pieces of the lower layers are on top
  return [...(its === CORNERS ? CROSS : []).map(at => ({ ids: [spot(at, 'U')], kind: 'safe' })), ...say(its.map(at => spot(at, 'U')), id => right(cube, id)).map(x => (lock && x.ids[0] === STAYS && x.kind === 'yes' ? { ...x, kind: 'safe' } : x))];
}
/** The signs after a turn: each goes with its squares. */
export const ridden = (l, move) => l.map(s => ({ ...s, ids: s.ids.map(id => moved(id, move)) }));
const locks = s => s?.place?.stage === 'places' && !!s.place.id && s.place.id !== 'places-none';
/** The signs on page i when so many of its turns are made. A case can have more than one page (more: it goes on with the one before). */
export function standing(steps, i, made) {
  const s = steps[i], over = made >= s.turn.length, next = steps[i + 1]; if (over && !next?.more) return signs(s, s.after, locks(next));
  let k = i; while (k > 0 && steps[k].more) k--;
  let l = signs(steps[k], steps[k].cube, locks(steps[k])); for (let n = k; n < i; n++) l = steps[n].turn.reduce(ridden, l); return s.turn.slice(0, made).reduce(ridden, l);
}
