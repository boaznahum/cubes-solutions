// A layer was turned after some of the photos, a face is of another cube, or stickers changed places and each photo has another light: is a cube that nobody holds ever shown without a word? (Boaz, issue 108: more freedom in the light must not hide it.)
//   node test/turned.mjs FACES.json [TIMES]      FACES.json: from `python3 test/photos.py DIR faces`; TIMES: for each reading, 4
// A cube is right when it is the one before the turn or the one after it (some photos look the same in both).
import { execFile } from 'node:child_process';
import fs from 'node:fs';
import { promisify } from 'node:util';
import { assemble, seen } from '../src/assemble.js';
import { CELLS, Cube } from '../src/cube.js';
const [file, times = '4', part] = process.argv.slice(2), PARTS = 4, all = JSON.parse(fs.readFileSync(file)).filter(x => x.set !== 'real/white' && x.truth.light !== 'bright');
if (part === undefined) {
  const run = promisify(execFile), l = (await Promise.all([...Array(PARTS).keys()].map(i => run(process.execPath, [process.argv[1], file, times, String(i)], { maxBuffer: 1e8 })))).flatMap(r => JSON.parse(r.stdout)); let bad = 0;
  for (const what of ['a layer turned', 'a face of another cube', 'stickers moved, uneven light']) { const x = l.filter(r => r.what === what), sum = {}; for (const r of x) sum[r.how] = (sum[r.how] || 0) + 1; const no = x.filter(r => r.how === 'A CUBE THAT IS NOT THERE');
    console.log(`${what}, ${x.length} times: ${Object.entries(sum).map(([k, v]) => `${v} ${k}`).join(', ')}`); if (no.length) console.log('   strain ' + no.map(r => r.strain).sort((a, b) => a - b).join(' ')); bad += no.length; }
  console.log(`${bad} of ${l.length} without a word`); process.exit(bad > l.length / 50 ? 1 : 0);
}
const LIGHT = [[1, 1, 1], [1.05, .95, .75], [1.1, .85, .5], [1.15, .75, .33], [.8, .95, 1.2], [.85, 1.1, .85], [.4, .4, .4], [.45, .34, .2], [1.7, 1.7, 1.7]];      // as in uneven.mjs
const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }, back = v => { v = Math.max(0, Math.min(1, v)); return 255 * (v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055); };
let s = 11 + +part * 7; const rnd = n => { s = (s * 1103515245 + 12345) % 2147483648; return Math.floor(s / 2147483648 * n); }, out = [], faces = f => f.map(g => ({ squares: g.map(q => q[0]), ...(g[0][1] && { deep: g.map(q => q[1]) }) })), pairs = x => x.read.faces.map((g, i) => g.map((q, k) => [q, x.read.deep?.[i][k]]));      // a square: [its colour, its colour where it shines least], always together
const spin = i => (i % 3) * 3 + 2 - Math.floor(i / 3), OF = { B: 'F', R: 'R', G: 'B', O: 'L', Y: 'U', W: 'D' }, key = c => CELLS.map(id => c.colours[id]).join('');
const cellsOf = (look, cube) => look.map(l => { let at = [...Array(9).keys()], best = [-1]; for (let n = 0; n < 4; n++) { const ids = at.map(k => OF[l[4]] + (Math.floor(k / 3) + 1) + (k % 3 + 1)), same = ids.filter((id, k) => cube.colours[id] === l[k]).length; if (same > best[0]) best = [same, ids]; at = at.map(spin); } return best[1]; });
const got = (r, real) => (r.error || r.moved || !r.solvable ? 'noticed' : real.some(k => r.cubes.some(c => key(c) === k)) ? 'right' : 'A CUBE THAT IS NOT THERE');
for (const [n, x] of all.entries()) {
  if (n % PARTS !== +part) continue; const f = pairs(x), look = seen(faces(f)), good = assemble(faces(f)); if (!look || good.error || good.moved || !good.solvable) continue; const cube = good.cubes[0], cells = cellsOf(look, cube);
  for (let t = 0; t < +times; t++) {
    const move = 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)], from = new Cube(Object.fromEntries(CELLS.map(id => [id, id]))).turn(move).colours, rgb = {}, order = [0, 1, 2, 3, 4, 5].sort(() => rnd(2) - .5), after = order.slice(0, 1 + rnd(5));
    cells.forEach((ids, i) => ids.forEach((id, k) => { rgb[id] = f[i][k]; }));
    const q = assemble(faces(f.map((g, i) => (after.includes(i) ? g.map((_, k) => rgb[from[cells[i][k]]]) : g)))); out.push({ what: 'a layer turned', how: got(q, [key(cube), key(cube.copy().turn(move))]), strain: q.strain });
  }
  if (x.light === 'as it is') for (let t = 0; t < 4 * times; t++) {      // k stickers in a ring, each to a square of another colour; then the light
    const m = f.map(g => g.slice()), k = 2 + t % 4, l = []; while (l.length < k) { const [i, j] = [rnd(6), rnd(9)], c = look[i][j], p = l.at(-1); if (j === 4 || l.some(y => y[0] === i && y[1] === j) || p && p[2] === c || l.length === k - 1 && l[0][2] === c) continue; l.push([i, j, c]); }
    l.forEach(([i, j], n) => { const [a, b] = l[(n + 1) % k]; m[i][j] = f[a][b]; }); const lit = m.map(g => { const w = LIGHT[rnd(LIGHT.length)]; return g.map(q => q.map(l => l && l.map((v, c) => back(lin(v) * w[c])))); });
    const q = assemble(faces(lit)); out.push({ what: 'stickers moved, uneven light', how: got(q, []), strain: q.strain });
  }
  const o = all[(n + 6 * (1 + rnd(5))) % all.length], l2 = seen(faces(pairs(o))), k = rnd(6); if (!l2 || o.set === x.set) continue; const j = l2.findIndex(l => l[4] === look[k][4]); if (j < 0) continue;
  const q = assemble(faces(f.map((g, i) => (i === k ? pairs(o)[j] : g)))); out.push({ what: 'a face of another cube', how: got(q, [key(cube)]), strain: q.strain });
}
console.log(JSON.stringify(out));
