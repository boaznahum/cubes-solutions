// The list "Moves" (#257): the letters are those of the steps, and each arrow goes the way of its move in the model.   node test/moves.mjs
import { CELLS, Cube, PLACE, SOLVED, carry } from '../src/cube.js';
import { script } from '../src/guide.js';
import { MOVES, arrowsOf } from '../src/moves.js';
import { CASES, scramble } from './solve.mjs';
import { check } from '../../shared/test/_moves.mjs';
const used = [];
for (let n = 0; n < 400; n++) { const c = new Cube(SOLVED).turn(scramble(n)); for (const way of ['beginner', 'advanced']) for (const s of script(c, CASES, way)) used.push(...(s.turn || [])); }
check({ MOVES, arrowsOf, used, pairs: m => CELLS.filter(id => carry(m)[id] !== id).map(id => [PLACE[id], PLACE[carry(m)[id]]]) });
