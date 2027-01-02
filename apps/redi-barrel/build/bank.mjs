// Makes the ready barrels: from only the last layer to a hard whole barrel. Together they need every case of the guide.   node build/bank.mjs [check]
// An id never changes, and keeps its barrel: links go to it.
import fs from 'node:fs';
import { PARTS, count, solve } from '../src/engine.js';
import { about, ready, scramble } from '../src/bank.js';
import { RECIPES } from '../src/recipe.js';
const ALL = ['1a corner turned', '1b front left', '1b front right', '1b lower down', '1b wrong place', '2a corner turned', '2b front left to front right', '2b front right to front left', '2b opposite', '2b top front to front left', '2b top front to front right', '2b top left to front right, twice', '2b top right to front left, twice', '3 four wrong', '3 still four wrong', '3 three wrong, to the left', '3 three wrong, to the right', '3 two swapped, neighbours', '3 two swapped, opposite'];
const plain = b => solve(b, RECIPES), used = list => list.map(a => `${a.step} ${a.case}`), file = new URL('../cubes.json', import.meta.url);
/** The same numbers each time. */
const numbers = seed => () => { seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 2 ** 32; };

if (process.argv[2] !== 'check') {
  const whole = Array.from({ length: 3000 }, (_, k) => scramble(numbers(k + 1))).map(b => [b, plain(b)]).sort((a, b) => count(a[1]) - count(b[1]));
  /** The barrels as they are when this is the next thing to do, the first layer at the top; the one in the middle of those with the fewest turns. */
  const at = (what, more = () => true) => {
    const l = whole.flatMap(([, list]) => list.map((a, i) => [a, i, list]).filter(([a, i, all]) => a.step >= '2' && what(a, i, all)).map(([a]) => a.from.copy().turn('flip'))).map(b => [b, plain(b)]).filter(x => more(used(x[1]), x[1])).sort((a, b) => count(a[1]) - count(b[1]));
    return l[Math.floor(l.length / 2)][0];
  };
  const begins = part => (a, i, all) => a.step === part && PARTS.indexOf(all[i - 1].step) < PARTS.indexOf(part), hard = ['1b wrong place', '2b front left to front right', '3 still four wrong'], was = JSON.parse(fs.readFileSync(file));
  /** A barrel that is there keeps its id and stays as it is; only one that is missing is made. */
  const pick = [
    ['c01', 'Three edges are wrong'], ['c02', 'Three edges, the other way'], ['c03', 'Four edges are wrong'], ['c11', 'Two edges are swapped', () => at(begins('3'), u => u[0] === '3 two swapped, opposite')], ['c04', 'One middle edge at the top'], ['c05', 'No middle edge at the top'],
    ['c06', 'The middle edges and the last layer'], ['c07', 'The first layer is done'], ['c08', 'A whole barrel'], ['c10', 'Another whole barrel'], ['c09', 'A hard barrel'], ['c12', 'The hardest barrel', () => whole.filter(x => hard.every(c => used(x[1]).includes(c))).pop()[0]],
  ];
  fs.writeFileSync(file, JSON.stringify(pick.map(([id, name, make]) => ({ id, name, barrel: was.find(c => c.id === id)?.barrel || make().key })), null, 1) + '\n');
}
const list = JSON.parse(fs.readFileSync(file)), seen = new Set(), wrong = [];
for (const c of list) { const b = ready(c), l = plain(b), [step, turns] = about(b, RECIPES); used(l).forEach(u => seen.add(u)); for (const a of l) b.turn(a.hold + ' ' + a.moves); if (!b.solved()) wrong.push(c.id); console.log(`${c.id} ${c.name}: from step ${step}, ${turns} turns: ${[...new Set(used(l))].join(' | ')}`); }
const miss = ALL.filter(c => !seen.has(c)), new_ = [...seen].filter(c => !ALL.includes(c)), same = new Set(list.map(c => c.barrel)).size < list.length;
// Scramble: each one is solved, and no two are alike
const mixed = Array.from({ length: 500 }, (_, k) => scramble(numbers(9000 + k))); for (const b of mixed) plain(b); const alike = new Set(mixed.map(b => b.key)).size < 500;
console.log(`${list.length} barrels, ${seen.size} of ${ALL.length} cases used, not used: ${miss.join(' | ') || 'none'}; 500 scrambles solved${wrong.length ? '; NOT SOLVED: ' + wrong : ''}${new_.length ? '; UNKNOWN: ' + new_ : ''}${same || alike ? '; TWO ALIKE' : ''}`);
process.exit(miss.length || wrong.length || new_.length || same || alike ? 1 : 0);
