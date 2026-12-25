// What does the 3x3 app tell the reader to do? For rules.py, which judges it. Nothing is judged here.
//   echo '["R U F2", ...]' | node ask_app.mjs ROOT      ROOT: a checkout that has apps/beginner-3x3 and the guide's page
// In: scrambles, on the solved cube with yellow on top and blue in front. Out: for each cube and way {way, holding, steps: [{stage, turn, says}]}.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const root = path.resolve(process.argv[2]), load = name => import(pathToFileURL(path.join(root, 'apps/beginner-3x3/src', name)).href);
const { Cube, SOLVED } = await load('cube.js'), { held, holding, script } = await load('guide.js'), { readPage } = await load('page.js'), { simple } = await load('simple.js');
const { cases } = readPage(fs.readFileSync(path.join(root, 'guides/beginner-3x3/index.html'), 'utf8')), WAYS = { beginner: simple(cases), advanced: cases };
console.log(JSON.stringify(JSON.parse(fs.readFileSync(0, 'utf8')).map(scramble => Object.entries(WAYS).map(([way, rules]) => {
  const cube = new Cube(SOLVED).turn(scramble);
  return { way, holding: holding(cube), steps: script(held(cube), rules, way).map(s => ({ stage: s.stage, turn: s.turn, says: s.acts.map(a => a.say || a).filter(t => typeof t === 'string') })) };
}))));
