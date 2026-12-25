// What does the 3x3 app tell the reader to do? For rules.py, which judges it. Nothing is judged here.
//   echo '["R U F2", ...]' | node ask_app.mjs ROOT      ROOT: a checkout that has apps/beginner-3x3 and the guide's page
// In: scrambles, on the solved cube with yellow on top and blue in front. Out: for each cube and way {way, holding, steps: [{stage, turn}]}.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const root = path.resolve(process.argv[2]), load = name => import(pathToFileURL(path.join(root, 'apps/beginner-3x3/src', name)).href);
const { Cube, SOLVED } = await load('cube.js'), { held, holding, script } = await load('guide.js'), { readPage } = await load('page.js'), { simple } = await load('simple.js');
const { cases } = readPage(fs.readFileSync(path.join(root, 'guides/beginner-3x3/index.html'), 'utf8')), WAYS = { beginner: simple(cases), advanced: cases };
// since 2026-12-25 the app holds the cube by the colour it starts from (src/colours.js); before that always by white
const startOf = fs.existsSync(path.join(root, 'apps/beginner-3x3/src/colours.js')) ? (await load('colours.js')).startOf : () => 'W';
console.log(JSON.stringify(JSON.parse(fs.readFileSync(0, 'utf8')).map(scramble => Object.entries(WAYS).map(([way, rules]) => {
  const cube = new Cube(SOLVED).turn(scramble), base = startOf(cube, way);
  return { way, holding: holding(cube, base), steps: script(held(cube, base), rules, way).map(s => ({ stage: s.stage, turn: s.turn })) };
}))));
