// A link into the app (../../shared/link.js, #219):   #ready=c23&step=4.2   opens the ready cube c23 at Step 4, its second case.
//   step   1 to 6: where this step begins; 6a, 6b, 6c: the parts of Step 6; 1.cross, 1.corners, 5.middle, 5.cross, 5.sides, 5.places, 5.twist: the parts of these steps, named as in the 3x3.
//          4.2: its second case (a tile, a piece, a half). It goes with a part too: 6c.3, 5.middle.2.
import { partOf } from '../../shared/link.js';
const NAMED = { 1: { cross: 'cross1', corners: 'corners1' }, 5: { middle: 'middle', cross: 'up', sides: 'sides', places: 'places', twist: 'twist' }, 6: { a: 'side', b: 'white', c: 'centres' } };
/** The page of this step; -1: this cube has none. */
export function pageOf(steps, step) {
  if (!step) return 0;
  const m = /^([1-6])(?:(?<=6)([abc])|\.([a-z]+))?(?:\.(\d+))?$/.exec(step), n = m && +m[1], name = m && (m[2] || m[3]), stage = name && NAMED[n]?.[name]; if (!m || name && !stage || n === 6 && m[3]) return -1;
  const opens = steps.findIndex(s => s.opens === n), from = opens < 0 && n === 2 && steps[0].opens && !steps[0].first && steps.some(s => s.place?.colour) ? 0 : opens; if (from < 0) return -1;      // (a cube that begins with step 2 has no page of its own that opens it)
  if (!name && !m[4]) return from;
  // from the opening of the step to the opening of the next one
  const next = steps.findIndex((s, i) => i > from && s.opens && s.opens !== n), its = steps.map((s, i) => ({ s, i, round: s.round })).slice(from, next < 0 ? undefined : next).filter(({ s }) => !s.opens && !s.ends && (!stage || s.place?.stage === stage));
  if (!m[4]) return its[0]?.i ?? -1;
  const real = r => its.some(({ s }) => s.round === r && s.place && (s.place.number || s.place.id && s.place.id !== 'set')), moves = r => its.some(({ s }) => s.round === r && s.turn.length);
  return partOf(its.filter(({ round }) => real(round) || moves(round)), +m[4], real);      // (the opening of a part, without a turn, isn't there: a part never begins with it)
}
