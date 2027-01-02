// The list "Moves" (#257): the letters are those of the steps, and each arrow goes the way of its move in the model.   node test/moves.mjs
import fs from 'fs';
import { PLACE, carry } from '../src/cube.js';
import { script } from '../src/guide.js';
import { ready } from '../src/bank.js';
import { readLater, readPage } from '../src/page.js';
import { MOVES, arrowsOf } from '../src/moves.js';
import { check } from '../../shared/test/_moves.mjs';
const read = f => fs.readFileSync(new URL('../../../guides/bandaged-5x5/' + f, import.meta.url), 'utf8'), { cases } = readPage(read('index.html')), later = readLater(read('index.html'), JSON.parse(read('algs.json')), read('../beginner-3x3/index.html')), used = [];
for (const b of JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url)))) for (const way of ['learn', 'quick']) for (const s of script(ready(b), cases, way, 'bank', later)) used.push(...(s.turn || []));
check({ MOVES, arrowsOf, used, also: ['B'], pairs: m => Object.keys(PLACE).filter(id => carry(m)[id] !== id).map(id => [PLACE[id], PLACE[carry(m)[id]]]) });
