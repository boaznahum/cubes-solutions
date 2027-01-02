// The files of the recorded voice (#251).   node build/voice_list.mjs [share | en | he | index]
// en, he: the clips that are still missing. en: FILE.m4a, tab, sentence, tab, as it is spoken, for tools/bandaged-5x5/video/voice_clips.py (into voice/). he: FILE.m4a|words, for build/voice_he_clips.py (into voice/he/).
// share: takes the clips that another app has already: the same words are the same file.   index: writes voice/index.json and voice/he/index.json, sentence -> file, for the files that are there, and says which file belongs to no sentence.
// The file's name comes from the words of the recording: as they stand in English, or as they are spoken in Hebrew: a changed word is a new file.
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import { aloud, recorded, sentences, spoken } from './sentences.mjs';
const here = new URL('..', import.meta.url), what = process.argv[2], file = t => createHash('sha256').update(t).digest('hex').slice(0, 10) + '.m4a', there = f => fs.existsSync(new URL('voice/' + f, here));
export const SETS = [['English', '', sentences('en'), recorded], ['Hebrew', 'he/', sentences('he'), spoken]];
const missing = ([, folder, all, words], row) => [...new Map(all.map(t => [words(t), t]))].filter(([w]) => !there(folder + file(w))).map(row).join('\n');
if (what === 'en') console.log(missing(SETS[0], ([w, t]) => `${file(w)}\t${t}\t${aloud(t)}`));
else if (what === 'he') console.log(missing(SETS[1], ([w]) => `${file(w)}|${w}`));
else if (what === 'share') for (const [, folder, all, words] of SETS) for (const t of all) {
  const f = folder + file(words(t)), other = ['polaris-cube', 'skewb', 'beginner-3x3', '2x2', 'bandaged-5x5-step2'].map(a => new URL(`../${a}/voice/${f}`, here)).find(u => fs.existsSync(u));
  if (other && !there(f)) { fs.mkdirSync(new URL('voice/' + folder, here), { recursive: true }); fs.copyFileSync(other, new URL('voice/' + f, here)); console.log(`${f}  ${words(t)}`); }
} else if (what === 'index') for (const [name, folder, all, words] of SETS) {
  const got = all.filter(t => there(folder + file(words(t)))), used = new Set(got.map(t => file(words(t)))); fs.writeFileSync(new URL(`voice/${folder}index.json`, here), JSON.stringify(Object.fromEntries(got.map(t => [t, file(words(t))])), null, 1) + '\n');
  const more = fs.readdirSync(new URL('voice/' + folder, here)).filter(f => f.endsWith('.m4a') && !used.has(f)); console.log(`${name}: ${got.length} of ${all.length} sentences have a clip${more.length ? `; no sentence has ${more.join(' ')}` : ''}`);
} else if (what) { console.error('share, en, he or index'); process.exit(2); }
