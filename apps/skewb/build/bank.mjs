// Makes the ready Skewbs: from only the last step to a long whole one. Together they need every case of the guide.   node build/bank.mjs [check]
import fs from 'node:fs';
import { Cube, SOLVED, whole } from '../src/cube.js';
import { held, script } from '../src/guide.js';
import { readPage } from '../src/page.js';
import { packed, ready } from '../src/bank.js';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/skewb/index.html', import.meta.url), 'utf8')), FILE = new URL('../cubes.json', import.meta.url);
let seed = 3; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
const id = c => [c.case, c.at, c.shows].filter(Boolean).join(' '), used = s => new Set(s.filter(x => x.rule).map(x => id(x.rule))), turns = s => s.flatMap(x => x.turn).filter(m => !whole(m)).length;
const every = s => { const n = ['white', 'yellow', 'top', 'sides'], has = n.map(x => s.some(y => y.stage === x && y.turn.some(m => !whole(m)))); return has.slice(has.indexOf(true)).every(Boolean); };      // from its first step on, each one has something to do: the list says "All four steps"
const seen = new Set(), solve = c => script(c, cases, 'advanced'), many = Array.from({ length: 600 }, () => solve(new Cube(SOLVED).turn(Array.from({ length: 40 }, () => ['R', "R'", 'L', "L'", 'y', 'side'][rnd(6)]).join(' '))));
if (process.argv[2] === 'check') JSON.parse(fs.readFileSync(FILE, 'utf8')).forEach(c => used(solve(ready(c))).forEach(x => seen.add(x)));
else {
  // [the step it begins with, its name, a case that it must have, how many turns]
  const list = [['sides', 'One centre matches', 'star-one', [8, 8]], ['sides', 'No centre matches', 'star-none', [16, 16]], ['top', 'The last two steps', 'star-top B', [16, 24]], ['yellow', 'White face is done', 'two-up yellow F', [20, 40]], ['white', 'A whole Skewb', 'bring URB', [24, 32]], ['white', 'A long one', 'back DLB', [38, 46]], ['white', 'The longest one', 'star-none', [45, 99]]].map(([stage, name, must, [low, high]]) => {
    const all = many.flatMap(s => { const x = s.find(x => x.stage === stage && x.intro && !s.slice(0, s.indexOf(x)).some(y => y.stage === stage)); return x ? [held(x.cube)] : []; }).map(c => [c, solve(c)]).filter(([, s]) => used(s).has(must) && every(s) && turns(s) >= low && turns(s) <= high);
    const best = all.sort((a, b) => [...used(b[1])].filter(x => !seen.has(x)).length - [...used(a[1])].filter(x => !seen.has(x)).length || (name === 'The longest one' ? turns(b[1]) - turns(a[1]) : 0))[0];
    if (!best) throw new Error('none for ' + name);
    used(best[1]).forEach(x => seen.add(x)); return { name, colours: packed(best[0]) };
  });
  fs.writeFileSync(FILE, JSON.stringify(list.map((c, i) => ({ id: 'c' + String(i + 1).padStart(2, '0'), ...c })), null, 1) + '\n');
}
const miss = cases.map(id).filter(c => !seen.has(c));
const less = JSON.parse(fs.readFileSync(FILE, 'utf8')).filter(c => !every(solve(ready(c)))).map(c => c.name);
if (less.length) console.log(`a step with nothing to do: ${less.join(', ')}`);
console.log(`${seen.size} cases used, not used: ${miss.join(' | ') || 'none'}`);
process.exit(miss.length || less.length ? 1 : 0);
