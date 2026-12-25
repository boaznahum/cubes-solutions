// The ready cubes (cubes.json, made by build/bank.mjs), and what the list says about each. Nothing is stored: it is solved now, by the guide's cases.
import { CELLS, Cube } from './cube.js';
import { STAGES, script } from './guide.js';
const SORTED = [...CELLS].sort();                                  // the order of the colours in the file: B11, B12, ... U33
export const ready = c => new Cube(Object.fromEntries(SORTED.map((id, i) => [id, c.colours[i]])));
export const packed = cube => SORTED.map(id => cube.colours[id]).join('');
export function about(cube, rules) {
  const steps = script(cube, rules, 'advanced', { base: 'W' }), first = steps.find(s => s.turn.length && STAGES[s.stage]), n = STAGES[first.stage][0];
  return `${n === 1 ? 'All six steps' : n === 6 ? 'Only step 6' : `Steps ${n} to 6`} · ${steps.flatMap(s => s.turn).filter(m => !'xyz'.includes(m[0])).length} turns`;
}
