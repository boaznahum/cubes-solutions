// The 3x3 steps are those of the 3x3 app: the copied files are still the same, and both apps say the same turns.   node test/like3.mjs [N]
// 1. engine3.js, page3.js, simple3.js and the referee (referee3.py) against apps/beginner-3x3, letter by letter.
// 2. N cubes mixed with outer turns only: centres and pairs are whole, no special case can come up. The 4x4 must be solved with the very turns that the 3x3 app's own engine says.
import fs from 'node:fs';
import { Cube, SOLVED } from '../src/cube.js';
import { rulesOf } from '../src/simple.js';
import { met, solve } from '../src/solve.js';
import { Cube as Cube3, SOLVED as SOLVED3 } from '../../beginner-3x3/src/cube.js';
import { next as next3, STEPS as STEPS3 } from '../../beginner-3x3/src/engine.js';
import { simple as simple3 } from '../../beginner-3x3/src/simple.js';
import { pages } from './pages.mjs';
const read = name => fs.readFileSync(new URL(name, import.meta.url), 'utf8'), bad = [];
for (const [here, there] of [['engine3', 'engine'], ['page3', 'page'], ['simple3', 'simple']]) if (read(`../src/${here}.js`).replace(/^.*\n/, '') !== read(`../../beginner-3x3/src/${there}.js`)) bad.push(`src/${here}.js is no longer the 3x3 app's ${there}.js: look at what changed there, and take it over`);
const part = text => text.slice(text.indexOf('P, U, D = M.pos'), text.includes('def simple_rules') ? text.indexOf('def simple_rules') : undefined).trim();
if (part(read('referee3.py')) !== part(read('../../beginner-3x3/test/stress.py'))) bad.push("test/referee3.py is no longer the 3x3 app's referee (test/stress.py)");
const all = pages(), count = +(process.argv[2] || 300);
let seed = 4242; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
for (let i = 0; i < count; i++) for (const way of ['beginner', 'advanced']) {
  const mix = Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' '), steps = solve(new Cube(SOLVED).turn(mix), rulesOf(all, way));
  const mine = steps.flatMap(s => [...s.before, ...s.moves, ...s.after]).join(' '), { A, B } = met(steps);
  const small = new Cube3(SOLVED3).turn(mix), rules = way === 'beginner' ? simple3(all.cases3) : all.cases3, theirs = [];
  small.turn('x2'); theirs.push('x2');
  for (const step of STEPS3) for (let hit, piece = null; (hit = next3(step, rules, (a, f) => small.see(a, f), piece)).do !== 'done'; piece = hit.piece || null) { const m = [...(hit.before || []), ...hit.moves, ...(hit.after || [])]; theirs.push(...m); small.turn(m.join(' ')); }
  if (A || B || mine !== theirs.join(' ')) { bad.push(`${way}, ${mix}\n  4x4: ${mine}\n  3x3: ${theirs.join(' ')}`); if (bad.length > 3) break; }
}
console.log(bad.length ? bad.slice(0, 4).join('\n') : `the copies are the same, and ${count} cubes in both ways get the very turns of the 3x3 app`);
process.exit(bad.length ? 1 : 0);
