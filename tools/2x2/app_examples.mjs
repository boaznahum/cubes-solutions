// Which ready cube of the app shows which case of the guide, and where: for the links under the guide's pictures (#219). From tools/beginner-3x3/app_examples.mjs.
//   node tools/2x2/app_examples.mjs          every part of every ready cube, with the cases that it uses, in their order
//   node tools/2x2/app_examples.mjs TEXT     only the lines with TEXT, for example "white F"
// WAY=advanced before it: the same for Advanced (&way=advanced in the address).
// The address is what stands first in the line: apps/2x2/#ready=c08&step=1.2
import fs from 'node:fs';
import { ready } from '../../apps/2x2/src/bank.js'; import { STAGES } from '../../apps/2x2/src/guide.js'; import { pageOf } from '../../apps/2x2/src/link.js'; import { readPage } from '../../apps/2x2/src/page.js'; import { first, made } from '../../apps/2x2/src/way.js';
const way = process.env.WAY || 'beginner', file = f => fs.readFileSync(new URL('../../' + f, import.meta.url), 'utf8'), { cases } = readPage(file('guides/2x2/index.html'));
for (const c of JSON.parse(file('apps/2x2/cubes.json'))) {
  const steps = made([first(ready(c).colours, way)], cases, 'bank');
  for (const n of ['1', '2', '3']) for (let k = 1, i; (i = pageOf(steps, `${n}.${k}`)) >= 0; k++) {
    const next = pageOf(steps, `${n}.${k + 1}`), end = next > i ? next : steps.findIndex((s, j) => j > i && STAGES[s.stage]?.[0] !== +n), part = steps.slice(i, end < 0 ? undefined : end);
    const line = `#ready=${c.id}&step=${n}.${k}   ${part.filter(s => s.turn.length || s.name).map(s => `${s.name || s.title}: ${s.turn.join(' ')}`).join(' | ')}`;
    if (!process.argv[2] || line.includes(process.argv[2])) console.log(line);
  }
}
