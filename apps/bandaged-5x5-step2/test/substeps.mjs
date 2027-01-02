// The sub-steps that ">>" runs over (#84), in every ready cube, in both ways: where do they begin?
//   node test/substeps.mjs          the checks
//   node test/substeps.mjs show N   the sub-steps of ready cube N, to read
import fs from 'node:fs';
import { readLater, readPage } from '../src/page.js';
import { script, starts } from '../src/guide.js';
import { ready } from '../src/bank.js';
const read = f => fs.readFileSync(new URL('../../../guides/bandaged-5x5/' + f, import.meta.url), 'utf8'), { cases } = readPage(read('index.html')), later = readLater(read('index.html'), JSON.parse(read('algs.json')), read('../beginner-3x3/index.html'));
const bank = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))), show = process.argv[2] === 'show' ? +process.argv[3] : -1, wrong = new Map(), no = (t, c) => wrong.set(t, wrong.get(t) || c.name);
let all = 0, screens = 0;
for (const [n, c] of bank.entries()) for (const way of ['learn', 'quick']) {
  if (show >= 0 && n !== show) continue;
  const steps = script(ready(c), cases, way, 'bank', later), at = steps.map((s, i) => i).filter(i => starts(steps, i)); screens += steps.length; all += at.length;
  const parts = at.map((from, k) => steps.slice(from, at[k + 1]));
  if (show >= 0) { console.log(`\n${way}`); for (const l of parts) console.log(`${l.flatMap(s => s.turn).length} moves: ${l.filter((s, i) => !s.sequence || !i || l[i - 1].title !== s.title).map(s => s.title + (s.sequence ? '' : '.')).join(' | ')}`); continue; }
  for (const [k, l] of parts.entries()) {
    const t = l[0].title, moves = l.flatMap(s => s.turn).length;
    if (l[0].sequence && l[0].at > 0) no(`a sub-step begins in the middle of a row: ${t}`, c);
    const step = l.findIndex(s => /^Step \d( is done)?$/.test(s.title)); if (step >= 0 && (step || l.some(s => !s.opens && !s.ends))) no(`"${l[step].title}" is not a sub-step of its own: ${l.map(s => s.title).join(' / ').slice(0, 160)}`, c);
    for (const [i, s] of l.entries()) if (s.sequence && (s.at !== undefined || s.turn.join(' ') !== s.sequence.join(' '))) no(`a row on more than one page (#259): ${s.title} of ${s.sequence.join(' ')}, page ${i + 1} of its sub-step`, c);
    if (moves > 60) no(`${moves} moves in one: ${t}`, c);
  }
}
if (show < 0) { console.log(`${bank.length} ready cubes, both ways: ${screens} screens in ${all} sub-steps; ${wrong.size} kinds of mistakes`); for (const [t, c] of wrong) console.log(`WRONG: ${t} (${c})`); process.exit(wrong.size ? 1 : 0); }
