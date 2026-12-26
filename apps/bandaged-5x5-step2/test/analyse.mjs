// #67: a cube that can be solved is never refused, and one with a mistake that can't be is found: twisted corners, flipped edge middles, swapped pieces, wrong colours. And how long it takes.
//   node test/analyse.mjs [PART]      PART 0 or 1: half of the cubes
import fs from 'node:fs';
import { solvable } from '../src/analyse.js';
import { ready } from '../src/bank.js';
import { CELLS, kind, PIECES } from '../src/cube.js';
import { readLater, readPage } from '../src/page.js';
const read = f => fs.readFileSync(new URL('../../../guides/' + f, import.meta.url), 'utf8'), page = read('bandaged-5x5/index.html'), { cases } = readPage(page), later = readLater(page, JSON.parse(read('bandaged-5x5/algs.json')), read('beginner-3x3/index.html'));
let seed = 11, bad = 0, longest = 0; const rnd = n => { seed = (seed * 48271) % 2147483647; return seed % n; }, of = k => PIECES.filter(p => kind(p[0]) === k), pick = l => l[rnd(l.length)];
const put = (c, from, to) => { const was = to.map(id => c.colours[id]); from.forEach((v, i) => { c.colours[to[i]] = v; }); return was; }, look = (c, p) => p.map(id => c.colours[id]);
const MISTAKES = {
  'a corner twisted': c => { const p = pick(of('corner')), l = look(c, p); put(c, [l[1], l[2], l[0]], p); },
  'an edge middle flipped': c => { const p = pick(of('midge')); put(c, look(c, p).reverse(), p); },
  'two edge middles swapped': c => { const [p, q] = [pick(of('midge')), pick(of('midge'))]; const l = look(c, p); put(c, put(c, l, q), p); },
  'one square with a wrong colour': c => { const id = pick(CELLS.filter(x => kind(x) !== 'centre')); c.colours[id] = pick([...'YWBRGO'].filter(x => x !== c.colours[id])); },
  'two X-centres of two colours swapped': c => { const l = CELLS.filter(x => kind(x) === 'x'), a = pick(l), b = pick(l), v = c.colours[a]; c.colours[a] = c.colours[b]; c.colours[b] = v; },
};
const can = c => { const t = performance.now(), r = solvable(c, cases, later); longest = Math.max(longest, performance.now() - t); return r; }, bank = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))).filter((_, i) => !process.argv[2] || i % 2 === +process.argv[2]), found = {};
for (const b of bank) {
  if (!can(ready(b))) { bad++; console.log('WRONG: refused:', b.name); }
  for (const [name, spoil] of Object.entries(MISTAKES)) for (let k = 0; k < 4; k++) { const c = ready(b), was = JSON.stringify(c.colours); spoil(c); if (JSON.stringify(c.colours) === was) continue; const f = found[name] = found[name] || [0, 0]; f[1]++; if (!can(c)) f[0]++; }
}
for (const [name, [n, all]] of Object.entries(found)) { const must = !/X-centres|two edge/.test(name), is = !must || n === all; if (!is) bad++; console.log(`${is ? 'ok' : 'WRONG'}: ${name}: ${n} of ${all} can't be solved${must ? '' : ' (the others are real cubes too)'}`); }
console.log(`${bank.length} ready cubes can be solved; the longest took ${(longest / 1000).toFixed(2)} s; ${bad} wrong`); process.exit(bad ? 1 : 0);
