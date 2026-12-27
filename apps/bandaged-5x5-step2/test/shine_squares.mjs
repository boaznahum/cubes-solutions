// The lamp's reflection on the stickers (#139), without photos: the colours of the ready cubes, a little uneven, with white light on one or four stickers of one photo. Does the app still put the right cube together, and does it say so when it can't?
//   node test/shine_squares.mjs [N]        N cases (36). The real photos: test/photos.py DIR shine.   Exit 1: a wrong cube in silence, or fewer than 9 of 10 right
import fs from 'node:fs';
import { ready } from '../src/bank.js';
import { assemble, fits } from '../src/assemble.js';
import { CELLS } from '../src/cube.js';
const N = +(process.argv[2] || 36), RGB = { Y: [228, 223, 53], W: [220, 218, 216], B: [90, 164, 216], G: [47, 159, 80], R: [189, 47, 69], O: [238, 122, 44] };
const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }, back = v => 255 * (v <= .0031308 ? v * 12.92 : 1.055 * Math.min(1, v) ** (1 / 2.4) - .055);
let seed = 11; const rnd = n => { seed = (seed * 48271) % 2147483647; return seed % n; }, look = c => CELLS.map(id => c.colours[id]).join('') + c.look().sort().join();
const bank = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))), n = { right: 0, noticed: 0, silent: 0 };
for (let i = 0; i < N; i++) {
  const cube = ready(bank[i * 5 % bank.length]), long = cube.long(), lit = rnd(6), shine = [.1, .25, .4][i % 3], many = i % 2 ? 4 : 1, on = new Set(); while (on.size < many) on.add([0, 1, 2, 3, 4, 5, 9, 10, 14, 15, 19, 20, 21, 22, 23, 24][rnd(16)]);
  const photos = [...'LUBDRF'].map((f, k) => {
    const ids = [...Array(25)].map((_, j) => `${f}${Math.floor(j / 5) + 1}${j % 5 + 1}`), joins = []; ids.forEach((id, j) => [j % 5 < 4 ? j + 1 : -1, j + 5].forEach(t => { if (t > 0 && t < 25) joins.push([j, t, long[id] === ids[t] ? 1 : 0]); }));
    return { joins, squares: ids.map((id, j) => { const b = .92 + rnd(17) / 100; return RGB[cube.colours[id]].map(v => back(Math.min(1, lin(v) * b + (k === lit && on.has(j) ? shine : 0)))); }) };
  });
  while (cube.colours.F33 !== 'B') cube.turn('y');
  const r = assemble(photos), all = r.cube ? fits(r.cube).map(look) : []; n[!r.error && !r.bad && all.includes(look(cube)) ? 'right' : r.error || r.bad || r.unsure || r.badTiles ? 'noticed' : 'silent']++;
}
const ok = !n.silent && n.right >= .9 * N; console.log(`${N} cubes with a reflection on one or four stickers: ${n.right} right, ${n.noticed} wrong and the page says so, ${n.silent} wrong in silence`); process.exit(ok ? 0 : 1);
