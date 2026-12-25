// Does the app still follow the guide?   node test/page.mjs
// The cases can be read, the words of each step are the known ones (src/recipe.js), and a sequence that a picture's caption repeats is one of the marked ones.
import fs from 'node:fs';
import { SECTIONS, readPage } from '../src/page.js';
import { KNOWN, mark } from '../src/recipe.js';
const html = fs.readFileSync(new URL('../../../guides/beginner-3x3/index.html', import.meta.url), 'utf8'), { cases, words } = readPage(html), bad = [];
if (cases.length !== 32) bad.push(`${cases.length} cases, not 32`);
for (const s of SECTIONS) if (mark(words[s]) !== KNOWN[s]) bad.push(`the words of "${s}" have changed. Read them, change src/engine.js if needed, then put this in src/recipe.js: ${s}: '${mark(words[s])}'\n${words[s]}`);
const known = cases.flatMap(c => [c.moves.join(' '), ...c.parts.map(p => p.join(' '))]);
for (const s of SECTIONS) { const a = html.indexOf(`<h2 id="${s}">`), part = html.slice(a, html.indexOf('<h2 ', a + 5)); for (const [, cap] of part.matchAll(/<figcaption>(.*?)<\/figcaption>/gs)) for (const [, code] of cap.matchAll(/<code>(.*?)<\/code>/gs)) { const m = code.replace(/&#x27;|&#39;/g, "'").replace(/^\((.*)\) ×\d$/, '$1'); if (m.split(' ').length > 3 && !known.some(k => k.includes(m))) bad.push(`a caption in "${s}" has other moves: ${m}`); } }
console.log(bad.length ? bad.join('\n') : `${cases.length} cases, the words are the known ones`);
process.exit(bad.length ? 1 : 0);
