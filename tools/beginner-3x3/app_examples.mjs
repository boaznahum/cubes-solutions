// Which ready cube of the app shows which case of the guide, and where: for the links under the guide's pictures (#219).
//   node tools/beginner-3x3/app_examples.mjs          every part of every ready cube (Beginner), with the cases that it uses, in their order
//   node tools/beginner-3x3/app_examples.mjs TEXT     only the lines with TEXT, for example "cross-in FR white F"
// WAY=advanced before it: the same for Advanced (&way=advanced in the address), where the yellow cross has the page's own L and dot.
// The address is what stands first in the line: apps/beginner-3x3/#ready=c06&step=1.2
import fs from 'node:fs';
import { ready } from '../../apps/beginner-3x3/src/bank.js'; import { pageOf } from '../../apps/beginner-3x3/src/link.js'; import { readPage } from '../../apps/beginner-3x3/src/page.js'; import { simple } from '../../apps/beginner-3x3/src/simple.js'; import { first, made } from '../../apps/beginner-3x3/src/way.js';
const way = process.env.WAY || 'beginner', file = f => fs.readFileSync(new URL('../../' + f, import.meta.url), 'utf8'), { cases } = readPage(file('guides/beginner-3x3/index.html'));
const named = r => [r.case, r.at, r.shows, r.to && '-> ' + r.to, r.top !== undefined && `top [${r.top}]`].filter(Boolean).join(' ');
for (const c of JSON.parse(file('apps/beginner-3x3/cubes.json'))) {
  const steps = made([first(ready(c).colours, way)], { beginner: simple(cases), advanced: cases }, 'bank');
  for (const n of ['1', '2', '3', '4a', '4b', '5', '6']) for (let k = 1, i; (i = pageOf(steps, `${n}.${k}`)) >= 0; k++) {
    const next = pageOf(steps, `${n}.${k + 1}`), end = next > i ? next : steps.findIndex((s, j) => j > i && s.stage !== steps[i].stage), part = steps.slice(i, end < 0 ? undefined : end);
    const line = `#ready=${c.id}&step=${n}.${k}   ${part.filter((s, j, all) => s.rule && s.rule !== all[j - 1]?.rule).map(s => named(s.rule)).join(', ') || '-'}   (${part.map(s => s.turn).flat().join(' ')})`;
    if (!process.argv[2] || line.includes(process.argv[2])) console.log(line);
  }
}
