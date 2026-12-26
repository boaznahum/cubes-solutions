// A whole solve of one cube in both modes, as JSON: every turn and every sentence.
//   node test/solve.mjs "R U F2 D' ..."     the cube after these turns of a solved one (yellow on top, green in front)
//   node test/solve.mjs 7                    random cube number 7        node test/solve.mjs - < squares.json     {"U11": "W", ...}, 54 squares
// {start, beginner, advanced}: start = the squares; each mode = {from: the start colour (Advanced: what is done already), hold, moves, crossTurns, steps, breaks}: hold = the whole-cube turns before the
// first step (white to the top), moves = all turns after them, breaks = what is against the three rules (test/rules.mjs), [] if nothing;
// steps = [{stage, title, waits, acts}], acts in order: {say} or {say, turn}: the sentence comes first, then the turn. waits: the page waits for Next.
import fs from 'node:fs';
import { Cube, SOLVED } from '../src/cube.js';
import { held, holding, script } from '../src/guide.js';
import { startOf } from '../src/colours.js';
import { readPage } from '../src/page.js';
import { simple } from '../src/simple.js';
import { broken } from './rules.mjs';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/beginner-3x3/index.html', import.meta.url), 'utf8')), arg = process.argv[2] || '1';
let seed = +arg * 7919; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
const cube = arg === '-' ? new Cube(JSON.parse(fs.readFileSync(0, 'utf8'))) : new Cube(SOLVED).turn(/^\d+$/.test(arg) ? Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' ') : arg);
const out = { start: cube.colours };
for (const [way, rules] of [['beginner', simple(cases)], ['advanced', cases]]) {
  const base = startOf(cube, way), steps = script(held(cube, base), rules, way);
  out[way] = { from: base, hold: holding(cube, base).split(' ').filter(Boolean), moves: steps.flatMap(s => s.turn), solved: steps[steps.length - 1].after.solved(), crossTurns: steps.filter(s => s.stage === 'cross').flatMap(s => s.turn).filter(m => !/^[xyz]/.test(m)).length, breaks: broken(steps),
    steps: steps.map(s => ({ stage: s.stage, title: s.title, waits: s.wait, acts: s.acts.filter(a => !a.rest || a.say).map(a => (a.move ? { say: a.say, turn: a.move } : { say: a.say || a })) })) };
}
console.log(JSON.stringify(out, null, 1));
