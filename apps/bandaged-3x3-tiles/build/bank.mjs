// Makes cubes.json, the ready cubes: one for each case of the method, the easiest first, then whole scrambles. node build/bank.mjs
import { writeFileSync } from 'node:fs';
import { random, SOLVED } from '../test/_solved.mjs';
import { CELLS } from '../src/cube.js';
import { CIRCLES, engine, TO_GATE, TO_WAIT } from '../src/engine.js';
import { scramble } from '../src/scramble.js';
const E = engine(SOLVED()), text = c => CELLS.map(id => c.colours[id]).join(''), seen = new Map([[text(SOLVED()), SOLVED()]]);
for (const c of seen.values()) for (const s of Object.values(CIRCLES)) { const d = c.copy().turn(s); if (!seen.has(text(d))) seen.set(text(d), d); }      // all 2,520 exchanges
const all = [...seen.values()].map(c => { const parts = E.solve(c); return { c, parts, turns: parts.flatMap(p => p.moves).length }; }).sort((a, b) => a.turns - b.turns), bank = [], add = (c, more) => bank.push({ ...more, colours: text(c) });
const has = (x, stage, kind, from) => x.parts.find(p => p.stage === stage && p.kind !== 'done') && x.parts.find(p => p.stage === stage && p.kind === kind && p.from === from && (p.nr || 1) === 1), before = (x, stages) => x.parts.every(p => p.kind === 'done' || !stages.includes(p.stage));
for (const circle of ['last', 'last back']) add(all.find(x => before(x, ['white-green', 'yellow']) && x.parts.some(p => p.circle === circle)).c, { step: 'last' });
for (const [step, earlier] of [['yellow', ['white-green']], ['white-green', []]]) {
  add(all.find(x => before(x, earlier) && x.parts.some(p => p.stage === step && p.kind === 'home') && !x.parts.some(p => p.stage === step && ['wait', 'gate'].includes(p.kind))).c, { step, kind: 'home' });
  for (const [kind, cases] of [['gate', TO_GATE], ['wait', TO_WAIT]]) for (const from of Object.keys(cases[step])) { const x = all.find(x => before(x, earlier) && has(x, step, kind, from)); if (x) add(x.c, { step, kind, from }); else console.log('never comes:', step, kind, from); }
}
const rnd = random(31), easy = []; while (easy.length < 400) { const { cube } = scramble(SOLVED(), rnd, 24), parts = E.solve(cube); easy.push({ cube, parts, n: parts.filter(p => p.stage === 'shape').length, turns: parts.flatMap(p => p.moves).length }); }
easy.sort((a, b) => a.turns - b.turns); add(easy[0].cube, { step: 'shape' }); add(easy.find(x => x.parts.some(p => p.kind === 'leave')).cube, { step: 'shape', kind: 'leave' }); add(easy[200].cube, { step: 'shape', kind: 'middle' }); add(easy[399].cube, { step: 'shape', kind: 'long' });
writeFileSync(new URL('../cubes.json', import.meta.url), '[\n' + bank.map(b => ' ' + JSON.stringify(b)).join(',\n') + '\n]\n'); console.log(bank.length, 'cubes');
