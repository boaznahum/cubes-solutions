// The list "Moves" (#257): the letters are those of the steps, and each arrow goes the way of its move in the model.   node test/moves.mjs
import { CELLS, Cube, PLACE, SOLVED, carry } from '../src/cube.js';
import { script } from '../src/guide.js';
import { MOVES, arrowsOf } from '../src/moves.js';
import { CASES, scramble } from './solve.mjs';
import { check } from '../../shared/test/_moves.mjs';
const used = [];
for (let n = 0; n < 400; n++) { const c = new Cube(SOLVED).turn(scramble(n)); for (const way of ['beginner', 'advanced']) for (const s of script(c, CASES, way)) used.push(...(s.turn || [])); }
// The sides and z turn only by half, and the list has them as R2, F2, z2. The shared check knows letters without the 2.
const bare = m => m.replace('2', ''), full = Object.fromEntries(MOVES.map(m => [bare(m), m])), quarter = used.filter(m => /^[RLFBxz]'?$/.test(m)); if (quarter.length) { console.log(`WRONG: a quarter turn of a side: ${quarter[0]}`); process.exit(1); }
check({ MOVES: MOVES.map(bare), arrowsOf: m => arrowsOf(full[m]), used, pairs: m => CELLS.filter(id => carry(full[m])[id] !== id).map(id => [PLACE[id], PLACE[carry(full[m])[id]]]) });
