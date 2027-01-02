// The list "Moves" (#257): the letters are those of the steps, and each arrow goes the way of its move in the model.   node test/moves.mjs
import fs from 'fs';
import { CELLS, Cube, PLACE, SOLVED, carry } from '../src/cube.js';
import { held, script } from '../src/guide.js';
import { readPage } from '../src/page.js';
import { MOVES, arrowsOf } from '../src/moves.js';
import { check } from '../../shared/test/_moves.mjs';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/skewb/index.html', import.meta.url), 'utf8')), used = [];
for (let n = 0; n < 300; n++) { const c = new Cube(SOLVED).turn(Array.from({ length: 40 }, () => ['R', "R'", 'L', "L'", 'y', 'side'][Math.random() * 6 | 0]).join(' ')); for (const way of ['beginner', 'advanced']) for (const s of script(held(c), cases, way)) used.push(...(s.turn || [])); }
check({ MOVES, arrowsOf, used, slope: .9, pairs: m => CELLS.filter(id => carry(m)[id] !== id).map(id => [PLACE[id], PLACE[carry(m)[id]]]) });
