// "I'm lost": every look that is offered is really on the way, and from each of them the rest of the turns leads to the end.   node test/lost.mjs
import fs from 'node:fs';
import { readPage } from '../src/page.js';
import { history, script } from '../src/guide.js';
import { Cube, UP } from '../src/cube.js';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/bandaged-5x5/index.html', import.meta.url), 'utf8'));
const x = JSON.parse(fs.readFileSync(new URL('../example.json', import.meta.url))), same = (a, b) => JSON.stringify([a.colours, a.tiles]) === JSON.stringify([b.colours, b.tiles]);
let bad = 0, n = 0;
for (const way of ['learn', 'quick']) {
  const steps = script(new Cube(x.colours, x.tiles), cases, way);
  for (let at = 0; at < steps.length; at++) {
    const past = history(steps, at);
    if (!same(past[0].cube, steps[at].after) || !same(past[past.length - 1].cube, steps[0].cube)) bad++;
    past.forEach((p, i) => { if (i && same(p.cube, past[i - 1].cube)) bad++; });
  }
  for (const { step, done, cube } of history(steps, steps.length - 1)) {
    n++;
    const rest = [...steps[step].turn.slice(done), ...steps.slice(step + 1).flatMap(s => s.turn)];
    if (UP.some(t => !cube.copy().turn(rest.join(' ')).look().includes(t))) bad++;
  }
}
console.log(`${n} places to go on from, ${bad} wrong`);
process.exit(bad ? 1 : 0);
