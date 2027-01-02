// Does the app still follow the three guides?   node test/page.mjs
// The cases can be read, and the words of each part that src/engine.js follows are the known ones (src/recipe.js).
import { KNOWN, changed, mark } from '../src/recipe.js';
import { pages } from './pages.mjs';
const { cases, cases3, words } = pages(), bad = changed(words).map(s => `the words of "${s}" have changed. Read them, change src/engine.js if needed, then put this in src/recipe.js: '${s}': '${mark(words[s])}'\n${words[s]}`);
for (const s of Object.keys(KNOWN)) if (!(s in words)) bad.push(`"${s}" is no longer read`);
console.log(bad.length ? bad.join('\n') : `${cases.length} cases of the 4x4 and ${cases3.length} of the 3x3, the words of ${Object.keys(words).length} parts are the known ones`);
process.exit(bad.length ? 1 : 0);
