// The app's solution (apps/2x2/src/engine.js) on EVERY 2x2, not on random ones (#172). Two halves, as in guides/2x2/model.py:
// Step 1 looks only at the four white corners: 8*7*6*5 places x 3^4 twists = 136,080, every way to hold the cube counted.
// Steps 2 and 3 begin with the first layer done: 24 orders x 27 twists x 4 ways to hold it = 2,592. Together: all 3,674,160 positions, in all 24 holds, for a beginner and in the advanced way.
// What is checked here is written anew, not taken from the app's own test.
// Run from the repository root:  node tools/2x2/qa/all_positions.mjs [APP_ROOT]           (APP_ROOT: another copy of the repository)
//                                node tools/2x2/qa/all_positions.mjs [APP_ROOT] walk      a random walk for all_positions.py, which compares it with model.py
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const args = process.argv.slice(2), walk = args.at(-1) === 'walk' && args.pop(), root = path.resolve(args[0] || '.');
const load = f => import(pathToFileURL(path.join(root, 'apps/2x2/src', f)));
const { Cube, SOLVED, square } = await load('cube.js'), { next } = await load('engine.js'), { readPage } = await load('page.js');
const { cases } = readPage(fs.readFileSync(path.join(root, 'guides/2x2/index.html'), 'utf8'));

const TURN = ['URF', 'UFL', 'ULB', 'UBR', 'DFR', 'DLF', 'DBL', 'DRB'];                                          // each corner clockwise, U or D first
const NAME = ['UFR', 'UFL', 'UBL', 'UBR', 'DFR', 'DFL', 'DBL', 'DBR'], home = { U: 'Y', D: 'W', F: 'B', B: 'G', R: 'R', L: 'O' };
const put = (c, at, piece, twist) => { for (let i = 0; i < 3; i++) c[square(NAME[at], TURN[at][i])] = home[TURN[piece][(i + twist) % 3]]; };
const orders = (n, k) => (k ? orders(n, k - 1).flatMap(o => [...Array(n).keys()].filter(x => !o.includes(x)).map(x => [...o, x])) : [[]]);
const twists = n => [...Array(3 ** n).keys()].map(t => Array.from({ length: n }, (_, i) => Math.floor(t / 3 ** i) % 3));

if (walk) {
  const c = new Cube(SOLVED), out = []; let a = 1;
  for (let i = 0; i < 2000; i++) { a = (a * 48271) % 2147483647; const m = 'UDFBRLxyz'[a % 9] + ['', "'", '2'][Math.floor(a / 9) % 3]; c.turn(m); out.push([m, NAME.map(p => [...p].map(f => c.see(p, f)).join('')).join(' ')]); }
  fs.writeFileSync(1, JSON.stringify(out)); process.exit();
}

const stats = {}, bad = [];
function play(cube, step, way) {
  let mine = null, turns = 0, before = '';
  for (let n = 0; n < 60; n++) {
    const hit = next(step, cases, (p, f) => cube.see(p, f), mine, way); mine = hit.mine || null;
    if (hit.do === 'done') return turns;
    if (hit.do === 'none' || !hit.moves.length) throw new Error(`${step}: ${hit.do}, no moves`);
    if (step === 'twist' && hit.moves.some(m => /[xyz]/.test(m))) throw new Error('the whole cube turned in Step 3');
    if (step === 'places' && hit.do === 'set' && hit.moves.join() !== 'U') throw new Error('2b: not one U at a time');
    if (hit.do === 'set' && before === 'set' && step !== 'places') throw new Error(step + ': a layer was turned to the wrong place');
    before = hit.do; cube.turn(hit.moves.join(' ')); turns += hit.moves.filter(m => !/[xyz]/.test(m)).length;
    if (hit.rule) stats[hit.rule.case + ' ' + (hit.rule.shows || '')] = (stats[hit.rule.case + ' ' + (hit.rule.shows || '')] || 0) + 1;
  }
  throw new Error(step + ': in a circle');
}
const row = (c, k, face) => new Set(NAME.filter(p => p[0] === k && p.includes(face)).map(p => c.see(p, face))).size === 1;
const layer = (c, k, colour) => NAME.filter(p => p[0] === k).every(p => c.see(p, k) === colour) && [...'FRBL'].every(f => row(c, k, f));
const summary = (what, l) => console.log(`${what}: ${l.length} ways, turns ${(l.reduce((a, b) => a + b, 0) / l.length).toFixed(1)} on average, ${l.reduce((a, b) => Math.max(a, b))} at most`);
const attempt = (who, f) => { try { return f(); } catch (e) { bad.push(who + ': ' + e.message); return 0; } };

for (const way of ['beginner', 'advanced']) {
for (const k in stats) delete stats[k];
console.log('== ' + way);
const one = [];
for (const o of orders(8, 4)) {
  const free = [...Array(8).keys()].filter(x => !o.includes(x));
  for (const t of twists(4)) {
    const colours = {}; o.forEach((at, i) => put(colours, at, 4 + i, t[i])); free.forEach((at, i) => put(colours, at, i, 0));   // the corners without white: anywhere
    one.push(attempt(`${way}, step 1, ${o} ${t}`, () => { const c = new Cube(colours), n = play(c, 'first', way) + play(c, 'next', way); if (!layer(c, 'U', 'W')) throw new Error('the first layer is not done'); return n; }));
  }
}
summary('Step 1', one);
const two = [];
for (const o of orders(4, 4)) for (const t of twists(3)) for (const y of ['', 'y', 'y2', "y'"]) {
  const colours = {}, last = (3 - (t[0] + t[1] + t[2]) % 3) % 3;
  for (let k = 4; k < 8; k++) put(colours, k, k, 0);
  o.forEach((piece, at) => put(colours, at, piece, [...t, last][at]));
  two.push(attempt(`${way}, steps 2 and 3, ${o} ${t} ${y}`, () => {
    const c = new Cube(colours).turn(`${y} x2`), n = play(c, 'places', way); if (!layer(c, 'D', 'W')) throw new Error('the first layer is broken after Step 2');
    const m = play(c, 'twist', way); if (!c.solved()) throw new Error('not solved'); return n + m;
  }));
}
summary('Steps 2 and 3', two);
console.log('cases played:', stats);
}
console.log(bad.length ? `FAILED ${bad.length}: ${bad.slice(0, 5).join(' | ')}` : 'every position solved');
process.exit(bad.length ? 1 : 0);
