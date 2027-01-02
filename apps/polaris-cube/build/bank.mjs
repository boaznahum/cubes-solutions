// Makes the ready cubes, closed as a scrambled cube is: first the ones that go through all three steps, then from Step 2, then only Step 3; each group from easy to hard, but "All three steps", with every kind of leaf, is the very first. Together they need every case of the steps that the app has.   node build/bank.mjs [check | add]      add: only the star cubes whose name isn't there yet; all others stay as they are
import fs from 'node:fs';
import { step, solved } from '../src/cube.js';
import { mix } from '../src/live.js';
import { packed } from '../src/pack.js';
import { about, ready } from '../src/bank.js';
import { CLOSE, OPEN, way } from '../src/way.js';
const FILE = new URL('../cubes.json', import.meta.url), WANTED = ['first 2', 'first 3', 'left', 'there', 'right-down', 'right-up', 'star first', 'star first-opposite', 'star second', 'star none', 'star last', 'store', 'away', 'round'];      // first: how many corners are in a row from the start
const ALL = 'All three steps'; let seed = 7; const random = () => (seed = seed * 16807 % 2147483647) / 2147483647;
const STARS = ['star first', 'star first-opposite', 'star second', 'star none', 'star last'], runs = c => c.filter(x => STARS.includes(x)).length;      // runs: how many for the stars
const cases = cube => way(cube).filter(x => x.step !== 'start' && x.step !== 'end').map(x => (x.step === 'stars' ? 'star ' : '') + x.answer.case + (x.step === 'corners' && x.answer.case === 'first' ? ` ${x.answer.ready + 1}` : '')), seen = new Set();
if (process.argv[2] !== 'check') {
  const list = process.argv[2] === 'add' ? [] : [['One corner is missing', c => c.includes('first 3') && c.includes('right-down') && runs(c) === 1], ['One corner, the other way', c => c.includes('first 3') && c.includes('right-up') && runs(c) === 2], ['Two corners are missing', c => c.includes('first 2') && c.includes('right-down') && c.includes('right-up') && runs(c) === 2], ['Another mixed cube', c => c.includes('first 2') && c.filter(x => x === 'right-down').length + c.filter(x => x === 'right-up').length === 2 && runs(c) > 2]].map(([name, good]) => {
    for (;;) { let c = [OPEN, ...mix(30, random)].reduce((c, s) => step(c, s).next, solved()); c = step(c, CLOSE).next; if (good(cases(c))) return { name, cube: packed(c) }; }
  });
  // only the stars: whole runs of the guide's algorithm from the solved cube, so the corners are at home
  const HOLD = ['UF', 'FD', 'UR', 'RF', 'LF', 'UL', 'UB'], RUN = ["URF'", 'ULF', 'URF', "ULF'"].map(what => ({ kind: 'turn', what })), run = c => [{ kind: 'hold', what: HOLD[Math.floor(random() * 7)] }, ...RUN, { kind: 'hold', what: 'UB' }, ...RUN].reduce((c, m) => step(c, m).next, c);
  const LIST = [['The star moves once', 1, c => runs(c) === 1], ['The star moves twice', 3, c => runs(c) === 2 && c.includes('star second')], ['The star moves four times', 5, c => runs(c) === 4 && c.includes('star first')], ['Two opposite stars are in place', 4, c => c.find(x => STARS.includes(x)) === 'star none'], ['White is opposite its home', 5, c => c.includes('star first-opposite')]], star = ([name, n, good]) => { for (;;) { let c = step(solved(), OPEN).next; for (let i = 0; i < n; i++) c = run(c); c = step(c, CLOSE).next; if (good(cases(c))) return { name, cube: packed(c) }; } };
  if (process.argv[2] === 'add') { const old = JSON.parse(fs.readFileSync(FILE, 'utf8')); let last = Math.max(...old.map(c => +c.id.slice(1))); for (const l of LIST) if (!old.some(c => c.name === l[0])) old.splice(1 + old.findLastIndex(c => LIST.some(x => x[0] === c.name)), 0, { id: `p${String(++last).padStart(2, '0')}`, ...star(l) }); fs.writeFileSync(FILE, JSON.stringify(old, null, 1) + '\n'); console.log('added what was missing'); process.exit(0); }
  LIST.forEach(l => list.push(star(l)));
  // only leaves: a mixed cube solved by the guide's steps up to the last few answers of Step 3
  const rest = (n, good) => { for (;;) { const l = way([OPEN, ...mix(30, random)].reduce((c, s) => step(c, s).next, solved())).filter(x => x.step === 'leaves'), last = l.slice(-n); if (l.length > n && good(last.map(x => x.answer.case))) return packed(step(last[0].before, CLOSE).next); } };
  list.push({ name: 'The last three leaves', cube: rest(1, c => c.join() === 'round') }, { name: 'The last few leaves', cube: rest(3, c => c.includes('away') && !c.includes('round')) }, { name: 'Only the leaves', cube: rest(8, c => c.every(x => x === 'store')) });
  // the first of the list: all three steps, Right down and Right up, two runs for the stars, and every way to bring a leaf home
  for (;;) { let c = [OPEN, ...mix(30, random)].reduce((c, s) => step(c, s).next, solved()); c = step(c, CLOSE).next; const l = cases(c); if (['first 2', 'right-down', 'right-up', 'star last', 'store', 'away', 'round'].every(x => l.includes(x)) && runs(l) === 2) { list.push({ name: ALL, cube: packed(c) }); break; } }
  const turns = l => +about(ready(l)).match(/(\d+) turn/)[1], from = l => +about(ready(l)).match(/\d/)[0]; list.sort((a, b) => (b.name === ALL) - (a.name === ALL) || from(a) - from(b) || turns(a) - turns(b));
  // links have the ids (src/link.js): the same cube keeps its id, another cube gets a new one, never an old one (test/link.mjs)
  const old = JSON.parse(fs.readFileSync(FILE, 'utf8')); let last = Math.max(0, ...old.map(c => +c.id.slice(1)));
  fs.writeFileSync(FILE, JSON.stringify([...list.map(c => ({ id: old.find(o => o.cube === c.cube && !o.example)?.id || `p${String(++last).padStart(2, '0')}`, ...c })), ...old.filter(o => o.example)], null, 1) + '\n');      // example: the guide's own puzzles, for its links (#220); not in the list
}
for (const c of JSON.parse(fs.readFileSync(FILE, 'utf8'))) cases(ready(c)).forEach(x => seen.add(x));
const miss = WANTED.filter(c => !seen.has(c)); console.log(`${WANTED.length - miss.length} of ${WANTED.length} cases used${miss.length ? ', not: ' + miss : ''}`); process.exit(miss.length ? 1 : 0);
