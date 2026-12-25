// Which cases do cubes with steps 1 and 2 done need?  Lines of {name, colours, tiles} in, lines "name | first step | cases" out: to choose ready cubes for steps 3 and 4 (bank.py).
import fs from 'node:fs';
import { about, ready } from '../src/bank.js';
import { readLater, readPage } from '../src/page.js';
const guide = f => fs.readFileSync(new URL('../../../guides/bandaged-5x5/' + f, import.meta.url), 'utf8'), { cases } = readPage(guide('index.html')), later = readLater(guide('index.html'), JSON.parse(guide('algs.json')));
for (const l of fs.readFileSync(0, 'utf8').trim().split('\n')) { const c = JSON.parse(l), a = about(ready(c), cases, later); console.log(`${c.name} | ${a.part} | ${a.used.map(u => u.id).join(' ')}`); }
