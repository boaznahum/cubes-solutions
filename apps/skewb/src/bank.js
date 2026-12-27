// The ready Skewbs (cubes.json, made by build/bank.mjs), and what the list says about each. Nothing is stored: it is solved now, by the guide's cases.
import { CELLS, Cube, whole } from './cube.js';
import { STAGES, script } from './guide.js';
export const ready = c => new Cube(Object.fromEntries(CELLS.map((id, i) => [id, c.colours[i]])));      // the order of CELLS must never change: kept Skewbs and addresses are written in it
export const packed = cube => CELLS.map(id => cube.colours[id]).join('');
export function about(cube, rules) {
  const steps = script(cube, rules, 'advanced'), n = STAGES[steps.find(s => s.turn.length && STAGES[s.stage]).stage][0];
  return `${n === 1 ? 'All four steps' : n === 4 ? 'Only step 4' : `Steps ${n} to 4`} · ${steps.flatMap(s => s.turn).filter(m => !whole(m)).length} turns`;
}
