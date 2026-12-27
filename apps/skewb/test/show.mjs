// The words and turns for one Skewb, to read them:   node test/show.mjs [beginner|advanced] ["R L' y R ..."]
import fs from 'node:fs';
import { Cube, SOLVED } from '../src/cube.js';
import { script } from '../src/guide.js';
import { readPage } from '../src/page.js';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/skewb/index.html', import.meta.url), 'utf8')), way = process.argv[2] || 'beginner';
const marks = l => l.map(m => `${m.colour} ${m.at}`).join(', ');
for (const s of script(new Cube(SOLVED).turn(process.argv[3] || "R L' y R L side R' L y R L' R side L R'"), cases, way, { from: 'scramble' })) {
  console.log(`\n[${s.stage} ${s.round}${s.count === null ? '' : ` ${s.count}/4`}] ${s.title}${s.name ? ` · ${s.name}` : ''}${s.sum ? ` · ${s.sum}` : ''}${s.wait ? '' : ' (goes on)'}`);
  for (const a of s.acts) console.log('  ', typeof a === 'string' ? a : a.rest && !a.say ? '(look)' : `${a.say}${a.marks ? ` {${marks(a.marks)}}` : ''}${a.move ? ` -> ${a.move}` : ''}${a.show ? ` (shows ${a.show.join(' ')})` : ''}`);
}
