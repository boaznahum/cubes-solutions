// "Scramble a cube": every move can be done on the real cube, none is for nothing, and all kinds of cubes come. node test/scramble.mjs [N]
import { random, SOLVED } from './_solved.mjs';
import { scramble } from '../src/scramble.js';
const rnd = random(4), many = +process.argv[2] || 3000, seen = new Set(), shapes = new Set(); let bad = 0, least = 54;
for (let i = 0; i < many; i++) {
  const { moves, cube } = scramble(SOLVED(), rnd), c = SOLVED(); c.turn(moves.join(' ')); const L = c.look(); seen.add(L); shapes.add(L.split(' ')[1]);
  if (L !== cube.look() || moves.length !== 24 || moves.some((m, k) => 'DL'.includes(m[0]) || k && m[0] === moves[k - 1][0])) bad++;
  least = Math.min(least, Object.keys(c.colours).filter(id => c.colours[id] !== c.colours[id[0] + '22']).length);
}
console.log(`${bad ? 'BAD' : 'ok '} ${many} scrambles, ${bad} wrong; ${seen.size} different cubes, ${shapes.size} shapes of 440; at least ${least} squares away from their side`); process.exit(bad ? 1 : 0);
