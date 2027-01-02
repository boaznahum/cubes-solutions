// Makes the ready cubes (cubes.json), or checks them.   node build/bank.mjs        node build/bank.mjs check
// Each is a moment on the way of a mixed cube. `meets`: what comes up, B as [in Beginner, in Advanced]; only for this check and for the list, the engine never gets it.
// Without A both ways meet the same. With A always the opposite: when two corners must be swapped after the short sequence, they needn't after the long one, and the
// other way round (2,000 cubes, also with tools/4x4/solve_test.py; test/stress.py checks it on every cube). So no name promises "only A" or "both".
import fs from 'node:fs';
import { Cube, SOLVED } from '../src/cube.js';
import { packed, ready } from '../src/bank.js';
import { mixed } from '../src/scramble.js';
import { rulesOf, WAYS } from '../src/simple.js';
import { met, solve, turns } from '../src/solve.js';
import { pages } from '../test/pages.mjs';
const all = pages(), FILE = new URL('../cubes.json', import.meta.url), rules = Object.fromEntries(WAYS.map(w => [w, rulesOf(all, w)]));
const row = steps => steps.flatMap(s => [...s.before, ...s.moves, ...s.after]);
/** What comes up on this cube in both ways: the first step with something to do, A (how many pairs up), B (the two right corners: side by side or diagonal), the turns */
function look(cube) {
  const [b, a] = WAYS.map(w => { const c = cube.copy(), steps = solve(c, rules[w]); if (!c.solved()) throw new Error('not solved'); const swap = steps.find(s => s.name === 'corner-swap'), first = steps.find(s => s.name !== 'hold'), m = met(steps);
    return { first: first && first.step, open: first && first.hit.open, done: first && first.hit.colour, A: m.up, B: swap ? ({ 'UFR UBL': 'diagonal', 'UBR UFL': 'diagonal' }[swap.hit.right.join(' ')] || 'beside') : '', turns: turns(row(steps)) }; });
  return { ...a, turns: [b.turns, a.turns], same: a.A === b.A, both: [!!b.B, !!a.B], B: a.B === b.B ? a.B : a.B && b.B ? 'either' : a.B || b.B };
}
const last = x => x.first === 'up', short = x => x.turns[1], A = (n, b) => x => last(x) && x.A === n && x.both[0] === b;      // b: B too, in Beginner (and then not in Advanced)
// id (never changes), name, where on the way it is taken, what it must meet, which one of those: the smallest of this
const WANTED = [
  ['d01', 'One pair is flipped, one faces up', 'up', A(1, false), short], ['d02', 'One pair is flipped, three face up', 'up', A(3, false), short],
  ['d03', 'Two corners to swap, side by side', 'up', x => last(x) && !x.A && x.B === 'beside', short], ['d04', 'Two corners to swap, diagonal', 'up', x => last(x) && !x.A && x.B === 'diagonal', short],
  ['d05', 'One pair is flipped, another cube', 'up', A(3, true), short], ['d06', 'The last layer, no special case', 'up', x => last(x) && !x.A && !x.B, x => -x.turns[1]],
  ['d07', 'Like a 3x3', 'cross', x => x.first === 'cross' && !x.A && !x.B, x => Math.abs(x.turns[1] - 130)], ['d08', 'The last two pairs', 'two', x => x.first === 'pairs' && x.open === 2, x => Math.abs(x.turns[1] - 150)],
  ['d09', 'Three centres are done', 'red', x => x.first === 'centres' && x.done === 'R', x => Math.abs(x.turns[1] - 330)],
  ['d10', 'A whole cube', 'start', x => x.first === 'centres' && !x.A && !x.B, x => Math.abs(x.turns[1] - 355)], ['d11', 'A hard cube', 'start', x => x.first === 'centres' && x.A && x.B, x => -x.turns[0]],
];
function check(list) {
  const bad = [];
  if (list.map(c => c.id).join() !== WANTED.map(w => w[0]).join()) bad.push('not the cubes of this list');
  for (const c of list) { const x = look(ready(c)), w = WANTED.find(y => y[0] === c.id); if (!x.same || !w[3](x) || c.meets.A !== x.A || c.meets.B.join() !== x.both.join() || c.turns.join() !== x.turns.join()) bad.push(`${c.id} ${c.name}: ${JSON.stringify(x)}`); }
  console.log(bad.length ? bad.join('\n') : `${list.length} ready cubes, each is solved in both ways and meets what its name says`);
  return bad.length ? 1 : 0;
}
if (process.argv[2] !== 'check') {
  let seed = 11; const random = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) / 32768; };
  const best = {};
  for (let i = 0; i < 400; i++) {
    const start = new Cube(SOLVED).turn('z2').turn(mixed(40, random).join(' ')), c = start.copy(), at = { start };
    // the moments: look at the cube before each step of the long way
    const steps = solve(c.copy(), rules.advanced), at2 = (name, k) => { if (k >= 0 && !at[name]) at[name] = start.copy().turn(row(steps.slice(0, k)).join(' ')); };
    at2('up', steps.findIndex(s => ['up', 'sides', 'places', 'twist'].includes(s.step))); at2('cross', steps.findIndex(s => s.step === 'cross')); at2('two', steps.findIndex(s => s.step === 'pairs' && s.hit.open === 2)); at2('red', steps.findIndex(s => s.step === 'centres' && s.hit.colour === 'R'));
    for (const k of Object.keys(at)) at[k] = [at[k], look(at[k])];
    for (const [id, name, where, ok, cost] of WANTED) { const [cube, x] = at[where] || []; if (cube && x.same && ok(x) && (!best[id] || cost(x) < best[id].cost)) best[id] = { cost: cost(x), cube, x, name }; }
  }
  const list = WANTED.map(([id, name]) => { if (!best[id]) throw new Error('not found: ' + name); const { cube, x } = best[id]; return { id, name, meets: { A: x.A, B: x.both }, turns: x.turns, colours: packed(cube) }; });
  fs.writeFileSync(FILE, JSON.stringify(list, null, 1) + '\n');
}
const list = JSON.parse(fs.readFileSync(FILE, 'utf8'));
for (const c of list) console.log(c.id, c.name.padEnd(36), `A ${c.meets.A || '-'}  B ${c.meets.B.map(b => (b ? 'yes' : '-')).join(' / ')}  turns ${c.turns.join(' / ')}`);
process.exit(check(list));
