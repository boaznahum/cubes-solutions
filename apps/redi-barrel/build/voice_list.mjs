// Every sentence that the app can say, for the recorded voice: file name, tab, sentence.   node build/voice_list.mjs [en | he | index]
// en, he: the clips that are still missing. en: FILE.m4a, tab, sentence, tab, as it is spoken, for tools/bandaged-5x5/video/voice_clips.py (into voice/). he: FILE.m4a|words, for ../skewb/build/voice_he_clips.py (into voice/he/).
// index: writes voice/index.json and voice/he/index.json for the files that are there.
// The file's name comes from the words as they are in English, or as they are spoken in Hebrew: the same sentence in another app has the same file.
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { all } from '../test/sentences.mjs';
import { he, spoken } from '../src/he.js';
const here = new URL('..', import.meta.url), what = process.argv[2], file = t => createHash('sha256').update(t).digest('hex').slice(0, 10) + '.m4a', there = f => fs.existsSync(new URL('voice/' + f, here));
/** R' is "R prime". */
export const english = t => t.replace(/\b([RLD])'(?![A-Za-z])/g, '$1 prime');
const missing = (words, folder, row = w => `${file(w)}|${w}`) => [...new Set(words)].filter(w => !there(folder + file(w))).map(row).join('\n');
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  if (what === 'en') console.log(missing(all, '', w => `${file(w)}\t${w}\t${english(w)}`));
  else if (what === 'he') console.log(missing(all.map(t => spoken(he(t))), 'he/'));
  else if (what === 'index') for (const [name, folder, words] of [['English', '', t => t], ['Hebrew', 'he/', t => spoken(he(t))]]) {
    const got = all.filter(t => there(folder + file(words(t))));
    if (got.length) fs.writeFileSync(new URL(`voice/${folder}index.json`, here), JSON.stringify(Object.fromEntries(got.map(t => [t, file(words(t))])), null, 1));
    console.log(`${name}: ${got.length} of ${all.length} sentences have a clip`);
  } else console.log(all.map(t => `${file(t)}\t${t}`).join('\n'));
}
