// Does the app still follow the guide?   node test/page.mjs
// The cases can be read, and the words of each step are the known ones (src/recipe.js).
import fs from 'node:fs';
import { SECTIONS, readPage } from '../src/page.js';
import { KNOWN, mark } from '../src/recipe.js';
const { cases, words } = readPage(fs.readFileSync(new URL('../../../guides/skewb/index.html', import.meta.url), 'utf8')), bad = [];
if (cases.length !== 10) bad.push(`${cases.length} cases, not 10`);
for (const s of SECTIONS) if (mark(words[s]) !== KNOWN[s]) bad.push(`the words of "${s}" have changed. Read them, change src/engine.js if needed, then put this in src/recipe.js: ${s}: '${mark(words[s])}'\n${words[s]}`);
if (process.argv[2]) cases.forEach(c => console.log(c.case, c.at || '', c.shows || '', '|', c.parts.map(p => p.join(' ')).join(' | ')));
console.log(bad.length ? bad.join('\n') : `${cases.length} cases, the words are the known ones`);
process.exit(bad.length ? 1 : 0);
