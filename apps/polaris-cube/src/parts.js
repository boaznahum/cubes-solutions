// The solve in parts: {cube, way, open, cut}. A new part begins where the reader changed the way; `cut` steps before it stay. Without a page: the tests use it too.
import { solved, step as move } from './cube.js';
import { alike, packed, unpacked } from './pack.js';
import { LESSONS, lesson } from './lesson.js';
import { script } from './script.js';
export const first = (cube, way, cut = 0) => ({ cube: packed(cube), way, open: null, cut });
export const made = (parts, from) => LESSONS[from] ? lesson(from) : parts.reduce((l, p, k) => [...l.slice(0, p.cut), ...script(unpacked(p.cube), p.way, { from, open: p.open, intro: !k })], []);
/** The one part of a lesson (lesson.js): its name stands in the place of where a cube came from. */
export const lessonPart = way => first(solved(), way);
/** The first step of the corner or the case that step `at` belongs to. Rounds are counted in each part. */
const begins = (parts, steps, at) => { const { cut } = parts.filter(p => p.cut <= at).pop(); let i = at; while (i > cut && steps[i - 1].round === steps[at].round) i--; return i; };
/** Does a sub-step begin at step i? One corner, the opening or the ending of a step: its words, its turns of the whole puzzle, its moves and its last words (issue 83). */
export const starts = (parts, steps, i) => begins(parts, steps, i) === i;
/** Is the change still to come, after the corner that the reader is in? Then the new way, else null. */
export function pending(parts, steps, at) { const p = parts.find(p => p.cut > at); return p && begins(parts, steps, p.cut - 1) <= at ? p.way : null; }
/** The cube after `done` movements of a step. */
export const inside = (s, done) => s.turn.slice(0, done).reduce((c, m) => move(c, m).next, s.cube);
/** The reader taps the other way at step `at`; hand: the cube they hold now. The rest is made anew, but never from an older cube (issue 54):
 *  nothing turned yet since the corner began: from its beginning, at once (go = that step). Turned already: this corner is played to its end, and the new way begins after it (go = null). */
export function change(parts, from, at, hand, way) {
  const left = parts.filter((p, k) => !k || p.cut <= at), steps = made(left, from);
  if (left[left.length - 1].way === way) return { parts: left, go: null };                     // back to the way of these moves: as if nothing was tapped
  if (steps[at].stage === 'intro') return { go: 0, parts: [{ ...left[0], way }] };      // Advanced has no introduction: to the first page of the cube
  const i = begins(left, steps, at), next = steps.findIndex((s, k) => k > at && s.round !== steps[at].round), now = steps[at].end || alike(hand, steps[i].cube);
  const cut = steps[at].end ? at : now ? i : next < 0 ? steps.length - 1 : next, s = steps[cut], before = left.filter((p, k) => !k || p.cut < cut);
  const part = s.stage === 'start' ? first(s.cube, way, cut) : { cube: packed(s.cube), way, open: { stage: s.stage, intro: !!s.intro, mine: s.mine || null }, cut };
  if (s.over || s.end) Object.assign(part.open, { mine: { done: 4, turned: false }, end: !!s.end });      // nothing is left to do in this step
  return { go: now ? cut : null, parts: cut === 0 ? [part] : [...before, part] };
}
