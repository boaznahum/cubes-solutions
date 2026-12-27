// Makes the ready cubes, from easy to hard, closed as a scrambled cube is. Together they need every case of the steps that the app has.   node build/bank.mjs [check]
import fs from 'node:fs';
import { step, solved } from '../src/cube.js';
import { mix } from '../src/live.js';
import { packed } from '../src/pack.js';
import { ready } from '../src/bank.js';
import { CLOSE, OPEN, way } from '../src/way.js';
const FILE = new URL('../cubes.json', import.meta.url), WANTED = ['first 2', 'first 3', 'left', 'there', 'right-down', 'right-up'];      // first: how many corners are in a row from the start
let seed = 7; const random = () => (seed = seed * 16807 % 2147483647) / 2147483647;
const cases = cube => way(cube).filter(x => x.step === 'corners').map(x => x.answer.case + (x.answer.case === 'first' ? ` ${x.answer.ready + 1}` : '')), seen = new Set();
if (process.argv[2] !== 'check') {
  const list = [['One corner is missing', c => c.includes('first 3') && c.includes('right-down')], ['One corner, the other way', c => c.includes('first 3') && c.includes('right-up')], ['Two corners are missing', c => c.includes('first 2') && c.includes('right-down') && c.includes('right-up')], ['Another mixed cube', c => c.includes('first 2') && c.filter(x => x === 'right-down').length + c.filter(x => x === 'right-up').length === 2]].map(([name, good]) => {
    for (;;) { let c = [OPEN, ...mix(30, random)].reduce((c, s) => step(c, s).next, solved()); c = step(c, CLOSE).next; if (good(cases(c))) return { name, cube: packed(c) }; }
  });
  fs.writeFileSync(FILE, JSON.stringify(list, null, 1) + '\n');
}
for (const c of JSON.parse(fs.readFileSync(FILE, 'utf8'))) cases(ready(c)).forEach(x => seen.add(x));
const miss = WANTED.filter(c => !seen.has(c)); console.log(`${WANTED.length - miss.length} of ${WANTED.length} cases of Step 1 used${miss.length ? ', not: ' + miss : ''}`); process.exit(miss.length ? 1 : 0);
