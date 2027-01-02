// Does the app still follow the guide?   node test/page.mjs
// The cases can be read, and the words of each step are the known ones (src/recipe.js). Spoiled pages (a case gone, twice, of another name, moves that aren't any) are refused.
import fs from 'node:fs';
import { CASES, SECTIONS, readPage } from '../src/page.js';
import { KNOWN, mark } from '../src/recipe.js';
const html = fs.readFileSync(new URL('../../../guides/2x2x3/index.html', import.meta.url), 'utf8'), { cases, words } = readPage(html), bad = [];
for (const s of SECTIONS) if (mark(words[s]) !== KNOWN[s]) bad.push(`the words of "${s}" have changed: read them, change src/engine.js if needed, then put ${mark(words[s])} in src/recipe.js\n${words[s]}\n`);
const refused = (what, page) => { if (page === html) return bad.push(`nothing was spoiled: ${what}`); try { readPage(page); bad.push(`a page is accepted that is ${what}`); } catch { /* good */ } };
for (const c of Object.values(CASES).flat()) { const at = `<code data-case="${c}">`; refused(`without ${c}`, html.replace(at, '<code>')); refused(`with ${c} under another name`, html.replace(at, `<code data-case="${c}x">`)); refused(`with a move in ${c} that there isn't`, html.replace(at, at + 'R ')); }
console.log(bad.length ? bad.join('\n') : `ok  ${cases.length} cases: ${cases.map(c => `${c.case} = ${c.moves.join(' ')}`).join('; ')}`);
process.exit(bad.length ? 1 : 0);
