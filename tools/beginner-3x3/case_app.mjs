// What does the 3x3 app do with one cube, step by step?
//   python3 ROOT/apps/beginner-3x3/test/photos.py six photos > read.json
//   node tools/beginner-3x3/case_app.mjs read.json [ROOT]        ROOT: a checkout that has apps/beginner-3x3 (this repository if left out)
// The last line is the whole solution of the beginner mode: case_cubesolve.py takes it, to solve the same cube with Boaz's own solver.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = path.resolve(process.argv[3] || fileURLToPath(new URL('../..', import.meta.url))), load = name => import(pathToFileURL(path.join(root, 'apps/beginner-3x3/src', name)).href);
const { Cube } = await load('cube.js'), { held, holding, script } = await load('guide.js'), { readPage } = await load('page.js'), { simple } = await load('simple.js');
const { cases } = readPage(fs.readFileSync(path.join(root, 'guides/beginner-3x3/index.html'), 'utf8')), text = fs.readFileSync(process.argv[2], 'utf8'), read = JSON.parse(text.slice(text.indexOf('{')));
if (read.cubes?.length !== 1) { console.error('the photos do not give one cube'); process.exit(1); }
const cube = new Cube(read.cubes[0]), turns = moves => moves.filter(m => !/^[xyz]/.test(m)).length;
for (const f of 'UFRBLD') console.log(f, [1, 2, 3].map(r => [1, 2, 3].map(c => read.cubes[0][f + r + c]).join('')).join(' '));
let all;
for (const [way, rules] of [['advanced', cases], ['beginner', simple(cases)]]) {
  const steps = script(held(cube), rules, way), moves = steps.flatMap(s => s.turn);
  if (!steps[steps.length - 1].after.solved()) throw new Error('not solved');
  console.log(`\n${way}: ${turns(moves)} turns, and ${moves.length - turns(moves)} times the whole cube`);
  for (const stage of [...new Set(steps.map(s => s.stage))]) { const m = steps.filter(s => s.stage === stage).flatMap(s => s.turn); if (m.length) console.log(`  ${stage} (${turns(m)}): ${m.join(' ')}`); }
  all = [holding(cube), ...moves].filter(Boolean).join(' ');
}
console.log('\n' + all);
