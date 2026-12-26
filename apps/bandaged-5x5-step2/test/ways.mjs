// Step by step / Advanced, changed in the middle of a solve: what is played already stays, and the page goes on from the reader's own cube to the end.   node test/ways.mjs      PART=0 or 1: half of the cubes
import fs from 'node:fs';
import { readLater, readPage } from '../src/page.js';
import { changed, isWay, script, wayAt } from '../src/guide.js';
import { packed, ready } from '../src/bank.js';
import { solved } from '../src/guide6.js';
const read = f => fs.readFileSync(new URL('../../../guides/bandaged-5x5/' + f, import.meta.url), 'utf8'), { cases } = readPage(read('index.html')), later = readLater(read('index.html'), JSON.parse(read('algs.json')), read('../beginner-3x3/index.html'));
let bad = 0, n = 0, other = 0;
const same = (s, t) => s.title === t.title && packed(s.cube) === packed(t.cube) && packed(s.after) === packed(t.after), no = (...t) => { bad++; console.log(...t); };
for (const [nr, c] of JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))).entries()) if (!process.env.PART || nr % 2 === +process.env.PART) for (const [from, to] of [['learn', 'quick'], ['quick', 'learn']]) {
  const old = script(ready(c), cases, from, 'bank', later), rounds = [...new Set(old.map(s => s.round))], last = rounds.length - 1;
  for (const r of rounds.filter((_, i) => i === last || i % 6 === n % 6)) {
    n++;
    const way = changed(from, r, to), l = script(ready(c), cases, way, 'bank', later), i = l.findIndex(s => s.round === r), k = old.findIndex(s => s.round === r);
    if (!isWay(way) || wayAt(way, r) !== to || r && wayAt(way, r - 1) !== from) no(c.name, way, 'is not the way');
    if (i !== k || !l.slice(0, i).every((s, j) => same(s, old[j])) || packed(l[i].cube) !== packed(old[k].cube)) no(c.name, way, 'the cube is not the same any more');
    if (!solved(l.at(-1).after)) no(c.name, way, 'is not solved at the end');
    if (l.at(-1).round !== old.at(-1).round || packed(l[l.length - 2].cube) !== packed(old[old.length - 2].cube)) other++;
  }
}
// there and back, and again from the start
if (changed('learn.12.quick', 20, 'learn') !== 'learn.12.quick.20.learn' || changed('learn.12.quick', 12, 'learn') !== 'learn' || changed('learn.12.quick', 0, 'quick') !== 'quick' || changed('learn.12.quick.20.learn', 15, 'learn') !== 'learn.12.quick.15.learn') no('changed() is wrong');
console.log(`${n} changes of the way, ${bad} wrong (${other} of them give the rest other turns)`);
process.exit(bad || !other ? 1 : 0);
