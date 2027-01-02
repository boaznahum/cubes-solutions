// The small signs (#266): a lock on each corner of the first layer, which is finished, while the last layer is put in order (Step 2); in Step 3, when the corners are right, a tick on a middle piece that fits and a cross on one that doesn't yet.
// Each goes with its piece while the cube turns (#276). What it says changes only when all moves of a case are made. The picture of a sign is ../../shared/signs.js. Without a page: the tests use it too.
import { MIDDLES, PLACES, SPIN, carry, square, squares } from './cube.js';
const PLACE_OF = Object.fromEntries(PLACES.flatMap(p => squares(p).map(id => [id, p]))), RINGS = ['FR', 'BR', 'BL', 'FL'];
/** Is the last layer right above the first one: on each side the same colour on top and at the bottom? */
export const matched = c => RINGS.every(at => [...at].every(f => c.see('U' + at, f) === c.see('D' + at, f)));
/** Does this middle piece fit: both its colours are those of the corners above and below it? (the corners are matched) */
export const fits = (c, at) => [...at].every(f => c.see(at, f) === c.see('D' + at, f));
export const hidden = id => SPIN[id].some(v => v < 0);
/** The square of a piece that its sign stands on: one that is seen, if it has one; else on the left. */
const seat = at => squares(at).find(id => !hidden(id) && id[0] !== 'U') || square(at, 'L');
/** [{id: the square it stands on, kind}] for the cube of this page while nothing of its case is turned, or when all of it is. */
function signs(s, cube) {
  if (s.done || s.lesson || s.already) return [];      // already: a step with nothing to do, whose signs nobody explains
  if (s.stage === 'last') return cube.see('UFR', 'U') === 'Y' ? RINGS.map(at => ({ id: seat('D' + at), kind: 'safe' })) : [];
  return s.stage === 'middle' && matched(cube) ? MIDDLES.map(at => ({ id: seat(at), kind: fits(cube, at) ? 'yes' : 'no' })) : [];
}
/** The signs after a turn: each goes with its square; is that one hidden now, it goes over to a side of its piece that is seen. */
export const ridden = (l, move) => l.map(s => { const id = carry(move)[s.id]; return { ...s, id: hidden(id) ? squares(PLACE_OF[id]).find(x => !hidden(x)) || id : id }; });
/** The signs on page i when so many of its turns are made. */
export function standing(steps, i, made) {
  const s = steps[i]; return made >= s.turn.length ? signs(s, s.after) : s.turn.slice(0, made).reduce(ridden, signs(s, s.cube));
}
