// A link into the app, from the guide or a message (#219):   #ready=d01&step=A&way=advanced   opens the ready cube d01 where special case A begins.
//   ready  the id of a ready cube (cubes.json). An id never changes and is never used again, whatever the cube is called.
//   step   1: centres; 2: edge pairs; 3: where the 3x3 part begins; 3.1 to 3.6: that step of the 3x3; A, B: a special case. 2.3: the third part of edge pairs. Without it: the first page.
//   way    beginner or advanced; without it: beginner.
// Without a page: the tests use it too.
import { STAGES } from './guide.js';
/** '#ready=...' -> {ready, step, way}, or null: it is no such link. */
export function asked(hash) { const q = new URLSearchParams(hash.replace(/^#/, '')); return q.has('ready') ? { ready: q.get('ready'), step: q.get('step') || '', way: q.get('way') === 'advanced' ? 'advanced' : 'beginner' } : null; }
/** The page of this step; -1: this cube has none. */
export function pageOf(steps, step) {
  if (!step) return 0;
  if (/^[AB]$/.test(step)) return steps.findIndex(s => s.special === step);
  const m = /^([123])(?:\.(\d+))?$/.exec(step); if (!m) return -1;
  const its = steps.map((s, i) => ({ s, i })).filter(({ s }) => !s.done && STAGES[s.stage]?.[0] === +m[1]);
  if (!m[2]) return its[0]?.i ?? -1;
  if (m[1] === '3') return its.find(({ s }) => STAGES[s.stage][1] === +m[2])?.i ?? -1;
  return its.filter(({ s }, k) => !s.intro && !s.over && (!k || its[k - 1].s.round !== s.round))[m[2] - 1]?.i ?? -1;
}
