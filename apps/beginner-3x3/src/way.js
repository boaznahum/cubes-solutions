// The solve in parts: {colours, way, base, open, cut}. A new part begins where the reader changed the way; `cut` steps before it stay. base: the start colour (colours.js). Without a page: the tests use it too.
import { Cube } from './cube.js';
import { script } from './guide.js';
import { betterStart, startOf } from './colours.js';
export const first = (colours, way, cut = 0) => ({ colours, way, base: startOf(new Cube(colours), way), open: null, cut });
export const made = (parts, rules, from) => parts.reduce((l, p) => [...l.slice(0, p.cut), ...script(new Cube(p.colours), rules[p.way], p.way, { from, open: p.open, base: p.base || 'W' })], []);
/** Advanced at step i, and more is done of another colour there: the parts with a new start, else null. */
export const anew = (parts, steps, i) => { const s = steps[i]; return !s.end && betterStart(s.cube, s.base, s.stage) ? [...parts.filter(p => p.cut < i), first(s.cube.colours, 'advanced', i)] : null; };
/** The first step of the piece or the case that step `at` belongs to. Rounds are counted in each part. */
const begins = (parts, steps, at) => { const { cut } = parts.filter(p => p.cut <= at).pop(); let i = at; while (i > cut && steps[i - 1].round === steps[at].round) i--; return i; };
/** Does a sub-step begin at step i? One piece, one case, the opening or the ending of a step: its words, its set-up moves, its moves and its last words (Boaz, issue 83). */
export const starts = (parts, steps, i) => begins(parts, steps, i) === i;
/** Is the change still to come, after the piece or the case that the reader is in? Then the new way, else null. */
export function pending(parts, steps, at) {
  const p = parts.find(p => p.cut > at); return p && begins(parts, steps, p.cut - 1) <= at ? p.way : null;
}
/** The reader taps the other way at step `at`; hand: the cube they hold now. The two ways have different moves, so the rest is made anew, but never from an older cube (Boaz, issue 54):
 *  nothing turned yet since the piece or the case began: from its beginning, at once (go = that step). Turned already: these moves are played to their end, and the new way begins after them (go = null). */
export function change(parts, rules, from, at, hand, way) {
  const left = parts.filter((p, k) => !k || p.cut <= at), steps = made(left, rules, from), same = c => Object.keys(hand.colours).every(id => c.colours[id] === hand.colours[id]);
  if (left[left.length - 1].way === way) return { parts: left, go: null };                     // back to the way of these moves: as if nothing was tapped
  const i = begins(left, steps, at), next = steps.findIndex((s, k) => k > at && s.round !== steps[at].round), now = steps[at].end || same(steps[i].cube);
  const cut = steps[at].end ? at : now ? i : next < 0 ? steps.length - 1 : next, s = steps[cut], before = left.filter((p, k) => !k || p.cut < cut);
  return { go: now && !steps[at].done ? cut : null, parts: way === 'advanced' && anew(left, steps, cut) || (s.stage === 'start' ? [...left.filter(p => p.cut < cut), first(s.cube.colours, way, cut)] : [...before, { colours: s.cube.colours, way, open: { stage: s.stage, intro: !!s.intro }, base: s.base, cut }]) };
}
