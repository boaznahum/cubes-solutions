// Makes the ready cubes: from only the last step to a hard whole cube. Together, in the two ways, they need every case of the guide.   node build/bank.mjs [check]
import fs from 'node:fs';
import { Cube, SOLVED } from '../src/cube.js';
import { script } from '../src/guide.js';
import { packed, ready } from '../src/bank.js';
import { TRIED } from '../src/lesson.js';
import { CASES, scramble } from '../test/solve.mjs';
const used = steps => steps.filter(s => s.rule).map(s => s.rule.case), turns = steps => steps.flatMap(s => s.turn).filter(m => !/[yz]/.test(m)).length, plain = (cube, way = 'beginner') => script(cube, CASES, way);
const file = new URL('../cubes.json', import.meta.url);
if (process.argv[2] !== 'check') {
  const many = Array.from({ length: 1500 }, (_, k) => plain(new Cube(SOLVED).turn(scramble(k + 1))));
  /** The cubes as they are when this step begins, white on top, so that the guide's first count is four; the shortest first. */
  const at = stage => many.map(s => s.find(x => x.stage === stage && x.intro)).filter(s => s && s.turn.length + s.wait).map(s => (s.cube.see('UFR', 'U') === 'W' ? s.cube : s.cube.copy().turn('z2'))).map(c => [c, plain(c)]).sort((a, b) => turns(a[1]) - turns(b[1]));
  const middle = at('middle'), last = at('last'), whole = many.map(s => [s[0].cube, s]).filter(x => x[1][0].stage === 'start').sort((a, b) => turns(a[1]) - turns(b[1])), half = l => l[Math.floor(l.length / 2)], from = (l, ...cases) => half(l.filter(x => cases.every((c, i) => used(x[1])[i] === c))), size = x => new Set(used(x[1])).size;
  const pick = [['Two middle pieces, side by side', from(middle, '3 two side')], ['Two middle pieces, across', from(middle, '3 two across')], ['One middle piece fits', from(middle, '3 one')], ['No middle piece fits', from(middle, '3 none')],
    ['One pair', from(last, '2 one pair')], ['No pair', from(last, '2 no pair')], ['Two whites on top', half(whole.filter(x => used(x[1])[0] === '1 across/side'))], ['A whole cube', half(whole.filter(x => used(x[1])[0] === '1 side/across' && used(x[1]).includes('2 no pair') && used(x[1]).includes('3 one')))],
    ['A hard cube', whole.filter(x => used(x[1])[0] === '1 across/across' && size(x) > 5).slice(0, -20).pop()], ['The hardest cube', whole.filter(x => used(x[1])[0] === '1 over').pop()]];
  fs.writeFileSync(file, JSON.stringify(pick.map(([name, [cube]], i) => ({ id: 'c' + String(i + 1).padStart(2, '0'), name, colours: packed(cube) })), null, 1) + '\n');
}
const all = JSON.parse(fs.readFileSync(file)), list = all.map(c => [c.name, plain(ready(c)), plain(ready(c), 'advanced')]), seen = new Set(list.flatMap(([, ...both]) => both.flatMap(used))), miss = CASES.map(c => c.case).filter(c => !seen.has(c)), bad = list.filter(([, ...both]) => both.some(s => !s[s.length - 1].after.solved()));
for (const [name, s, fast] of list) console.log(`${name}: from "${s.find(x => x.turn.length).stage}", ${turns(s)} turns, ${s.length} pages, ${[...new Set(used(s))].join(' | ')}; advanced ${turns(fast)} turns`);
const tried = all.find(c => c.id === TRIED.id).colours === TRIED.colours; if (!tried) console.log(`lesson.js has another ${TRIED.id}: ${all.find(c => c.id === TRIED.id).colours}`);
console.log(`${list.length} cubes, ${seen.size} of ${CASES.length} cases used, not used: ${miss.join(' | ') || 'none'}${bad.length ? ', NOT SOLVED: ' + bad.map(b => b[0]) : ''}`);
process.exit(miss.length || bad.length || !tried ? 1 : 0);
