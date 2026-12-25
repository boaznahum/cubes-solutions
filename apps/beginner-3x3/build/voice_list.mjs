// Every sentence that the page can say, for the recorded voice: file name, tab, sentence, tab, as it is spoken.   node build/voice_list.mjs > voice/sentences.txt
// The files go in voice/, and `node build/voice_list.mjs index` writes voice/index.json for the files that are there.
// Hebrew: node build/voice_list.mjs he > voice/he/order.txt lists the clips that are still missing, FILE.m4a|words, for build/voice_he_clips.py; they go in voice/he/.
// The file's name comes from the sentence (a Hebrew one's from the words as they are spoken): the same sentence in the bandaged 5x5 app has the same file.
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import { SAY } from '../src/guide.js';
import { readPage } from '../src/page.js';
import { spoken } from '../src/voice.js';
import { HE, spoken as hebrew } from '../src/he.js';
const SIDES = ['blue', 'red', 'green', 'orange'], EDGES = ['BW', 'RW', 'GW', 'OW'], CORNERS = ['BRW', 'GRW', 'GOW', 'BOW'], MIDDLE = ['BR', 'GR', 'GO', 'BO'];
export function sentences(cases) {
  const FOR = { facing: ['white', 'yellow'].flatMap(u => SIDES.map(f => [u, f])), some: [1, 2, 3].flatMap(n => ['white edge', 'white corner', 'middle edge'].map(w => [n, w])), now: [...EDGES, ...CORNERS, ...MIDDLE], side: SIDES, noTurn: SIDES, move: [...new Set([...cases.flatMap(c => c.moves), ...'UD'].flatMap(m => ('UD'.includes(m) ? [m, m + "'", m + '2'] : [m])))] };
  const flat = v => (typeof v === 'string' ? [v] : Object.values(v).flatMap(flat));
  return [...new Set(Object.entries(SAY).flatMap(([k, v]) => (typeof v === 'function' ? FOR[k].map(x => (Array.isArray(x) ? v(...x) : v(x))) : flat(v))))];
}
if (process.argv[1] && process.argv[1].endsWith('voice_list.mjs')) {
  const here = new URL('..', import.meta.url), { cases } = readPage(fs.readFileSync(new URL('../../guides/beginner-3x3/index.html', here), 'utf8')), all = sentences(cases);
  const file = t => createHash('sha256').update(t).digest('hex').slice(0, 10) + '.m4a';
  if (process.argv[2] === 'index') {
    const got = all.filter(t => fs.existsSync(new URL('voice/' + file(t), here)));
    fs.writeFileSync(new URL('voice/index.json', here), JSON.stringify(Object.fromEntries(got.map(t => [t, file(t)])), null, 1));
    console.log(`${got.length} of ${all.length} sentences have a clip`);
    const he = all.filter(t => fs.existsSync(new URL('voice/he/' + file(hebrew(HE[t])), here)));
    fs.writeFileSync(new URL('voice/he/index.json', here), JSON.stringify(Object.fromEntries(he.map(t => [t, file(hebrew(HE[t]))])), null, 1));
    console.log(`Hebrew: ${he.length} of ${all.length}`);
  } else if (process.argv[2] === 'he') {
    console.log([...new Set(all.map(t => hebrew(HE[t])))].filter(w => !fs.existsSync(new URL('voice/he/' + file(w), here))).map(w => `${file(w)}|${w}`).join('\n'));
  } else console.log(all.map(t => [file(t), t, spoken(t)].join('\t')).join('\n'));
}
