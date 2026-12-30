// A link from the guide into the app:   #ready=p01&step=1.3   opens the ready cube p01 at Step 1, its third corner.
//   ready  the id of a ready cube (cubes.json). An id never changes and is never used again, whatever the cube is called.
//   step   1, 2 or 3: where this step begins. 1.3: its third part (a corner; the first star, the opposite star or a part of the last four; a leaf). Or a word: a page before Step 1 (WORDS). Without it: the first page.
//   way    beginner or advanced; without it: beginner.
//   learn=moves&step=Rp   a page of a lesson (lesson.js), without a cube: front, star, corners, clock, letters, R, Rp (R'), L, Lp, B, Bp, l, lp, d, dp, y, y2, read.
// It counts parts and not pages, because pages come and go. Without a page: the tests use it too (test/link.mjs).
import { STAGES } from './script.js';
/** The words of the pages before Step 1. */
export const WORDS = { front: 'Which side is the front?', corners: 'Four corners have a name', moves: 'The names of the moves', letters: 'Capital or small letter' };
/** '#ready=...' -> {ready, step, way}, or null: it is no such link. */
export function asked(hash) { const q = new URLSearchParams(hash.replace(/^#/, '')); globalThis.LAST23 = q.get('last') === '23'; if (q.has('learn')) return { learn: q.get('learn'), step: q.get('step') || '' }; return q.has('ready') ? { ready: q.get('ready'), step: q.get('step') || '', way: q.get('way') === 'advanced' ? 'advanced' : 'beginner' } : null; }
/** The page of this step; -1: there is none. */
export function pageOf(steps, step) {
  if (!step) return 0;
  if (WORDS[step]) return steps.findIndex(s => s.title === WORDS[step]);
  const m = /^([123])(?:\.(\d+))?$/.exec(step); if (!m) return -1;
  const stage = Object.keys(STAGES).find(k => STAGES[k][0] === +m[1]), first = steps.findIndex(s => s.stage === stage); if (!m[2] || first < 0) return first;
  const part = [...new Set(steps.filter(s => s.stage === stage && !s.intro && !s.over).map(s => s.round))][m[2] - 1]; return part === undefined ? -1 : steps.findIndex(s => s.stage === stage && s.round === part);
}
