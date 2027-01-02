// Every sentence that the page can say, for the recorded voice: file name, tab, sentence, tab, as it is spoken.   node build/voice_list.mjs > voice/sentences.txt
// The files go in voice/, and `node build/voice_list.mjs index` writes voice/index.json for the files that are there.
// Hebrew: node build/voice_list.mjs he > voice/he/order.txt lists the clips that are still missing, FILE.m4a|words, for build/voice_he_clips.py; they go in voice/he/. `he all`: every one, English and what the Hebrew voice is given, to read.
// The file's name comes from the sentence (a Hebrew one's from the words as they are spoken): the same sentence in the 3x3 app has the same file.
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import { SAY, names } from '../src/guide.js';
import { course, lessonSays } from '../src/lesson.js';
import { ready } from '../src/bank.js';
import { readPage } from '../src/page.js';
import { spoken } from '../src/voice.js';
import { he as inHebrew, spoken as hebrew } from '../src/he.js';
const SIDES = ['blue', 'red', 'green', 'orange'], CORNERS = ['BRW', 'GRW', 'GOW', 'BOW'], TWO = ['BR', 'GR', 'GO', 'BO'].map(p => names(p));
export function sentences(cases) {
  const FOR = { which: SIDES.map(c => [c]), now: CORNERS.map(p => [p, names(p)]), above: TWO, below: TWO, move: [...new Set([...cases.flatMap(c => c.moves), ...['U', 'D'].flatMap(m => [m, m + "'", m + '2'])])].map(m => [m]) };
  const flat = v => (typeof v === 'string' ? [v] : Object.values(v).flatMap(flat));
  return [...new Set(Object.entries(SAY).flatMap(([k, v]) => (typeof v === 'function' ? FOR[k].map(x => v(...x)) : flat(v))))];
}
const read = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), rules = readPage(read('../../../guides/2x2/index.html')).cases;
export const all = [...new Set([...sentences(rules), ...lessonSays(course(ready(JSON.parse(read('../cubes.json')).find(c => c.id === 'c08')).colours, rules))])];      // the guiding, and the lessons (lesson.js)
if (process.argv[1] && process.argv[1].endsWith('voice_list.mjs')) {
  const here = new URL('..', import.meta.url);
  const file = t => createHash('sha256').update(t).digest('hex').slice(0, 10) + '.m4a';
  if (process.argv[2] === 'index') {
    const got = all.filter(t => fs.existsSync(new URL('voice/' + file(t), here)));
    fs.writeFileSync(new URL('voice/index.json', here), JSON.stringify(Object.fromEntries(got.map(t => [t, file(t)])), null, 1));
    console.log(`${got.length} of ${all.length} sentences have a clip`);
    const he = all.filter(t => fs.existsSync(new URL('voice/he/' + file(hebrew(inHebrew(t))), here)));
    fs.writeFileSync(new URL('voice/he/index.json', here), JSON.stringify(Object.fromEntries(he.map(t => [t, file(hebrew(inHebrew(t)))])), null, 1));
    console.log(`Hebrew: ${he.length} of ${all.length}`);
  } else if (process.argv[2] === 'he' && process.argv[3] === 'all') {
    console.log(all.map(t => [t, hebrew(inHebrew(t))].join('\t')).join('\n'));
  } else if (process.argv[2] === 'he') {
    console.log([...new Set(all.map(t => hebrew(inHebrew(t))))].filter(w => !fs.existsSync(new URL('voice/he/' + file(w), here))).map(w => `${file(w)}|${w}`).join('\n'));
  } else console.log(all.map(t => [file(t), t, spoken(t)].join('\t')).join('\n'));
}
