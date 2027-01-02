// Which ready cube of the app shows which case of the guide, and where: for the links under the guide's pictures (#219). As tools/2x2/app_examples.mjs.
//   node tools/bandaged-5x5/app_examples.mjs          every part of every ready cube, with its case and its turns
//   node tools/bandaged-5x5/app_examples.mjs TEXT     only the lines with TEXT, for example "s2-standing-R"
// WAY=advanced before it: the same for Advanced (&way=advanced in the address).
// What stands first in the line is the address: apps/bandaged-5x5-step2/#ready=c23&step=2.1
import fs from 'node:fs';
import { ready } from '../../apps/bandaged-5x5-step2/src/bank.js'; import { script } from '../../apps/bandaged-5x5-step2/src/guide.js'; import { pageOf } from '../../apps/bandaged-5x5-step2/src/link.js'; import { readLater, readPage } from '../../apps/bandaged-5x5-step2/src/page.js';
const file = f => fs.readFileSync(new URL('../../' + f, import.meta.url), 'utf8'), html = file('guides/bandaged-5x5/index.html');
const { cases } = readPage(html), later = readLater(html, JSON.parse(file('guides/bandaged-5x5/algs.json')), file('guides/beginner-3x3/index.html')), bank = JSON.parse(file('apps/bandaged-5x5-step2/cubes.json'));
/** The pages of this ready cube; way: 'advanced', as &way=advanced in the address, or Step by step. */
export const pages = (c, way) => script(ready(c), cases, way === 'advanced' ? 'quick' : 'learn', 'bank', later);
export const STEPS = ['1.cross', '1.corners', '2', '3', '4', '5.middle', '5.cross', '5.sides', '5.places', '5.twist', '6a', '6b', '6c'];
/** The pages of part `step` (a part with its number: 2.1, 5.middle.2): from its first page to the next part's. */
export function part(steps, step) {
  const at = pageOf(steps, step); if (at < 0) return [];
  const m = /^(.*)\.(\d+)$/.exec(step), next = pageOf(steps, `${m[1]}.${+m[2] + 1}`), stage = steps[at].place?.stage;
  const end = next > at ? next : steps.findIndex((s, i) => i > at && (s.opens || s.ends || s.place?.stage !== stage)); return steps.slice(at, end < 0 ? undefined : end);
}
if (process.argv[1] === new URL(import.meta.url).pathname) for (const c of bank) { const steps = pages(c, process.env.WAY);
  for (const n of STEPS) for (let k = 1; pageOf(steps, `${n}.${k}`) >= 0; k++) { const its = part(steps, `${n}.${k}`), ids = [...new Set(its.map(s => s.place?.number ? `case ${s.place.number}` : s.place?.id).filter(Boolean))];
    const line = `#ready=${c.id}&step=${n}.${k}   ${ids.join(' ')}   ${its.map(s => s.title).find(t => /^(A dot|An L|A line)$/.test(t)) || ''}   ${its.flatMap(s => s.turn || []).join(' ')}`; if (!process.argv[2] || line.includes(process.argv[2])) console.log(line); } }
