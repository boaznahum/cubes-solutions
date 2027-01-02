// The guiding against the engine: the turns of its steps are those of solve(), turn for turn, and the cube is solved at the end; every text has a Hebrew one; every move is in the list "Moves"; what is outlined is there.
//   node test/guide.mjs [how many mixed cubes]
import fs from 'node:fs';
import { ready } from '../src/bank.js';
import { CELLS } from '../src/cube.js';
import { PARTS, STAGES, part, script } from '../src/guide.js';
import { MOVES } from '../src/moves.js';
import { mixed, after } from '../src/scramble.js';
import { rulesOf, WAYS } from '../src/simple.js';
import { solve } from '../src/solve.js';
import { T, page } from '../src/text.js';
import { needed } from '../src/view.js';
import { change, first, made } from '../src/way.js';
import { pages } from './pages.mjs';
const all = pages(), bad = new Set(), used = new Set(), texts = new Set(), list = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url), 'utf8'));
let s = 7; const random = () => (s = (s * 1103515245 + 12345) % 2147483648) / 2147483648;
const cubes = [...list.map(ready), ...Array.from({ length: +process.argv[2] || 60 }, () => after(mixed(40, random)))], rules = Object.fromEntries(WAYS.map(w => [w, rulesOf(all, w)]));
let n = 0, again = 0;
for (const [k, cube] of cubes.entries()) for (const way of WAYS) {
  const steps = script(cube, rules[way], way), name = `cube ${k}, ${way}`, turns = steps.flatMap(s => s.turn).join(' '), want = solve(cube.copy(), rules[way]).flatMap(s => [...s.before, ...s.moves, ...s.after]).join(' ');
  n += steps.length; again += steps.filter(s => s.again).length;
  if (turns !== want) bad.add(`${name}: other turns than the engine`);
  const end = steps[steps.length - 1]; if (!end.done || !end.after.solved()) bad.add(`${name}: not solved at the end`);
  if (steps.length !== needed(steps).length) bad.add(`${name}: a page without its faces`);
  steps.forEach((s, i) => {
    s.turn.forEach(m => used.add(m.replace(/['2]$/, '')));
    for (const t of [s.title, s.name, ...s.acts.map(a => (typeof a === 'string' ? a : a.say))]) if (t) texts.add(t);
    for (const m of [s.before, s.marks, ...s.acts.filter(a => a.marks).map(a => a.marks)].flat()) if (!(m.ids ? m.ids.length && m.ids.every(id => CELLS.includes(id)) : /^[UDFBRL]{2,3}$/.test(m.at))) bad.add(`${name}, page ${i}: an outline of nothing: ${JSON.stringify(m)}`);
    if (STAGES[s.stage] && !(part(s.stage) < PARTS)) bad.add(`${s.stage}: no part of the bar`);
    for (const a of s.acts) for (const r of a.arrows || []) if (!r.length || r.includes(undefined)) bad.add(`${name}, page ${i}: an arrow from nowhere: ${JSON.stringify(r)}`);
  });
  // the other way in the middle: the turns still lead to the solved cube
  if (k < 20) for (const at of [3, Math.floor(steps.length / 3), Math.floor(steps.length * .8)]) {
    const parts = [first(cube.colours, way)], s = steps[at], to = change(parts, rules, 'bank', at, s.cube.copy(), way === 'beginner' ? 'advanced' : 'beginner'), now = made(to.parts, rules, 'bank'), c = cube.copy().turn(now.flatMap(s => s.turn).join(' '));
    if (!c.solved() || !now[now.length - 1].done) bad.add(`${name}: the way changed at page ${at}: not solved`);
  }
}
page.lang = 'he'; for (const t of texts) if (!/^[A-Za-z0-9' ]+$/.test(t) || t.length > 12 && !/^([UDFBRLudfbrlxyz]w?['2]?( |$))+$/.test(t)) { if (T(t) === t || /[A-Za-z]{4}/.test(T(t))) bad.add(`no Hebrew: ${t}`); }
for (const m of used) if (!MOVES.includes(m)) bad.add(`${m} is not in the list of moves`); for (const m of MOVES) if (!used.has(m)) bad.add(`${m} is in the list of moves, but no step uses it`);
console.log(bad.size ? [...bad].join('\n') : `${cubes.length} cubes in both ways, ${n} pages, ${again} times back to an earlier step; ${texts.size} texts, each in Hebrew too`);
process.exit(bad.size ? 1 : 0);
