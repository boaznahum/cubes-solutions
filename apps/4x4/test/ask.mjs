// The solution for other programs: many cubes in one call.   node test/ask.mjs [FOLDER with spoiled pages] < cubes
// In: one line for a cube, {"scramble": "R u' Fw2 ...", "way": "beginner" | "advanced"}; or {"squares": {"F11": "B", ...}, "way"}. Scrambled from the solved cube, yellow on top and blue in front.
// Out: one line for a cube, {way, steps: [{step, name, before, moves, after}], turns, A, up, B, solved}; or {way, error, steps}. To play a step: before, moves, after.
//   step: centres pairs cross corners middle up sides places twist. name: the mark of the case in the page (data-case), or hold (the whole cube), set (an outer layer),
//   about: what the engine saw (the colour, the piece, where it is ...), for stress.py.   again (back to the step "to"). moves: as written on the page. before, after: what brings the pieces to their places for it, and the whole cube back.
import fs from 'node:fs';
import { Cube, SOLVED } from '../src/cube.js';
import { rulesOf } from '../src/simple.js';
import { met, solve, turns } from '../src/solve.js';
import { pages } from './pages.mjs';
const all = pages(process.argv[2]), rules = { beginner: rulesOf(all, 'beginner'), advanced: rulesOf(all, 'advanced') };
const about = ({ rule, moves, before, after, ...more }) => ({ ...more, rule: rule && Object.fromEntries(['at', 'shows', 'to', 'top'].filter(k => k in rule).map(k => [k, rule[k]])) });
for (const line of fs.readFileSync(0, 'utf8').split('\n').filter(l => l.trim())) {
  const { scramble, squares, way } = JSON.parse(line), cube = squares ? new Cube(squares) : new Cube(SOLVED).turn(scramble);
  let out;
  try {
    const steps = solve(cube, rules[way]), row = steps.flatMap(s => [...s.before, ...s.moves, ...s.after]);
    out = { way, turns: turns(row), ...met(steps), solved: cube.solved(), steps: steps.map(({ hit, ...s }) => ({ ...s, ...(hit ? { about: about(hit) } : {}) })) };
  } catch (e) { out = { way, error: e.message, steps: [] }; }
  fs.writeSync(1, JSON.stringify(out) + '\n');
}
