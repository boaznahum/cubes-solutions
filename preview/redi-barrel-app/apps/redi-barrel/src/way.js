// The solve in parts: {barrel: its key, way, open, cut}. A new part begins where the reader changed the way; `cut` pages before it stay. As in the other apps (apps/2x2x3). Without a page: the tests use it too.
import { Barrel } from './barrel.js';
import { script } from './guide.js';
export const first = (barrel, way, cut = 0) => ({ barrel: barrel.key ?? barrel, way, open: null, cut });
export const made = (parts, recipes, from) => parts.reduce((l, p) => [...l.slice(0, p.cut), ...script(Barrel.from(p.barrel), recipes, p.way, { from, open: p.open })], []);
/** The first page of the piece or the case that page `at` belongs to. Rounds are counted in each part. */
const begins = (parts, steps, at) => { const { cut } = parts.filter(p => p.cut <= at).pop(); let i = at; while (i > cut && steps[i - 1].round === steps[at].round) i--; return i; };
/** Does a sub-step begin at page i? One piece, one case, the opening or the ending of a step (Boaz, issue 83). */
export const starts = (parts, steps, i) => begins(parts, steps, i) === i;
/** Is the change still to come, after the piece that the reader is in? Then the new way, else null. */
export function pending(parts, steps, at) { const p = parts.find(p => p.cut > at); return p && begins(parts, steps, p.cut - 1) <= at ? p.way : null; }
/** The reader taps the other way at page `at`; hand: the barrel they hold now. Nothing turned yet since the piece began: from its beginning, at once (go = that page). Turned already: these turns are played to their end, and the new way begins after them (go = null). */
export function change(parts, recipes, from, at, hand, way) {
  const left = parts.filter((p, k) => !k || p.cut <= at), steps = made(left, recipes, from);
  if (left[left.length - 1].way === way) return { parts: left, go: null };                     // back to the way of these turns: as if nothing was tapped
  const i = begins(left, steps, at), next = steps.findIndex((s, k) => k > at && s.round !== steps[at].round), now = steps[at].end || hand.key === steps[i].cube.key;
  const cut = steps[at].end ? at : now ? i : next < 0 ? steps.length - 1 : next, s = steps[cut], before = left.filter((p, k) => !k || p.cut < cut), start = s.stage === 'start';
  const part = { barrel: s.cube.key, way, open: start ? null : { stage: s.stage, intro: !!s.intro, over: s.stage === '2a' && !(s.over && s.turn.length) }, cut };
  return { go: now && !steps[at].done ? cut : null, parts: [...(start ? left.filter(p => p.cut < cut) : before), part] };
}
