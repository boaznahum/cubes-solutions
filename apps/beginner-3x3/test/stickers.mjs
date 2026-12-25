// Stickers in wrong places (Boaz, issue 6): are they noticed, and is no good cube ever blamed? From real readings of photos (their colours), without the photos:
//   python3 test/photos.py DIR faces > FACES.json      then   node test/stickers.mjs FACES.json      (half a minute)
// k stickers of a reading change places, or one layer was turned after some of the photos.
import { execFile } from 'node:child_process';
import fs from 'node:fs';
import { promisify } from 'node:util';
import { assemble, seen } from '../src/assemble.js';
import { CELLS, Cube } from '../src/cube.js';
import { legal } from '../src/legal.js';
const all = JSON.parse(fs.readFileSync(process.argv[2]));
let s = 7; const rnd = n => { s = (s * 1103515245 + 12345) % 2147483648; return Math.floor(s / 2147483648 * n); };
const faces = f => f.map(squares => ({ squares }));
/** k stickers go round in a ring, each to a square of another colour; centres stay */
function moved(f, look, k) {
  for (;;) { const l = []; while (l.length < k) { const x = [rnd(6), rnd(9)]; if (x[1] !== 4 && !l.some(y => y[0] === x[0] && y[1] === x[1])) l.push(x); }
    if (k % 2 === 0 ? l.some((x, i) => look[x[0]][x[1]] === look[l[i ^ 1][0]][l[i ^ 1][1]]) : l.some((x, i) => look[x[0]][x[1]] === look[l[(i + 1) % k][0]][l[(i + 1) % k][1]])) continue;
    const out = f.map(g => g.slice()); l.forEach((x, i) => { const y = k % 2 === 0 ? l[i ^ 1] : l[(i + 1) % k]; out[x[0]][x[1]] = f[y[0]][y[1]]; }); return out; }
}
/** The cell of each square of each photo: the way round that is nearest to the good cube. */
const spin = i => (i % 3) * 3 + 2 - Math.floor(i / 3), OF = { B: 'F', R: 'R', G: 'B', O: 'L', Y: 'U', W: 'D' };
const cellsOf = (look, cube) => look.map(l => { let at = [...Array(9).keys()], best = [-1]; for (let n = 0; n < 4; n++) { const ids = at.map(k => OF[l[4]] + (Math.floor(k / 3) + 1) + (k % 3 + 1)), same = ids.filter((id, k) => cube.colours[id] === l[k]).length; if (same > best[0]) best = [same, ids]; at = at.map(spin); } return best[1]; });
/** One layer is turned after some of the photos: the later photos show the turned cube. */
function turned(f, look, cube) {
  const cells = cellsOf(look, cube), move = 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)], from = new Cube(Object.fromEntries(CELLS.map(id => [id, id]))).turn(move).colours, rgb = {}, order = [0, 1, 2, 3, 4, 5].sort(() => rnd(2) - .5), after = order.slice(0, 1 + rnd(5));
  cells.forEach((ids, i) => ids.forEach((id, k) => { rgb[id] = f[i][k]; }));
  return f.map((g, i) => (after.includes(i) ? g.map((_, k) => rgb[from[cells[i][k]]]) : g));
}
const PARTS = 4, part = process.argv[3];
if (part === undefined) {      // four at once
  const run = promisify(execFile), l = await Promise.all([...Array(PARTS).keys()].map(i => run(process.execPath, [process.argv[1], process.argv[2], String(i)], { maxBuffer: 1e8 }))), sum = {}; let bad = 0;
  for (const { stdout } of l) for (const [what, how, note] of JSON.parse(stdout)) { sum[what] = sum[what] || {}; sum[what][how] = (sum[what][how] || 0) + 1; if (/^WRONG/.test(how)) { bad++; console.log(`${how}: ${what}: ${note}`); } }
  for (const [what, n] of Object.entries(sum)) console.log(`${what}: ${Object.entries(n).map(([k, v]) => `${v} ${k}`).join(', ')}`);
  const told = k => (sum[`${k} stickers moved`]['announced, marked'] || 0) + (sum[`${k} stickers moved`].announced || 0), all4 = k => Object.values(sum[`${k} stickers moved`]).reduce((a, b) => a + b, 0), rate = [2, 3, 4, 6].map(k => told(k) / all4(k));
  if (rate.some(r => r < .75)) { bad++; console.log(`WRONG: too few are announced: ${rate.map(r => r.toFixed(2)).join(' ')}`); }
  console.log(bad ? 'WRONG' : 'all right'); process.exit(bad ? 1 : 0);
}
/** What the reader gets. */
const got = r => (r.error === 'moved' ? 'announced' : r.error ? 'asks for new photos' : r.moved ? 'announced, marked' : !r.solvable || !legal(r.cubes[0].colours).ok ? 'every piece is there, not solvable' : 'a cube'), out = [];
s += +part;
for (const [n, x] of all.entries()) {
  if (n % PARTS !== +part) continue; const f = x.read.faces, look = seen(faces(f)), name = `${x.set}, ${x.light}`; if (!look) continue;
  const r = assemble(faces(f)), how = got(r), broken = x.set === 'real/white';      // his white cube has stickers in wrong places
  if (broken) { out.push(['the white cube', /^announced/.test(how) ? how : 'WRONG ' + how, name]); continue; }
  out.push(['a good cube', /^announced/.test(how) ? 'WRONG: blamed' : how, name]); if (how !== 'a cube') continue;
  for (const k of [2, 3, 4, 6]) {
    const q = assemble(faces(moved(f, look, k))), h = got(q);      // "a cube" is right only if that is a real cube too, by chance: then nobody can see it
    out.push([`${k} stickers moved`, h === 'a cube' && q.over > 0 ? 'WRONG: a cube that is not there' : h === 'a cube' && q.strain > 60 ? 'read as another cube' : h, `${name}, over ${q.over}`]);
  }
  for (let t = 0; t < 2; t++) { const q = assemble(faces(turned(f, look, r.cubes[0]))); out.push(['a layer turned between the photos', got(q), name]); }
}
console.log(JSON.stringify(out));
