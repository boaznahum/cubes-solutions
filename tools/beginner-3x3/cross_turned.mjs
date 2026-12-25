// The white cross is right, but its whole layer is turned: how many turns does the 3x3 app need? (One is enough: turn the top.)
// Run, from the repository's root:   node tools/beginner-3x3/cross_turned.mjs [ROOT]
// ROOT: a checkout that has apps/beginner-3x3 and guides/beginner-3x3 (this repository if left out).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = path.resolve(process.argv[2] || fileURLToPath(new URL('../..', import.meta.url))), src = path.join(root, 'apps/beginner-3x3/src');
if (!fs.existsSync(src)) { console.error(`no app in ${root}: give the root of a checkout that has apps/beginner-3x3`); process.exit(2); }
const load = name => import(pathToFileURL(path.join(src, name)).href);
const { Cube, SOLVED } = await load('cube.js'), { held, script } = await load('guide.js'), { readPage } = await load('page.js'), { simple } = await load('simple.js');
const { cases } = readPage(fs.readFileSync(path.join(root, 'guides/beginner-3x3/index.html'), 'utf8'));
// White is down in SOLVED. R U R' U' spoils a corner and keeps the cross; then the white layer is turned.
for (const turn of ['D', 'D2', "D'"]) {
  const steps = script(held(new Cube(SOLVED).turn(`R U R' U' ${turn}`)), simple(cases), 'beginner').filter(s => s.stage === 'cross'), moves = steps.flatMap(s => s.turn);
  console.log(`white layer turned by ${turn}: ${moves.length} turns in step 1: ${moves.join(' ')}`);
}
