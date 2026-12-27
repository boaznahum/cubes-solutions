// What the app says in one case of the white cross, in Beginner: its steps, words, turns and outlines.   node test/show_case.mjs BR|BL|FR|FL|DF [white face, e.g. R]
// The first solve of random cubes that has the case is shown.
import fs from 'node:fs';
import { Cube, SOLVED } from '../src/cube.js';
import { held, script } from '../src/guide.js';
import { readPage } from '../src/page.js';
import { simple } from '../src/simple.js';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/beginner-3x3/index.html', import.meta.url), 'utf8')), [at = 'BR', face] = process.argv.slice(2);
let seed = 7; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
for (let n = 0; n < 500; n++) {
  const cube = held(new Cube(SOLVED).turn(Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' '))), steps = script(cube, simple(cases), 'beginner').filter(s => s.stage === 'cross' && s.rule?.at === at && (!face || s.rule.shows === `white ${face}`));
  if (!steps.length) continue;
  for (const s of steps) console.log(`${s.round} [${s.title}] ${s.acts.map(a => (a.move ? `«${a.say}» ${a.move}` : a.say || a)).join(' | ')} → ${s.marks.map(m => m.colour + m.at)}${s.wait ? ' WAIT' : ''}`);
  process.exit(0);
}
console.log('no such case'); process.exit(1);
