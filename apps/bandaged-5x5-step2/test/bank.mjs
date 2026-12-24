// The ready cubes: each is solved to the end with the cases that build/bank.py says, and together they use every case.   node test/bank.mjs
import fs from 'node:fs';
import { readPage } from '../src/page.js';
import { about, ready } from '../src/bank.js';
import { script } from '../src/guide.js';
import { UP } from '../src/cube.js';
const read = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), { cases } = readPage(read('../../../guides/bandaged-5x5/index.html'));
let bad = 0;
const seen = new Set();
const solves = s => { const up = c => c.look().filter(t => UP.includes(t)).length; return s.place.colour === 'green' && s.sequence.length === s.turn.length && up(s.after) > up(s.cube); };      // cases 9 and 11 only prepare
// the orange outline stays on one tile through the moves: it lies on a long tile before and after each of them, and at the end of a green case it is up
const follows = steps => steps.filter(s => s.tile).every((s, i, l) => s.cube.look().includes(s.tile) && s.after.look().includes(s.marks[0].place) && (l[i + 1] && s.at + 1 < s.sequence.length ? l[i + 1].tile === s.marks[0].place : UP.includes(s.marks[0].place) || !solves(s)));
for (const c of JSON.parse(read('../cubes.json'))) {
  const cube = ready(c), steps = script(cube, cases, 'quick'), a = about(cube, cases), done = !!steps[steps.length - 1].done;
  const used = steps.filter(s => s.sequence).map(s => { const k = cases.find(x => x.number === s.place.number); return s.place.number + (k.pictures[1].moves === s.sequence.join(' ') ? 'm' : ''); });
  used.forEach(u => seen.add(u));
  const orange = follows(steps) && follows(script(cube, cases, 'learn')), ok = done && orange && used.join(' ') === c.needs;
  bad += !ok;
  console.log(ok ? 'ok ' : 'NOT', c.name, '|', a.down, 'down |', a.colours.map(x => x.colour + ' ' + x.cases.join(' ')).join(', '), ok ? '' : `| ${orange ? '' : 'the outline LEAVES the tile, '}${done ? 'solved' : 'NOT SOLVED'}, now ${used.join(' ')}, build/bank.py says ${c.needs}`);
}
const all = cases.flatMap(c => [c.number + '', c.number + 'm']), missing = all.filter(x => !seen.has(x));
if (cases.some(c => !seen.has(c.number + '') && !seen.has(c.number + 'm'))) bad++;
console.log('not used by any:', missing.join(' ') || 'none', '(m = the mirror)');
process.exit(bad ? 1 : 0);
