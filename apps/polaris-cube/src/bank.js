// The ready cubes (cubes.json, made by build/bank.mjs), and what the list says about each. Nothing is stored but the cube: it is solved now, by the guide's rules.
import { unpacked } from './pack.js';
import { STAGES, script } from './script.js';
export const ready = c => unpacked(c.cube);
export function about(cube) {
  const steps = script(cube, 'advanced').filter(s => STAGES[s.stage]), turns = steps.flatMap(s => s.turn).filter(m => m.kind === 'turn').length, l = [...new Set(steps.filter(s => s.turn.length).map(s => STAGES[s.stage][0]))];
  return `Step${l.length > 1 ? `s ${l[0]} ${l.length > 2 ? 'to' : 'and'} ${l.at(-1)}` : ` ${l[0]}`}: ${Object.values(STAGES).filter(s => l.includes(s[0])).map(s => s[2]).join(', ')} · ${turns} turn${turns === 1 ? '' : 's'}`;
}
