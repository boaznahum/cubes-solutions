// The guides' words that the app follows, and their marks for src/recipe.js.   node test/words_of.mjs [cross | 6b | ...] [git revision of the guides]
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
import { readLater } from '../src/page.js';
import { KNOWN34, mark } from '../src/recipe.js';
const [name, rev] = process.argv.slice(2), root = new URL('../../../', import.meta.url).pathname, file = f => (rev ? execFileSync('git', ['-C', root, 'show', `${rev}:guides/${f}`], { encoding: 'utf8', maxBuffer: 1e8 }) : fs.readFileSync(`${root}guides/${f}`, 'utf8'));
const { words } = readLater(file('bandaged-5x5/index.html'), JSON.parse(file('bandaged-5x5/algs.json')), file('beginner-3x3/index.html'), 6, 1);
for (const [n, t] of Object.entries(words)) if (!name || n === name) console.log(name ? t.replace(/(?<=[.:]) /g, '\n') : `${mark(t) === KNOWN34[n] ? 'known  ' : 'CHANGED'} ${n}: ${mark(t)}`);
