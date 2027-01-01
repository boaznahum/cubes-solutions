// The small signs on the pieces of the last layer, steps 4 to 6 (#266; Boaz, 2027-01-01: smaller, and only there): a tick: right for this step, a cross: not yet, a lock: finished.
// The picture of a sign is ../../shared/signs.js. Without a page: the tests use it too.
import { SPIN, square, squares } from './cube.js';
const EDGES = ['UB', 'UR', 'UF', 'UL'], CORNERS = ['UBR', 'UFR', 'UFL', 'UBL'], ALL = [...EDGES, ...CORNERS];
const up = (c, p) => c.see(p, 'U') === c.colours.U22, fits = (c, p) => [...p].every(f => c.see(p, f) === c.colours[f + '22']);
const between = (c, p) => { const sorted = l => l.sort().join(); return sorted(squares(p).map(id => c.colours[id])) === sorted([...p].map(f => c.colours[f + '22'])); };
/** What is right in each step; the step's own pieces. The others of the top are finished, or grey and without a sign. */
const RIGHT = { up: [EDGES, up], sides: [EDGES, fits], places: [CORNERS, between], twist: [CORNERS, up] };
/** [{id: the square, kind}] for the cube of this step. Nothing in the first two layers, and nothing in the middle of a row of moves, while pieces of the lower layers are on top. */
export function signs(stage, cube) {
  if (!RIGHT[stage] || ALL.some(p => !squares(p).some(id => cube.colours[id] === cube.colours.U22))) return [];
  const [its, right] = RIGHT[stage], done = its === CORNERS ? EDGES : [];
  return [...done.map(p => [p, 'safe']), ...its.map(p => [p, right(cube, p) ? 'yes' : 'no'])].map(([p, kind]) => ({ id: square(p, 'U'), kind }));
}
/** The middle of a square's outer side, in space: there the sign stands. */
export const face = (place, id) => place.map((v, i) => (SPIN[id][i] ? SPIN[id][i] * 1.5 : v));
