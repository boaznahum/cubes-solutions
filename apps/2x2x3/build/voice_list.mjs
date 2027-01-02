// Every sentence that the app can say, for the voice (#308).   node build/voice_list.mjs > LIST      (number, tab, sentence)
// The app has no voice yet; the clips will be made from this list. It is the one that the tests check (test/sentences.mjs).
import { fileURLToPath } from 'node:url';
import { all } from '../test/sentences.mjs';
export { all };
if (process.argv[1] === fileURLToPath(import.meta.url)) all.forEach((t, i) => console.log(`${i + 1}\t${t}`));
