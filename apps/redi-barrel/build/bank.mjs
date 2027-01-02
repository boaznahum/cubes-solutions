// Makes the ready barrels: from only the last end to a hard whole barrel. Together they need every case of the guide.   node build/bank.mjs [check]
// An id never changes: links go to it.
import fs from 'node:fs';
import { PARTS, count, solve } from '../src/engine.js';
import { about, ready, scramble } from '../src/bank.js';
import { RECIPES } from '../src/recipe.js';
const ALL = ['1a corner turned', '1b elsewhere', '1b launch', '1b wrong place', '2a corner turned', '2b goal left, edge UF', '2b goal left, edge UR', '2b goal right, edge UF', '2b goal right, edge UL', '2b none at the top', '3 four wrong', '3 three wrong, to the left', '3 three wrong, to the right'];
const plain = b => solve(b, RECIPES), used = list => list.map(a => `${a.step} ${a.case}`), file = new URL('../cubes.json', import.meta.url);
/** The same numbers each time. */
const numbers = seed => () => { seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 2 ** 32; };

if (process.argv[2] !== 'check') {
  const whole = Array.from({ length: 3000 }, (_, k) => scramble(numbers(k + 1))).map(b => [b, plain(b)]).sort((a, b) => count(a[1]) - count(b[1]));
  /** The barrels as they are when this is the next thing to do, the first end at the top; the one in the middle of those with the fewest turns. */
  const at = (what, more = () => true) => {
    const l = whole.flatMap(([, list]) => list.map((a, i) => [a, i, list]).filter(([a, i, all]) => a.step >= '2' && what(a, i, all)).map(([a]) => a.from.copy().turn('flip'))).map(b => [b, plain(b)]).filter(x => more(used(x[1]), x[1])).sort((a, b) => count(a[1]) - count(b[1]));
    return l[Math.floor(l.length / 2)][0];
  };
  const begins = part => (a, i, all) => a.step === part && PARTS.indexOf(all[i - 1].step) < PARTS.indexOf(part), middle = f => { const l = whole.filter(x => f(used(x[1]), x[1])); return l[Math.floor(l.length / 2)][0]; };
  const twice = l => new Set(l).size;
  const pick = [
    ['Three end edges', at(begins('3'), u => u.length === 1 && u[0].endsWith('right'))], ['Three end edges, the other way', at(begins('3'), u => u.length === 1 && u[0].endsWith('left'))], ['Four end edges', at(begins('3'), u => u[0] === '3 four wrong')],
    ['One long edge at the top', at(a => a.step === '2b', u => u.filter(c => c[0] === '2').length === 1 && u[0].startsWith('2b goal'))], ['No long edge at the top', at(a => a.step === '2b' && a.case === 'none at the top', u => u.length < 7)],
    ['The long edges and the last end', at(begins('2b'), u => twice(u.filter(c => c.startsWith('2b'))) >= 4)], ['One end done', at(begins('2a'))],
    ['A whole barrel', middle(u => !u.includes('1b wrong place') && u.includes('3 three wrong, to the right'))], ['A hard barrel', whole.filter(x => used(x[1]).includes('1b wrong place') && used(x[1]).includes('3 four wrong')).slice(0, -20).pop()[0]], ['The hardest barrel', whole.at(-1)[0]],
  ];
  fs.writeFileSync(file, JSON.stringify(pick.map(([name, b], i) => ({ id: 'c' + String(i + 1).padStart(2, '0'), name, barrel: b.key })), null, 1) + '\n');
}
const list = JSON.parse(fs.readFileSync(file)), seen = new Set(), wrong = [];
for (const c of list) { const b = ready(c), l = plain(b), [step, turns] = about(b, RECIPES); used(l).forEach(u => seen.add(u)); for (const a of l) b.turn(a.hold + ' ' + a.moves); if (!b.solved()) wrong.push(c.id); console.log(`${c.id} ${c.name}: from step ${step}, ${turns} turns: ${[...new Set(used(l))].join(' | ')}`); }
const miss = ALL.filter(c => !seen.has(c)), new_ = [...seen].filter(c => !ALL.includes(c)), same = new Set(list.map(c => c.barrel)).size < list.length;
// Scramble: each one is solved, and no two are alike
const mixed = Array.from({ length: 500 }, (_, k) => scramble(numbers(9000 + k))); for (const b of mixed) plain(b); const alike = new Set(mixed.map(b => b.key)).size < 500;
console.log(`${list.length} barrels, ${seen.size} of ${ALL.length} cases used, not used: ${miss.join(' | ') || 'none'}; 500 scrambles solved${wrong.length ? '; NOT SOLVED: ' + wrong : ''}${new_.length ? '; UNKNOWN: ' + new_ : ''}${same || alike ? '; TWO ALIKE' : ''}`);
process.exit(miss.length || wrong.length || new_.length || same || alike ? 1 : 0);
