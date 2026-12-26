// #67: a cube that can be solved is never refused, and one with a mistake that can't be is found: twisted corners, flipped edge middles, swapped pieces, wrong colours. And how long it takes.
//   node test/analyse.mjs [PART]      PART 0 or 1: half of the cubes
import fs from 'node:fs';
import { reason, solvable, why } from '../src/analyse.js';
import { ready } from '../src/bank.js';
import { CELLS, kind, PIECES, PLACE } from '../src/cube.js';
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
// #77: the reason that the page names, and what it tells the reader to do: done on the cube, it can be solved. [the mistake, what must be named, how it is put right]
const out = id => PLACE[id[0] + '33'].map(v => v / 2), clock = p => { const [a, b, c] = p.map(out), d = a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]); return d < 0 ? p : [p[0], p[2], p[1]]; };      // the squares of a corner clockwise, looked at from outside
const twist = (c, n) => { const long = c.long(), p = clock(pick(of('corner').filter(p => !p.some(id => long[id])))); for (let k = 0; k < n; k++) { const l = look(c, p); put(c, [l[2], l[0], l[1]], p); } }, free = c => { const long = c.long(); return of('midge').filter(p => !p.some(id => long[id])); };
const flip = c => { const p = pick(free(c)); put(c, look(c, p).reverse(), p); }, swap = c => { const l = free(c), p = pick(l), q = pick(l.filter(x => x !== p)); put(c, put(c, look(c, p), q), p); if (why(c)?.flipped) put(c, look(c, p).reverse(), p); };
const REASONS = [
  ['a corner twisted clockwise', c => twist(c, 1), /^This cube can't be solved: one corner is twisted\.$/, /twist one corner that has no long tile a third of a turn, against the clock/, c => twist(c, 2)],
  ['a corner twisted the other way', c => twist(c, 2), /^This cube can't be solved: one corner is twisted\.$/, /twist one corner that has no long tile a third of a turn, clockwise/, c => twist(c, 1)],
  ['an edge middle flipped', flip, /^This cube can't be solved: one edge middle is flipped\.$/, /put it back turned round/, flip],
  ['two edge middles swapped', swap, /^This cube can't be solved: two pieces are swapped\.$/, /two edge middles that have no long tile, and swap them/, swap],
  ['twisted and flipped', c => { twist(c, 1); flip(c); }, /: one corner is twisted, and one edge middle is flipped\.$/, /twist one corner/, c => { twist(c, 2); flip(c); }],
];
const can = c => { const t = performance.now(), r = solvable(c, cases, later); longest = Math.max(longest, performance.now() - t); return r; }, bank = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))).filter((_, i) => !process.argv[2] || i % 2 === +process.argv[2]), found = {};
for (const b of bank) {
  if (!can(ready(b))) { bad++; console.log('WRONG: refused:', b.name); }
  for (const [name, spoil] of Object.entries(MISTAKES)) for (let k = 0; k < 4; k++) { const c = ready(b), was = JSON.stringify(c.colours); spoil(c); if (JSON.stringify(c.colours) === was) continue; const f = found[name] = found[name] || [0, 0]; f[1]++; if (!can(c)) f[0]++; }
}
for (const [name, spoil, says, todo, mend] of REASONS) { let ok = 0, n = 0; for (const b of bank) { const c = ready(b); if (reason([c])) { bad++; console.log('WRONG: a reason for a good cube:', b.name); } spoil(c); if (Object.values(why(c) || {}).filter(Boolean).length === 0) continue; n++; const [one, two] = reason([c]) || ['', ''], no = !can(c); mend(c); if (no && says.test(one) && todo.test(two) && can(c)) ok++; else console.log('WRONG:', name, '|', b.name, '|', one, two, no, can(c)); } if (ok < n || !n) bad++; console.log(`${name}: named, and can be solved when it is put right as the page says: ${ok} of ${n}`); }
for (const [name, [n, all]] of Object.entries(found)) { const must = !/X-centres|two edge/.test(name), is = !must || n === all; if (!is) bad++; console.log(`${is ? 'ok' : 'WRONG'}: ${name}: ${n} of ${all} can't be solved${must ? '' : ' (the others are real cubes too)'}`); }
console.log(`${bank.length} ready cubes can be solved; the longest took ${(longest / 1000).toFixed(2)} s; ${bad} wrong`); process.exit(bad ? 1 : 0);
