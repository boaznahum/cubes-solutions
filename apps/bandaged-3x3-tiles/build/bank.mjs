// Makes cubes.json, the ready cubes: one for each case of the method, the easiest first, then whole scrambles. node build/bank.mjs
import { writeFileSync } from 'node:fs';
import { random, SOLVED } from '../test/_solved.mjs';
import { CELLS } from '../src/cube.js';
import { LAYER, TO_ORANGE, TO_WHITE, engine } from '../src/engine.js';
import { scramble } from '../src/scramble.js';
const E = engine(SOLVED()), text = c => CELLS.map(id => c.colours[id]).join(''), seen = new Map([[text(SOLVED()), SOLVED()]]);
for (const c of seen.values()) for (const s of Object.values(LAYER)) { const d = c.copy().turn(`${TO_ORANGE} ${s} ${TO_WHITE}`); if (!seen.has(text(d))) seen.set(text(d), d); }      // all 2,520 exchanges
const view = c => { const parts = E.solve(c); return { c, parts, turns: parts.flatMap(p => p.moves).length }; }, all = [...seen.values()].map(view).sort((a, b) => a.turns - b.turns), bank = [], add = (c, more) => bank.push({ id: more.kind || `${more.pair.split('-').map(w => w[0]).join('')}-${more.from.toLowerCase()}`, ...more, colours: text(c) });      // id: for the links from the guide (src/link.js): it never changes
if (all.length !== 2520) throw new Error('not all exchanges');
const story = x => x.parts.find(p => p.pair), pairs = [...new Set(all.flatMap(x => x.parts.filter(p => p.pair).map(p => p.pair)))];
// each corner, from each place where it can lie when its turn comes: the one with the fewest turns
const cases = [['top', 'white-green-orange'], ['bottom', 'white-green-red'], ['bottom', 'yellow-blue-red'], ['bottom', 'white-blue-red'], ['bottom', 'yellow-green-red']]; if (cases.some(([, p]) => !pairs.includes(p))) throw new Error('a corner is missing');
for (const [step, pair] of cases) { const from = new Set(); for (const x of all) { const p = story(x); if (p?.pair === pair && !from.has(p.from)) { from.add(p.from); add(x.c, { step, pair, from: p.from }); } } }
// step 1: scrambled cubes
const rnd = random(8), easy = [];
while (easy.length < 400) { const { cube } = scramble(SOLVED(), rnd, 24); easy.push({ ...view(cube), cube }); }
easy.sort((a, b) => a.turns - b.turns); const one = (kind, good) => add(easy.find(good).cube, { step: 'shape', kind }), shape = (x, f) => x.parts.some(p => p.stage === 'shape' && f(p));
one('last', x => x.parts[1].sub === '1.4'); one('free', x => shape(x, p => p.kind === 'free')); one('blue', x => shape(x, p => p.kind === 'picture' && p.sub === '1.2')); one('orange', x => shape(x, p => p.kind === 'picture' && p.sub === '1.3')); one('middle', x => x === easy[200]); one('long', x => x === easy[399]);
writeFileSync(new URL('../cubes.json', import.meta.url), '[\n' + bank.map(b => ' ' + JSON.stringify(b)).join(',\n') + '\n]\n'); console.log(bank.length, 'cubes');
