// The small signs (#266): a tick on each edge that is right, a cross on one that isn't yet (Step 3 alone), and in Step 2 a lock on the first end, which is finished.
// Each goes with its piece while the barrel turns (#276). What it says changes only when all turns of a page are made. The picture of a sign: ../../shared/signs.js. Without a page: the tests use it too.
import { PLACES, moved } from './barrel.js';
/** The corner before an end edge, clockwise, as you look at the upper end: it shows the colour that belongs there. A long edge has its corner above it. */
export const BEFORE = { UL: 'UFL', UB: 'UBL', UR: 'UBR', UF: 'UFR', FL: 'UFL', FR: 'UFR', BL: 'UBL', BR: 'UBR' };
const TOP = ['UL', 'UB', 'UR', 'UF'], LONG = ['FL', 'FR', 'BL', 'BR'];
export const right = (b, at) => b.colour(at) === b.colour(BEFORE[at]) && (TOP.includes(at) ? b.shape(at) === 'end edge' && b.flat(at) === 'up' : b.shape(at) === 'long edge');
/** How many of the four pieces of a part are right: for the line at the top. */
export const count = (stage, b) => ({ '1a': ['UFR', 'UFL', 'UBR', 'UBL'], '2a': ['UFR', 'UFL', 'UBR', 'UBL'] }[stage]?.filter(p => b.flat(p) === 'up').length ?? ({ '1b': TOP, '2b': LONG }[stage]?.filter(p => right(b, p)).length ?? null));
/** [{at, kind}] for the barrel of this page while nothing of it is turned, or when all of it is. */
function signs(s, b) {
  if (s.done || s.lesson || s.intro && !s.signs) return [];
  const yes = l => l.filter(p => right(b, p)).map(at => ({ at, kind: 'yes' })), safe = PLACES.filter(p => p[0] === 'D').map(at => ({ at, kind: 'safe' }));
  return { '1b': () => yes(TOP), '2a': () => (s.over ? [] : safe), '2b': () => [...safe, ...yes(LONG)], 3: () => TOP.map(at => ({ at, kind: right(b, at) ? 'yes' : 'no' })) }[s.stage]?.() || [];
}
/** The signs after a turn: each goes with its piece. */
export const ridden = (l, move) => l.map(s => ({ ...s, at: moved(s.at, move) }));
/** The signs on page i when so many of its turns are made. */
export function standing(steps, i, made) { const s = steps[i]; return made >= s.turn.length ? signs(s, s.after) : s.turn.slice(0, made).reduce(ridden, signs(s, s.cube)); }
