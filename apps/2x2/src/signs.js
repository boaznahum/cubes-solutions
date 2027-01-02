// The small signs on the corners of the last layer, Steps 2 and 3 (#266): a tick: in its place (Step 2), yellow on top (Step 3); a cross: not yet; a lock: the corner at the front right that stays in Step 2 (Beginner).
// Each goes with its corner while the cube turns (#276). What it says changes only when all moves of a case are made. The picture of a sign is ../../shared/signs.js. Without a page: the tests use it too.
import { PLACES, SPIN, carry, square, squares } from './cube.js';
const TOP = ['UFL', 'UFR', 'UBR', 'UBL'], PLACE_OF = Object.fromEntries(PLACES.flatMap(p => squares(p).map(id => [id, p])));
/** Is this corner of the top in its place: the same two colours as the corner below it? */
export const home = (c, at) => c.piece(at).replace('Y', '') === c.piece('D' + at.slice(1)).replace('W', '');
export const hidden = id => SPIN[id].some(v => v < 0);
/** [{id: the square it stands on, kind}] for the cube of this page while nothing of its case is turned, or when all of it is. safe: the corner with the lock. */
function signs(s, cube, safe) {
  if (!['places', 'twist'].includes(s.stage) || s.done || s.lesson || TOP.some(at => !cube.piece(at).includes('Y'))) return [];
  return TOP.map(at => ({ id: square(at, 'U'), kind: s.stage === 'twist' ? (cube.see(at, 'U') === 'Y' ? 'yes' : 'no') : !home(cube, at) ? 'no' : cube.piece(at) === safe ? 'safe' : 'yes' }));
}
/** The signs after a turn: each goes with its square; is that one hidden now, it goes over to a side of its corner that is seen. */
export const ridden = (l, move) => l.map(s => { const id = carry(move)[s.id]; return { ...s, id: hidden(id) ? squares(PLACE_OF[id]).find(x => !hidden(x)) || id : id }; });
/** The signs on page i when so many of its turns are made. A case can have more than one page (part: 0, 1 ...; last: its last one). */
export function standing(steps, i, made) {
  const s = steps[i], over = made >= s.turn.length; if (over && s.last !== false && s.turn.length) return signs(s, s.after, s.safeThen);
  let k = i; while (steps[k].part > 0 && k > 0) k--;
  let l = signs(steps[k], steps[k].cube, steps[k].safe); for (let n = k; n < i; n++) l = steps[n].turn.reduce(ridden, l); l = s.turn.slice(0, made).reduce(ridden, l);
  return over && !s.turn.length ? signs(s, s.after, s.safeThen) : l;
}
