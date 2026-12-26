// "Scramble a cube" (#76): every scramble is one that a real cube can do from solved, well mixed, and the app solves it to the end.   node test/scramble.mjs [N, default 100] [SEED]
import fs from 'node:fs';
import { solvable, why } from '../src/analyse.js';
import { judge } from '../src/assemble.js';
import { packed } from '../src/bank.js';
import { CELLS } from '../src/cube.js';
import { readLater, readPage } from '../src/page.js';
import { scramble, SOLVED, TURNS } from '../src/scramble.js';
const read = f => fs.readFileSync(new URL('../../../guides/' + f, import.meta.url), 'utf8'), page = read('bandaged-5x5/index.html'), { cases } = readPage(page), later = readLater(page, JSON.parse(read('bandaged-5x5/algs.json')), read('beginner-3x3/index.html'));
let seed = +process.argv[3] || 7, bad = 0, mixed = 0; const N = +process.argv[2] || 100, rnd = () => (seed = seed * 48271 % 2147483647) / 2147483647, no = (what, moves) => { bad++; console.log('WRONG:', what, '|', moves.join(' ')); }, seen = new Set(), used = new Set();
const same = c => { const l = c.long(); let n = 0, all = 0; for (const id of CELLS) for (const o of [id[0] + id[1] + (+id[2] + 1), id[0] + (+id[1] + 1) + id[2]]) if (c.colours[o] && l[id] !== o) { all++; if (c.colours[o] === c.colours[id]) n++; } return n / all; };      // how many neighbours have the same colour: 1 when solved, about .28 on a full scramble
if (judge(SOLVED()).bad || same(SOLVED()) !== 1) no('the solved cube itself', []);
for (let k = 0; k < N; k++) {
  const { moves, cube } = scramble(rnd), c = SOLVED(); if (twice(moves)) no('two turns of one layer, or three round one axis', moves);
  try { c.turn(moves.join(' ')); } catch (e) { no(e.message, moves); }
  if (moves.length !== TURNS || packed(c) !== packed(cube) || JSON.stringify(c.tiles) !== JSON.stringify(cube.tiles)) no('the moves do not make this cube', moves);
  if (judge(cube).bad || Object.values(why(cube)).some(Boolean)) no('not a real cube', moves); if (cube.colours.U33 !== 'Y' || cube.colours.F33 !== 'B') no('held another way', moves);
  if (!solvable(cube, cases, later)) no('the app does not solve it', moves); mixed += same(cube) / N; seen.add(packed(cube)); moves.forEach(m => used.add(m));
}
function twice(l) { const axis = m => 'UDFBRL'.indexOf(m[0]) >> 1, layer = m => m.replace(/['2]/, ''); return l.some((m, i) => i && layer(m) === layer(l[i - 1]) || i > 1 && axis(m) === axis(l[i - 1]) && axis(m) === axis(l[i - 2])); }
if (seen.size < N) no('the same scramble twice', []); if (mixed > .33) no(`not mixed enough: ${mixed}`, []); if (used.size !== 36) no(`only ${used.size} of the 36 turns are used`, []);
console.log(`${N} scrambles of ${TURNS} turns, each done on the cube and solved to the end; neighbours of the same colour: ${(100 * mixed).toFixed(0)}% (a full scramble: about 28%); ${bad} wrong`); process.exit(bad ? 1 : 0);
