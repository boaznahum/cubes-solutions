// Makes the ready cubes: from only the last step to a hard whole cube. Together they need every case of the guide.   node build/bank.mjs
import fs from 'node:fs';
import { Cube, SOLVED } from '../src/cube.js';
import { held, script } from '../src/guide.js';
import { readPage } from '../src/page.js';
import { packed } from '../src/bank.js';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/beginner-3x3/index.html', import.meta.url), 'utf8'));
let seed = 3; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
const NAMES = [['twist', 'Turn the last corners'], ['places', 'The last corners'], ['up', 'The last layer'], ['middle', 'Second and last layer'], ['corners', 'White cross is done'], ['cross', 'A whole cube'], ['cross', 'A hard cube'], ['cross', 'The hardest cube']];
const id = c => [c.case, c.at, c.shows, c.to, c.top].join(), used = s => { const rows = s.filter(x => x.sequence), out = new Set(); for (const x of rows) if (x.rule) out.add(id(x.rule)); return out; };
const many = Array.from({ length: 900 }, () => script(held(new Cube(SOLVED).turn(Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' '))), cases, 'advanced', { base: 'W' }));
const turns = s => s.flatMap(x => x.turn).length, seen = new Set(), list = [];
for (const [k, [stage, name]] of [...NAMES.entries()].reverse()) {                                  // the hardest first: it brings most cases; the rows of the white cross count three times, only three cubes have them
  const all = many.filter(s => s.some(x => x.stage === stage && x.intro)).map(s => { const i = s.findIndex(x => x.stage === stage && x.intro), c = held(s[i].cube); return [c, script(c, cases, 'advanced', { base: 'W' })]; }).sort((a, b) => turns(b[1]) - turns(a[1]));
  const some = name === 'The hardest cube' ? all.slice(0, 40) : name === 'A hard cube' ? all.slice(1, 300) : name === 'A whole cube' ? all.slice(300) : all.filter(x => turns(x[1]) > 6);
  const best = some.map(x => [[...used(x[1])].filter(c => !seen.has(c)).reduce((n, c) => n + (c.startsWith('cross-in') ? 3 : 1), 0), x]).sort((a, b) => b[0] - a[0])[0][1];
  used(best[1]).forEach(c => seen.add(c)); list[k] = { id: `c0${k + 1}`, name, colours: packed(best[0]) };
}
// (cross-turn: the beginner's way for two of the cross-in cases, the same edges)
const miss = cases.filter(c => c.case !== 'cross-turn').filter(c => c.moves.length > 1 && !seen.has(id(c)) || c.moves.length === 1 && !seen.has(id(c)) && c.case !== 'cross-up');
console.log(`${list.length} cubes, ${seen.size} cases used, not used: ${miss.map(id).join(' | ') || 'none'}`);
if (process.argv[2] !== 'check') fs.writeFileSync(new URL('../cubes.json', import.meta.url), JSON.stringify(list, null, 1) + '\n');
process.exit(miss.length ? 1 : 0);
