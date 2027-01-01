// A link into the app (../../shared/link.js, #219):   #ready=c05&step=1.3   opens the ready Skewb c05 at Step 1, its third corner.
//   step   1 to 4: where this step begins. 1.3: its third corner; 2.1, 3.1, 4.1: the first case of this step.
import { partOf } from '../../shared/link.js';
import { STAGES } from './guide.js';
/** The page of this step; -1: this Skewb has none. */
export function pageOf(steps, step) {
  if (!step) return 0;
  const m = /^([1-4])(?:\.(\d+))?$/.exec(step); if (!m) return -1;
  const its = steps.map((s, i) => ({ s, i, round: s.round })).filter(({ s }) => STAGES[s.stage]?.[0] === +m[1] && !s.done);
  return m[2] ? partOf(its.filter(({ s }) => !s.intro && !s.over), +m[2]) : its[0]?.i ?? -1;
}
