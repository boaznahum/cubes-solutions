// "I'm lost": every look that is offered is really on the way, and from each of them the rest of the turns leads to the end.   node test/lost.mjs
import fs from 'node:fs';
import { readLater, readPage } from '../src/page.js';
import { history, script } from '../src/guide.js';
import { UP } from '../src/cube.js';
import { solved5 } from '../src/guide5.js';
import { ready } from '../src/bank.js';
const read = f => fs.readFileSync(new URL('../../../guides/bandaged-5x5/' + f, import.meta.url), 'utf8'), { cases } = readPage(read('index.html')), later = readLater(read('index.html'), JSON.parse(read('algs.json')), read('../beginner-3x3/index.html'));
const all = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))).map(ready), same = (a, b) => JSON.stringify([a.colours, a.tiles]) === JSON.stringify([b.colours, b.tiles]);
let bad = 0, n = 0;
for (const cube of all) for (const way of ['learn', 'quick']) {
  const steps = script(cube, cases, way, 'bank', later);
  for (let at = 0; at < steps.length; at += at < 20 || at > steps.length - 20 ? 1 : 7) {      // (all of them would take two minutes)
    const past = history(steps, at);
    if (!same(past[0].cube, steps[at].after) || !same(past[past.length - 1].cube, steps[0].cube)) bad++;
    past.forEach((p, i) => { if (i && same(p.cube, past[i - 1].cube)) bad++; });
  }
  for (const [k, { step, done, cube: c }] of history(steps, steps.length - 1).entries()) {
    if (k > 40 && k % 6) continue;
    n++;
    const rest = [...steps[step].turn.slice(done), ...steps.slice(step + 1).flatMap(s => s.turn)];
    const last = c.copy().turn(rest.join(' '));
    if (UP.some(t => !last.copy().turn('z2').look().includes(t)) || !same(last, steps[steps.length - 1].after) || Object.keys(last.colours).some(id => id[0] === 'D' && last.colours[id] !== 'Y') || !solved5(last)) bad++;
  }
}
console.log(`${n} places to go on from, ${bad} wrong`);
process.exit(bad ? 1 : 0);
