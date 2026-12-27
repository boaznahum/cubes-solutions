// The ready cubes (cubes.json, made by build/bank.mjs), and what the list says about each. Nothing is stored but the cube: it is solved now, by the guide's rules.
import { unpacked } from './pack.js';
import { STAGES, script } from './script.js';
export const ready = c => unpacked(c.cube);
export function about(cube) {
  const steps = script(cube, 'advanced').filter(s => STAGES[s.stage]), turns = steps.flatMap(s => s.turn).filter(m => m.kind === 'turn').length, n = STAGES[steps.find(s => s.turn.length).stage][0];
  return `Step ${n} · ${turns} turn${turns === 1 ? '' : 's'}`;
}
