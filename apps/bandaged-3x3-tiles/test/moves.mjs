// The list "Moves" (#257) has every letter that the method uses, each once, and no other.   node test/moves.mjs
import { JAAP, LAYER, PARTS, TO_ORANGE, TO_WHITE, CENTRES } from '../src/engine.js';
import fs from 'fs';
const src = fs.readFileSync(new URL('../src/moves.js', import.meta.url), 'utf8'), list = eval(/MOVES = (\[.*?\])/.exec(src)[1]);
const used = new Set([...Object.values(PARTS).flat(), ...Object.values(LAYER), ...Object.values(JAAP).flatMap(Object.values), TO_ORANGE, TO_WHITE, ...CENTRES.map(c => [...c.by, c.side].join(' '))].join(' ').split(' ').map(m => m[0]));
const right = [...used].sort().join() === [...list].sort().join() && new Set(list).size === list.length; console.log(`${right ? 'ok' : 'WRONG'}  the list: ${list.join(' ')}; used: ${[...used].join(' ')}`); process.exit(right ? 0 : 1);
