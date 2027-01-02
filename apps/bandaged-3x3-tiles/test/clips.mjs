// Every sentence of the app has its clip, in both languages, no clip is left over, and the two lists are as build/voice_list.mjs writes them (#251). Are the clips good? build/voice_check.py.   node test/clips.mjs
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { recorded, sentences, spoken } from '../build/sentences.mjs';
let bad = 0; const wrong = t => { if (bad++ < 12) console.log(`WRONG ${t}`); };
for (const [lang, folder, words] of [['en', '', recorded], ['he', 'he/', spoken]]) {
  const at = new URL(`../voice/${folder}`, import.meta.url), list = JSON.parse(readFileSync(new URL('index.json', at))), all = sentences(lang, 6000);
  for (const t of all) { const f = createHash('sha256').update(words(t)).digest('hex').slice(0, 10) + '.m4a'; if (list[t] !== f) wrong(`${lang}: no clip for "${t}"`); else if (!existsSync(new URL(f, at))) wrong(`${lang}: ${f} is missing`); }
  for (const t in list) if (!all.includes(t)) wrong(`${lang}: nobody says "${t}"`); const used = new Set(Object.values(list)); for (const f of readdirSync(at)) if (f.endsWith('.m4a') && !used.has(f)) wrong(`${lang}: ${f} belongs to no sentence`);
  console.log(`${lang}: ${all.length} sentences, ${used.size} clips`);
}
console.log(bad ? `${bad} wrong` : 'ok: every sentence has its clip'); process.exit(bad ? 1 : 0);
