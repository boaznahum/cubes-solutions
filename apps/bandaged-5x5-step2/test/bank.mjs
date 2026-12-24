// The ready cubes: each is solved to the end with the cases that build/bank.py says, and together they use every case.   node test/bank.mjs
import fs from 'node:fs';
import { readPage } from '../src/page.js';
import { about, ready } from '../src/bank.js';
import { script } from '../src/guide.js';
const read = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), { cases } = readPage(read('../../../guides/bandaged-5x5/index.html'));
let bad = 0;
const seen = new Set();
for (const c of JSON.parse(read('../cubes.json'))) {
  const cube = ready(c), steps = script(cube, cases, 'quick'), a = about(cube, cases), done = !!steps[steps.length - 1].done;
  const used = steps.filter(s => s.sequence).map(s => { const k = cases.find(x => x.number === s.place.number); return s.place.number + (k.pictures[1].moves === s.sequence.join(' ') ? 'm' : ''); });
  used.forEach(u => seen.add(u));
  const ok = done && used.join(' ') === c.needs;
  bad += !ok;
  console.log(ok ? 'ok ' : 'NOT', c.name, '|', a.down, 'down |', a.colours.map(x => x.colour + ' ' + x.cases.join(' ')).join(', '), ok ? '' : `| ${done ? 'solved' : 'NOT SOLVED'}, now ${used.join(' ')}, build/bank.py says ${c.needs}`);
}
const all = cases.flatMap(c => [c.number + '', c.number + 'm']), missing = all.filter(x => !seen.has(x));
if (cases.some(c => !seen.has(c.number + '') && !seen.has(c.number + 'm'))) bad++;
console.log('not used by any:', missing.join(' ') || 'none', '(m = the mirror)');
process.exit(bad ? 1 : 0);
