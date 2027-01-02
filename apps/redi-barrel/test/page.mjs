// Does the app still follow the guide?   node test/page.mjs
// The recipes can be read, they are those that the tests use (src/recipe.js), and the words of each step are the known ones. Spoiled pages are refused.
import fs from 'node:fs';
import { CASES, readPage } from '../src/page.js';
import { KNOWN, RECIPES, mark } from '../src/recipe.js';
const html = fs.readFileSync(new URL('../../../guides/redi-barrel/index.html', import.meta.url), 'utf8'), { recipes, words } = readPage(html), bad = [], names = Object.values(CASES).flat();
for (const n of new Set([...names, ...Object.keys(RECIPES)])) if (recipes[n] !== RECIPES[n]) bad.push(`"${n}" is ${recipes[n]} on the page and ${RECIPES[n]} in src/recipe.js`);
for (const s in CASES) if (mark(words[s]) !== KNOWN[s]) bad.push(`the words of "${s}" have changed: read them, change src/engine.js and src/guide.js if needed, then put ${mark(words[s])} in src/recipe.js\n${words[s]}\n`);
const refused = (what, page) => { if (page === html) return bad.push(`nothing was spoiled: ${what}`); try { readPage(page); bad.push(`a page is accepted that is ${what}`); } catch { /* good */ } };
for (const c of names) { const at = `<code data-case="${c}">`; refused(`without ${c}`, html.replace(at, '<code>')); refused(`with ${c} under another name`, html.replace(at, `<code data-case="${c}x">`)); refused(`with a move in ${c} that there isn't`, html.replace(at, at + '5 ')); }
console.log(bad.length ? bad.join('\n') : `ok  ${names.length} recipes: ${names.map(n => `${n} = ${recipes[n]}`).join('; ')}`); process.exit(bad.length ? 1 : 0);
