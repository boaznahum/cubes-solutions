// The cube entered by hand (#188): which squares a side has when the whole cube is held for it, and whether what is there so far can be this cube. The page itself: ../../shared/byhand.js.
// Nobody is asked where the long tiles lie: the colours alone fit only one cube (test/all_cubes.mjs). And nobody has to hold a side as in the picture (#203): the search tries every way round.
import { NAMES } from './assemble.js';
import { CELLS, Cube, FACES } from './cube.js';
import { WAY, cell } from './real.js';

const MOVES = ["x'", 'x', 'y', 'y', 'y', 'x'], names = new Cube(Object.fromEntries(CELLS.map(id => [id, id])), []), big = t => t[0].toUpperCase() + t.slice(1);
/** All turns of the whole cube from white on top and blue in front to this side; and the turn from the side before */
export const upTo = n => MOVES.slice(0, n + 1).join(' '), turnTo = n => MOVES[n];
/** solved: the guide's solved cube; reader: of assemble.js. {CENTRES, SIDES, check, cubeOf, seenAs} */
export function byColours(solved, { cubes }) {
  const colourOf = f => solved.colours[f + '22'], CENTRES = Object.fromEntries([...FACES].map(f => [f + '22', colourOf(f)])), full = c => CELLS.every(id => c[id]);
  const SIDES = MOVES.map((m, n) => {
    const at = names.copy().turn(upTo(n)).colours, front = NAMES[colourOf(at.F22[0])], up = NAMES[colourOf(at.U22[0])];
    return { how: n ? `${m === 'y' ? 'Turn the whole cube to the left' : 'Tilt the whole cube away from you'}: ${front} middle square in front.` : `${big(front)} middle square in front, ${up} on top. A long tile is two squares.`, cells: [1, 2, 3].flatMap(r => [1, 2, 3].map(k => [at[`F${r}${k}`], (k - 1) / 3, (r - 1) / 3, 1 / 3, 1 / 3])) };
  });
  /** For the search: what stands on each face, as if it were a photo */
  const seenAs = c => Object.fromEntries([...FACES].map(f => [f, { far: WAY[0].map(k => Object.fromEntries(Object.keys(NAMES).map(x => [x, c[cell(f, k)] === x ? 0 : 45]))), long: null }]));
  let last = {};
  const near = c => { const key = CELLS.map(id => c[id]).join(''); if (last.key !== key) last = { key, best: cubes.search(seenAs(c), 0, { limit: 45 * 4 })[0] || null }; return last.best; };
  /** {wrong, why} after each tap: while squares are missing only a colour that is there too often. All there and no cube has them: the squares in which the nearest cube is another one. */
  function check(c) {
    for (const [k, name] of Object.entries(NAMES)) { const ids = CELLS.filter(id => c[id] === k); if (ids.length > 9) return { wrong: ids.filter(id => !CENTRES[id]), why: `There are ${ids.length} ${name} squares. Each colour is there 9 times.` }; }
    if (!full(c)) return { wrong: [], why: '' };
    const best = near(c); if (!best) return { wrong: [], why: 'No cube has these colours. Compare all six sides.' }; if (!best.cost) return { wrong: [], why: '' };
    const wrong = [...FACES].flatMap(f => WAY[0].filter(k => best.cube.colours[cell(f, WAY[best.ways[f]][k])] !== c[cell(f, k)]).map(k => cell(f, k)));
    return { wrong, why: 'No cube has these colours. Compare the squares with a pink frame first.' };
  }
  /** The cube that has exactly these squares, held as at the start of the guiding; null: none */
  const cubeOf = c => { const best = full(c) && near(c); return best && !best.cost ? best.cube.copy() : null; };
  return { CENTRES, SIDES, check, cubeOf, seenAs };
}
