// Why is a set read wrong, or why does it ask? For every set of photo_rules.py that isn't right: what the true cube costs beside the one that was found. Is the true one cheaper: the search missed it; dearer: the measure is wrong.
//   node tools/2x2x3/photo_truth.mjs FILE.jsonl ...      ALL=1: for every set
import fs from 'node:fs'; import * as A from '../../apps/2x2x3/src/assemble.js'; import { CELLS, Cube } from '../../apps/2x2x3/src/cube.js';
const FACES = ['U', 'D', 'F', 'R', 'B', 'L'], ids = f => CELLS.filter(c => c[0] === f);
for (const s of process.argv.slice(2).flatMap(f => fs.readFileSync(f, 'utf8').trim().split('\n').map(l => JSON.parse(l)))) {
  if (!s.faces) { console.log(s.id, 'a face is not found:', s.error); continue; }
  if (s.kind.filter(k => k === 'small').length !== 2) { console.log(s.id, 'not two small faces'); continue; }
  const faces = s.faces.map((q, i) => ({ cols: s.kind[i] === 'lies' ? 3 : 2, squares: q, glare: s.glare?.[i] })), r = A.assemble(faces), t = A.oneName(s.truth), how = r.error || !r.solvable ? 'asked' : r.cubes.some(c => A.oneName(c.colours) === t) ? 'right' : 'WRONG';
  if (how === 'right' && !process.env.ALL) continue;
  const small = faces.map(A.isSmall), all = A.readings(faces, 99), best = all.map((x, i) => { const y = A.truthIn(x.d, small, s.truth); return { i, cost: x.cost, bend: y.bend, wrong: y.read.filter((c, k) => c !== x.by[k]).length, worth: x.cost + 3 * y.bend }; }).sort((a, b) => a.worth - b.worth)[0];
  const cands = all.slice(0, 4).map(x => { const y = A.together(x.d, small, 40); return y && `${Math.round(x.cost)}+${y.bend.toFixed(1)}${y.solvable ? '' : ' odd'}`; });
  console.log(s.id, s.light, how, '| true: reading', best.i, 'of', all.length, 'light', Math.round(best.cost), 'bend', best.bend.toFixed(1), 'squares read otherwise', best.wrong, '| found:', cands.join(', '));
}
