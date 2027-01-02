// A link into the app, from the guide or a message (#219):   #ready=c06&step=2.3   opens the ready cube c06 at Step 2, its third corner.
//   ready  the id of a ready cube (cubes.json). An id never changes and is never used again, whatever the cube is called.
//   step   1 to 6: where this step begins; 4a, 4b: the two parts of Step 4. 2.3: its third part: a piece in steps 1 to 3 and 6, a shape (dot, L, line) in 4a, one time of the sequence in 4b, a case in 5. Without it: the first page.
//   way    beginner or advanced; without it: beginner.
// It counts parts and not pages, because pages come and go. Without a page: the tests use it too (test/link.mjs).
import { STAGES } from './guide.js';
/** '#ready=...' -> {ready, step, way}, or null: it is no such link. */
export function asked(hash) { const q = new URLSearchParams(hash.replace(/^#/, '')); return q.has('ready') ? { ready: q.get('ready'), step: q.get('step') || '', way: q.get('way') === 'advanced' ? 'advanced' : 'beginner' } : null; }
/** The page of this step; -1: this cube has none. */
export function pageOf(steps, step) {
  if (!step) return 0;
  const m = /^(?:([1-6])|4([ab]))(?:\.(\d+))?$/.exec(step); if (!m) return -1;
  const stages = m[2] ? [{ a: 'up', b: 'sides' }[m[2]]] : Object.keys(STAGES).filter(k => STAGES[k][0] === +m[1]).slice(0, m[3] ? 1 : 2), its = steps.map((s, i) => ({ s, i })).filter(({ s }) => stages.includes(s.stage) && !s.done);
  if (!m[3]) return its[0]?.i ?? -1;
  const rounds = its.filter(({ s }, k, l) => !s.intro && !s.over && l.findIndex(o => o.s.round === s.round) === k), turn = r => r.s.stage !== 'twist' || r.s.name === 'Turn the corner', part = rounds.filter(turn)[m[3] - 1]; if (!part) return -1;
  const before = rounds[rounds.indexOf(part) - 1]; return before && !turn(before) ? before.i : part.i;      // Step 6: the turn that brings the next corner belongs to it
}
