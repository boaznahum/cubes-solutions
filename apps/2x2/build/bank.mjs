// Makes the ready cubes: from only the last step to a hard whole cube. Together, in the two ways, they need every case of the guide.   node build/bank.mjs [check]
import fs from 'node:fs';
import { Cube, SOLVED } from '../src/cube.js';
import { script } from '../src/guide.js';
import { packed, ready } from '../src/bank.js';
import { CASES, scramble } from '../test/solve.mjs';
const id = c => [c.case, c.at, c.shows].filter(Boolean).join(' '), used = steps => new Set(steps.filter(s => s.rule).map(s => id(s.rule))), turns = steps => steps.flatMap(s => s.turn).filter(m => !/[xyz]/.test(m)).length, plain = (cube, way = 'beginner') => script(cube, CASES, way);
const file = new URL('../cubes.json', import.meta.url);
if (process.argv[2] !== 'check') {
  const many = Array.from({ length: 900 }, (_, k) => plain(new Cube(SOLVED).turn(scramble(k + 1))));
  /** How many corners of the first layer fit already when it begins. */
  const row = steps => { const t = steps.flatMap(s => s.acts.map(a => a.say || '')).join(' '); return /these three/.test(t) ? 3 : /these two, because/.test(t) ? 2 : 1; };
  /** `first`: the case is there at once, no turn before it (Boaz, 2026-12-27: an example of two swapped corners). The cubes as they are when this step begins, yellow on top already; the shortest first. */
  const at = stage => many.map(s => s.find(x => x.stage === stage && x.intro)).filter(s => s && s.wait).map(s => s.after).map(c => [c, plain(c)]).sort((a, b) => turns(a[1]) - turns(b[1]));
  /** The cases of Step 2, one after the other. */
  const played = x => x[1].filter((s, i, l) => /^places/.test(s.rule?.case) && !(s.at > 0) && !/^[2-9] of/.test(s.sum || '')).map(s => s.rule.case).join(' '), fits = (c, at) => c.piece('U' + at).replace('Y', '') === c.piece('D' + at).replace('W', ''), across = c => fits(c, 'FR') === fits(c, 'BL') && fits(c, 'FL') === fits(c, 'BR');
  const twist = at('twist'), places = at('places'), whole = many.map(s => [s[0].cube, s]).sort((a, b) => turns(a[1]) - turns(b[1])), size = x => used(x[1]).size, first = c => x => x[1].find(s => s.sum || s.turn.some(m => !/[xyz]/.test(m)))?.rule?.case === c, middle = l => l[Math.floor(l.length / 2)];
  const pick = [['Turn the last corners', twist.find(x => turns(x[1]) > 16)], ['Turn all four corners', twist.filter(x => size(x) === 2).pop()], ['Three corners go round, once', middle(places.filter(x => first('places')(x) && played(x) === 'places'))], ['Three corners go round, twice', middle(places.filter(x => first('places')(x) && played(x) === 'places places'))],
    ['Parity: two swapped corners, side by side', middle(places.filter(x => first('places-parity')(x) && played(x) === 'places-parity'))], ['Parity: two swapped corners, across', middle(places.filter(x => first('places-parity')(x) && across(x[0]) && /parity places places$/.test(played(x))))],
    ['Three corners fit already', middle(whole.filter(x => row(x[1]) === 3 && /parity/.test(played(x))))], ['A whole cube', middle(whole.filter(x => row(x[1]) === 1))], ['A hard cube', whole.filter(x => row(x[1]) === 1 && size(x) === 7).slice(0, -20).pop()], ['The hardest cube', whole[whole.length - 1]]];
  fs.writeFileSync(file, JSON.stringify(pick.map(([name, [cube]], i) => ({ id: 'c' + String(i + 1).padStart(2, '0'), name, colours: packed(cube) })), null, 1) + '\n');
}
const list = JSON.parse(fs.readFileSync(file)).map(c => [c.name, plain(ready(c)), plain(ready(c), 'advanced')]), seen = new Set(list.flatMap(([, ...both]) => both.flatMap(s => [...used(s)]))), miss = CASES.map(id).filter(c => !seen.has(c)), bad = list.filter(([, ...both]) => both.some(s => !s[s.length - 1].after.solved()));
for (const [name, s, fast] of list) console.log(`${name}: from "${s.find(x => x.turn.length).stage}", ${turns(s)} turns, ${used(s).size} cases; advanced ${turns(fast)} turns`);
console.log(`${list.length} cubes, ${seen.size} of ${CASES.length} cases used, not used: ${miss.join(' | ') || 'none'}${bad.length ? ', NOT SOLVED: ' + bad.map(b => b[0]) : ''}`);
process.exit(miss.length || bad.length ? 1 : 0);
