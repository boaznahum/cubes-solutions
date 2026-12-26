// Photos may be taken any way round. With every colour read right: is the reader's own cube always the one that comes, or one of those that "Which one is your cube?" shows? (#55; #53 in the bandaged app.)
//   node test/round.mjs [CUBES] [SEED]      whole scrambles, every place of the way to the solved cube, a few turns from solved, the ready cubes; each photo turned by chance      exit 1: the reader's cube is missing
import fs from 'node:fs';
import { CELLS, Cube, SOLVED } from '../src/cube.js';
import { assemble } from '../src/assemble.js';
import { held, script } from '../src/guide.js';
import { readPage } from '../src/page.js';
const many = +process.argv[2] || 200; let seed = +process.argv[3] || 5; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
const RGB = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 90, 200], G: [55, 165, 80], R: [190, 40, 55], O: [242, 125, 40] }, spin = i => (i % 3) * 3 + 2 - Math.floor(i / 3);
const at = new URL('..', import.meta.url).pathname, { cases } = readPage(fs.readFileSync(at + '../../guides/beginner-3x3/index.html', 'utf8'));
const text = c => CELLS.map(id => c[id]).join(''), ROUND = ['', 'x', 'x2', "x'", 'z', "z'"].flatMap(a => ['', 'y', 'y2', "y'"].map(b => `${a} ${b}`.trim())), any = cube => ROUND.map(m => text((m ? cube.copy().turn(m) : cube).colours)).sort()[0];
const turned = n => { const c = new Cube(SOLVED); for (let i = 0; i < n; i++) c.turn('UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]); return c; };
const list = [], add = (kind, cube) => list.push([kind, cube]), ids = [...CELLS].sort();
for (const c of JSON.parse(fs.readFileSync(at + 'cubes.json', 'utf8'))) add('ready cube', new Cube(Object.fromEntries(ids.map((id, i) => [id, c.colours[i]]))));
for (const m of ['U2 D2 F2 B2 R2 L2', "U D' R L' F B' U D'", 'R2 L2 U2 D2', 'F2 B2 R2 L2', 'R2 F2 R2 F2 R2 F2', 'U2 D2']) add('pattern', new Cube(SOLVED).turn(m));
for (let i = 0; i < many; i++) { add('scramble', turned(25)); add('few turns', turned(1 + rnd(7))); if (i % 8 === 0) for (const s of script(held(turned(25)), cases, 'advanced')) if (rnd(4) === 0) add(`on the way: ${s.stage}`, s.after); }
const got = {}, missing = []; let asked = 0, most = 0;
for (const [kind, cube] of list) {
  const faces = [...'UDFBRL'].sort(() => rnd(3) - 1).map(f => { let l = [1, 2, 3].flatMap(r => [1, 2, 3].map(k => RGB[cube.colours[f + r + k]])); for (let n = rnd(4); n--;) { const o = []; l.forEach((x, i) => { o[spin(i)] = x; }); l = o; } return { squares: l }; });
  const r = assemble(faces), mine = any(cube), g = got[kind] ??= [0, 0, 0], there = (r.cubes || []).map(any); g[0]++;
  if (there.length > 1) { g[1]++; asked++; most = Math.max(most, there.length); } if (!there.includes(mine) || r.solvable === false) { g[2]++; missing.push(`${kind}: ${text(cube.colours)}: ${r.error || `${there.length} other cube${there.length > 1 ? 's' : ''}`}`); }
}
for (const [k, [n, a, m]] of Object.entries(got)) console.log(`${m ? 'WRONG' : 'ok'}: ${k}: ${n} cubes, ${a} with the question which one, ${m} without the reader's own cube`);
console.log(`${list.length} cubes, ${asked} with the question (at most ${most} to choose from), ${missing.length} wrong`); missing.slice(0, 6).forEach(m => console.log('  ' + m));
process.exit(missing.length ? 1 : 0);
