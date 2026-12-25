// Reads the guiding of a cube as text: one line for each step: title | what is said and turned | the outlines at the end | the lines under the cube.
//   python3 build/bank.py later SEED N DONE | node build/words.mjs learn 6        # the way, and which step (nothing: all)
import fs from 'node:fs';
import { ready } from '../src/bank.js';
import { script } from '../src/guide.js';
import { readLater, readPage } from '../src/page.js';
const guide = f => fs.readFileSync(new URL('../../../guides/bandaged-5x5/' + f, import.meta.url), 'utf8'), { cases } = readPage(guide('index.html')), later = readLater(guide('index.html'), JSON.parse(guide('algs.json')), guide('../beginner-3x3/index.html'));
const [, , way = 'learn', only] = process.argv;
for (const l of fs.readFileSync(0, 'utf8').trim().split('\n')) {
  const c = JSON.parse(l), steps = script(ready(c), cases, way, 'bank', later).filter(s => !only || String(s.part || 2) === only);
  console.log(`== ${c.name}: ${steps.length} steps, Next ${steps.filter(s => s.wait).length} times`);
  for (const s of steps) console.log(`${s.wait ? 'N' : ' '} ${s.title} | ${s.acts.map(a => (a.move ? (a.say === a.move + '.' ? `[${a.move}]` : `${a.say} [${a.move}]`) : a.say || (a.rest || a.marks ? '' : a)) + (a.marks ? ' {' + a.marks.map(m => m.colour[0] + ':' + m.place).join(' ') + '}' : '')).join(' ')} | ${s.marks.map(m => m.colour[0] + ':' + m.place).join(' ')} | ${s.lines.map(x => x.text).join(' / ')}`);
}
