// Every sentence that the app can say, for the recorded voice: file name, tab, sentence.   node build/voice_list.mjs [share | en | he | index | cost]
// en, he: the clips that are still missing. en: FILE.m4a, tab, sentence, tab, as it is spoken, for tools/bandaged-5x5/video/voice_clips.py (into voice/). he: FILE.m4a|words, for build/voice_he_clips.py (into voice/he/).
// share: takes the clips that another app has already: the same words are the same file, so nothing is paid twice.
// index: writes voice/index.json and voice/he/index.json for the files that are there.
// The file's name comes from the words as they are in English, or as they are spoken in Hebrew: the same sentence in another app has the same file.
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import { aloud, sentences } from './sentences.mjs';
import { he, spoken } from '../src/he.js';
import { lesson } from '../src/lesson.js';
import { SAY } from '../src/say.js';
const here = new URL('..', import.meta.url), all = sentences(), what = process.argv[2], file = t => createHash('sha256').update(t).digest('hex').slice(0, 10) + '.m4a', there = f => fs.existsSync(new URL('voice/' + f, here));
const missing = (words, folder, row = w => `${file(w)}|${w}`) => [...new Set(words)].filter(w => !there(folder + file(w))).map(row).join('\n');
if (what === 'en') console.log(missing(all, '', w => `${file(w)}\t${w}\t${aloud(w)}`));
else if (what === 'he') console.log(missing(all.map(t => spoken(he(t))), 'he/'));
else if (what === 'cost') {      // how many clips are missing and what they cost at list price, 30 dollars for a million letters: all, and the introduction alone. Ask Boaz before recording
  const intro = new Set([SAY.intro, ...lesson('moves').flatMap(s => s.acts.map(a => a.say || a))]), letters = l => l.reduce((n, t) => n + t.length, 0);
  for (const [name, list] of [['all', all], ['the introduction', all.filter(t => intro.has(t))]]) {
    const [en, hb] = [['', list], ['he/', list.map(t => spoken(he(t)))]].map(([folder, words]) => [...new Set(words)].filter(w => !there(folder + file(w)))), n = letters([...en, ...hb]);
    console.log(`${name}: missing ${en.length} English, ${hb.length} Hebrew, ${n} letters, ${(n * 30 / 1e6).toFixed(2)} dollars`);
  }
} else if (what === 'share') for (const [folder, words] of [['', t => t], ['he/', t => spoken(he(t))]]) for (const t of all) {
  const f = folder + file(words(t)), other = ['skewb', 'beginner-3x3', '2x2', 'bandaged-5x5-step2'].map(a => new URL(`../${a}/voice/${f}`, here)).find(u => fs.existsSync(u));
  if (other && !there(f)) { fs.mkdirSync(new URL('voice/' + folder, here), { recursive: true }); fs.copyFileSync(other, new URL('voice/' + f, here)); console.log(`${f}  ${words(t)}`); }
} else if (what === 'index') for (const [name, folder, words] of [['English', '', t => t], ['Hebrew', 'he/', t => spoken(he(t))]]) {
  const got = all.filter(t => there(folder + file(words(t))));
  if (got.length) fs.writeFileSync(new URL(`voice/${folder}index.json`, here), JSON.stringify(Object.fromEntries(got.map(t => [t, file(words(t))])), null, 1));
  console.log(`${name}: ${got.length} of ${all.length} sentences have a clip`);
} else console.log(all.map(t => `${file(t)}\t${t}`).join('\n'));
