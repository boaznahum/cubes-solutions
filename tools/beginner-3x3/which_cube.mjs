/**
 * Which scrambles make the 3x3 app ask "Which one is your cube?": how many real cubes fit the six photos,
 * with every colour read right. Uses the app's own code (apps/beginner-3x3/src).
 *
 * Run:  node tools/beginner-3x3/which_cube.mjs ["R2 L2 U2" ...]
 */
import { Cube, SOLVED } from '../../apps/beginner-3x3/src/cube.js';
import { assemble } from '../../apps/beginner-3x3/src/assemble.js';

const RGB = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 90, 200], G: [55, 165, 80], R: [190, 40, 55], O: [242, 125, 40] };
const moves = process.argv.slice(2).length ? process.argv.slice(2) : ['R2 U2', 'R2 L2 U2', 'U2 R2 F2'];
for (const m of moves) {
  const c = new Cube(SOLVED).turn(m);
  const r = assemble([...'UDFBRL'].map(f => ({ squares: [1, 2, 3].flatMap(a => [1, 2, 3].map(k => RGB[c.colours[f + a + k]])) })));
  console.log(m, '->', (r.cubes || []).length, 'cubes', r.error || '');
}
