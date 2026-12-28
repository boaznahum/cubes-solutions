// Has every text its Hebrew one?   node test/hebrew.mjs      The sentences of the guiding, the titles of its steps, what stands in index.html, and the texts that app.js writes.
import fs from 'node:fs';
import { sentences } from '../build/sentences.mjs';
import { Cube, SOLVED } from '../src/cube.js';
import { script } from '../src/guide.js';
import { readPage } from '../src/page.js';
import { T, page } from '../src/words.js';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/skewb/index.html', import.meta.url), 'utf8')), html = fs.readFileSync(new URL('../index.html', import.meta.url), 'utf8'), app = fs.readFileSync(new URL('../src/app.js', import.meta.url), 'utf8');
const texts = new Set(sentences()); let seed = 5; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
for (let n = 0; n < 200; n++) for (const way of ['beginner', 'advanced']) for (const s of script(new Cube(SOLVED).turn(Array.from({ length: 30 }, () => ['R', "L'", 'y', 'side'][rnd(4)]).join(' ')), cases, way, { from: ['photos', 'bank', 'scramble', 'hand'][n % 4] })) { if (!s.sequence) texts.add(s.title); [s.name, s.sum].filter(Boolean).forEach(t => texts.add(t)); }
const body = html.slice(html.indexOf('<body>'), html.indexOf('<script type="module">')).replace(/<!--.*?-->/gs, '').replace(/<(\w+)[^>]* data-own[^>]*>.*?<\/\1>/gs, '');
for (const [, t] of body.matchAll(/>([^<>]*[A-Za-z][^<>]*)</g)) texts.add(t.trim());
for (const [, t] of body.matchAll(/aria-label="([^"]+)"/g)) texts.add(t);
for (const [, t] of app.matchAll(/\bT\('((?:[^'\\]|\\.)+)'\)/g)) texts.add(t);
JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url), 'utf8')).forEach(c => texts.add(c.name));
['Step 1 of 4: White face · 2 of 4 done', 'Step 4 of 4: Last centres', 'Step 2 in the guide', 'Skip to step 3', 'All four steps · 31 turns', 'Only step 4 · 8 turns', 'Steps 2 to 4 · 20 turns', 'Now.', "2 turns back, just after R'.", '3 turns back, just after half round.', '1 turn back, just after it was laid on its side.', '9 turns back, the Skewb you started with.', 'the white centre at the bottom and the red centre in front'].forEach(t => texts.add(t));
page.lang = 'he';
const none = [...texts].filter(t => { const h = T(t); return !/[א-ת]/.test(h) || /[A-Za-z]{3,}/.test(h.replace('GitHub', '').replace('Cookie', '')); });
console.log(none.length ? `no Hebrew for:\n${none.join('\n')}` : `${texts.size} texts, all of them in Hebrew`);
// The outline flashes by the English words (#202): the Hebrew sentence must name the same colour, and no other sentence names one
const colour = (t, pink, cyan) => (pink.test(t) ? 'pink' : '') + (cyan.test(t) ? 'cyan' : ''), named = sentences().filter(t => colour(t, /highlighted in pink/, /highlighted in cyan/)), other = sentences().filter(t => colour(t, /highlighted in pink/, /highlighted in cyan/) !== colour(T(t), /ורוד/, /תכלת/));
console.log(other.length ? `another outline in Hebrew:\n${other.map(t => `${t} -> ${T(t)}`).join('\n')}` : `${named.length} sentences name an outline, the same one in Hebrew`);
process.exit(none.length || other.length || !named.length ? 1 : 0);
