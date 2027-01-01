// Step 3, the first four corners and the last four: is each sentence said when its four begin, once, in both ways, and is it true at that moment? And does every page of a leaf say its part?
//   node test/fours.mjs [HOW_MANY mixed cubes, 150]
import fs from 'node:fs';
import { CORNERS, nameOf, solved, step } from '../src/cube.js';
import { mix } from '../src/live.js';
import { ready } from '../src/bank.js';
import { look, rightLeaves } from '../src/see.js';
import { OPEN, way } from '../src/way.js';
import { script } from '../src/script.js';
import { SAY } from '../src/say.js';
let seed = 7; const random = () => (seed = seed * 16807 % 2147483647) / 2147483647, N = +process.argv[2] || 150, n = {}, add = k => { n[k] = (n[k] || 0) + 1; }, A = SAY.leaf, say = a => a.say || a;
const cubes = [...JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url), 'utf8')).map(ready), ...Array.from({ length: N }, (_, i) => [OPEN, ...mix(3 + i % 30, random)].reduce((c, m) => step(c, m).next, solved()))];
let bad = 0; const wrong = t => { add(`WRONG: ${t}`); bad++; };
for (const c of cubes) {
  const hits = way(c).filter(x => x.step === 'leaves' && x.answer.do !== 'done'), leaf = hits.filter(x => x.answer.case !== 'round'), one = leaf.some(x => x.answer.first), two = leaf.find(x => !x.answer.first); add(`solves with ${one && two ? 'both fours' : one ? 'only the first four' : two ? 'only the last four' : 'neither'}`);
  let waits = false; if (two) { const see = look(two.before), good = rightLeaves(see), base = two.answer.mine.base; waits = CORNERS.map(nameOf).some(k => [...k].some(f => see[f] === base) && ![...k].every(f => good.includes(`${k}:${f}`))); if (waits) add('a corner of the first four waits for the end'); }
  for (const w of ['beginner', 'advanced']) {
    const steps = script(c, w).filter(s => s.stage === 'leaves'), at = t => steps.flatMap((s, i) => (s.acts.some(a => say(a) === t) ? [i] : [])), first = at(A.first4), last = at(A.last4), wait = at(A.wait4), part = k => steps.findIndex(s => (s.part || '').startsWith(`Part ${k} of 2: `) && s.title === 'Which leaf?');
    if (first.length !== +one || one && first[0] !== part(1)) wrong(`${w}: "first the four at the bottom" on pages ${first}, they begin on ${part(1)}`);
    if (last.length !== +(!!two && !waits) || wait.length !== +waits || two && (waits ? wait : last)[0] !== part(2)) wrong(`${w}: "now the last four" on pages ${last}/${wait}, they begin on ${part(2)}`);
    const parts = steps.map(s => +/^Part (\d) of 2/.exec(s.part || '')?.[1] || 0).filter(Boolean); if (parts.some((p, i) => i && p < parts[i - 1])) wrong(`${w}: the parts go back`);
    for (const s of steps) if ((s.title === 'Which leaf?' || / leaf$/.test(s.part || '')) && !/^Part \d of 2/.test(s.part || '')) wrong(`${w}: no part on "${s.title}"`);
  }
}
console.log(n); console.log(bad ? `WRONG: ${bad}` : `all right: ${cubes.length} cubes, both ways`); process.exit(bad ? 1 : 0);
