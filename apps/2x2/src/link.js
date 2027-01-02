// A link into the app (../../shared/link.js, #219):   #ready=c08&step=1.3   opens the ready cube c08 at Step 1, its third corner.
//   step   1, 2 or 3: where this step begins. 1.3: its third corner; 2.2: the second time that the sequence is played; 3.2: the second corner to turn.
import { partOf } from '../../shared/link.js';
import { STAGES } from './guide.js';
/** The page of this step; -1: this cube has none. */
export function pageOf(steps, step) {
  if (!step) return 0;
  const m = /^([123])(?:\.(\d+))?$/.exec(step); if (!m) return -1;
  const its = steps.map((s, i) => ({ s, i, round: s.round })).filter(({ s }) => STAGES[s.stage]?.[0] === +m[1] && !s.done); if (!m[2]) return its[0]?.i ?? -1;
  return partOf(its.filter(({ s }) => !s.intro && !s.over), +m[2], r => m[1] === '1' || its.some(({ s }) => s.round === r && (m[1] === '2' ? s.turn.length : s.name === 'Turn the corner')));
}
