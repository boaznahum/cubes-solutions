// Which ready cube says a sentence, and in which step? For the "To check" of an issue.   node test/where_said.mjs "first layer" "last layer, the white"
import fs from 'node:fs';
import { script } from '../src/guide.js';
import { ready } from '../src/bank.js';
import { readLater, readPage } from '../src/page.js';
const file = f => fs.readFileSync(new URL('../../../guides/' + f, import.meta.url), 'utf8'), page = file('bandaged-5x5/index.html');
const { cases } = readPage(page), later = readLater(page, JSON.parse(file('bandaged-5x5/algs.json')), file('beginner-3x3/index.html')), found = new Map();
for (const c of JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url), 'utf8'))) for (const way of ['learn', 'quick'])
  for (const s of script(ready(c), cases, way, 'photos', later)) for (const a of s.acts) for (const t of [a].flat()) if (typeof t === 'string' && process.argv.slice(2).some(w => t.includes(w))) {
    const k = `${t}  [step ${s.place?.part ?? 2}, ${way}]`; if (!found.has(k)) found.set(k, new Set()); found.get(k).add(c.name); }
for (const [k, names] of found) console.log(`${k}\n    ${names.size} cubes: ${[...names].slice(0, 4).join(' | ')}`);
