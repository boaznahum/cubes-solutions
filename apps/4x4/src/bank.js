// The ready cubes (cubes.json, made by build/bank.mjs). Nothing of the solution is stored: it is solved now, by the guides' cases.
import { CELLS, Cube } from './cube.js';
const SORTED = [...CELLS].sort();                                  // the order of the colours in the file: B11, B12, ... U44
export const ready = c => new Cube(Object.fromEntries(SORTED.map((id, i) => [id, c.colours[i]])));
export const packed = cube => SORTED.map(id => cube.colours[id]).join('');
