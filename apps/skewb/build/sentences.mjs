// Every sentence that the app can say: the list for the voice and for the Hebrew texts.   node build/sentences.mjs
import { CORNERS, Cube, SOLVED } from '../src/cube.js';
import { NAMES } from '../src/legal.js';
import { TELL } from '../src/tell.js';
import { SAY, names } from '../src/guide.js';
export function sentences() {
  const out = new Set(), sides = ['blue', 'red', 'green', 'orange'], solved = new Cube(SOLVED), white = CORNERS.filter(at => at[0] === 'D').map(at => names(solved.piece(at)));
  const all = { facing: () => ['white'].flatMap(d => sides.map(f => SAY.facing(d, f))).concat(Object.values(NAMES).includes('white') ? [SAY.facing('white', 'yellow')] : []), some: () => [1, 2, 3].map(SAY.some), any: () => white.map(SAY.any), now: () => white.map(SAY.now), finds: () => sides.map(SAY.finds) };
  const walk = (v, k) => { if (typeof v === 'string') out.add(v); else if (typeof v === 'function') all[k]().forEach(t => out.add(t)); else for (const [k2, x] of Object.entries(v)) walk(x, k2); };
  walk(SAY); walk(TELL); return [...out];
}
if (process.argv[1]?.endsWith('sentences.mjs')) sentences().forEach(t => console.log(t));
