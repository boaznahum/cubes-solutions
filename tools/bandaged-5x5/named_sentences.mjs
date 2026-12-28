// The sentences of the bandaged 5x5 app that name an outline (#202), English beside Hebrew, one of each kind.
// "NOHE" in a row: the Hebrew doesn't speak of the outline that flashes. "-" at its start: no outline flashes there.
//     node tools/bandaged-5x5/named_sentences.mjs
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { hebrew } from '../../apps/bandaged-5x5-step2/src/words.js';
const NAMED = /highlighted in (pink|cyan)|\bthe (cyan) (?:outline|place)/, list = fileURLToPath(new URL('../../apps/bandaged-5x5-step2/build/voice_list.mjs', import.meta.url));
const seen = new Set();
for (const line of execFileSync('node', [list], { encoding: 'utf8' }).trim().split('\n')) {
  const en = line.split('\t')[1], he = hebrew(en), named = NAMED.exec(en), says = /מסגרת|ורוד|תכלת/.test(he), kind = en.replace(/\b(white|yellow|green|blue|red|orange)\b/g, 'c');
  if (!named && !says || seen.has(kind)) continue;
  seen.add(kind); console.log(named ? named[1] || named[2] : '-', says ? 'he' : 'NOHE', '|', en, '|', he);
}
