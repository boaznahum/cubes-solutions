// The ready cubes (cubes.json, made by build/bank.mjs), and what the list says about each. Nothing is stored: it is solved now, by the guide's cases.
import { CELLS, Cube } from './cube.js';
import { STAGES, script } from './guide.js';
const SORTED = [...CELLS].sort();                                  // the order of the colours in the file: B11, B12, ... U22 (32)
export const ready = c => new Cube(Object.fromEntries(SORTED.map((id, i) => [id, c.colours[i]])));
export const packed = cube => SORTED.map(id => cube.colours[id]).join('');
export function about(cube, rules, way) {
  const steps = script(cube, rules, way), first = steps.find(s => s.turn.length && STAGES[s.stage]), n = STAGES[first.stage][0];
  return `${['', 'All three steps', 'Steps 2 and 3', 'Only step 3'][n]} · ${steps.flatMap(s => s.turn).filter(m => !'yz'.includes(m[0])).length} turns`;
}
