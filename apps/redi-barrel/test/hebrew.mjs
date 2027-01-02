// Hebrew: does every text that the page can show have its Hebrew, and is nothing left in English?   node test/hebrew.mjs
// Sentences (he.js) and headings of 300 whole solutions and of the Tutorial, what is said of a wrong barrel, the texts of index.html and app.js, the page by hand.
import fs from 'node:fs';
import { HE, he, shown } from '../src/he.js';
import { T, page } from '../src/words.js';
import { STAGES } from '../src/guide.js';
import { NAMES, NOTE } from '../src/moves.js';
import { PLACES } from '../src/barrel.js';
import { WHY, check, look, ways } from '../src/legal.js';
import { SIDES, WORDS, named, values } from '../src/hand.js';
import { ready, about, scramble } from '../src/bank.js';
import { RECIPES } from '../src/recipe.js';
import { all, bank, lessons, numbers, steps } from './sentences.mjs';
const file = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), bad = new Set(), n = {}, rnd = numbers(7), any = l => l[Math.floor(rnd() * l.length)];
page.lang = 'he';
const MOVE = /(?<![A-Za-z])[RLD]'?(?![A-Za-z])/g, left = t => t.replace(/[\u2066\u2069]/g, '').replace(/GitHub|Redi/g, '').replace(MOVE, '').match(/[A-Za-z]+/);      // English left over: any Latin letter that is no move
const see = (what, t, h = T(t)) => { n[what] = (n[what] || 0) + 1; if (h === t && /[A-Za-z]{2}/.test(t) || left(h) || /undefined|null|NaN/.test(h)) bad.add(`${what}: ${t} -> ${h}`); };
const HEB = { yellow: /צהוב/g, blue: /כחול/g, red: /אדומ|אדום/g, green: /ירוק/g };
for (const t of all) {
  see('sentence', t); const h = he(t); if (!h) { bad.add('no Hebrew: ' + t); continue; }
  for (const [c, re] of Object.entries(HEB)) if (new RegExp(`\\b${c}\\b`, 'i').test(t) !== !!h.match(re)) bad.add(`other colours: ${t} -> ${h}`);
  for (const [en, re] of [['pink', /ורוד/], ['cyan', /תכלת/]]) if (t.includes('highlighted in ' + en) !== re.test(h)) bad.add(`the outline: ${t} -> ${h}`);
  if (!/^Step \d/.test(t) && t.match(/\d/g)?.length !== h.match(/\d/g)?.length) bad.add(`other numbers: ${t} -> ${h}`);
  if (/[\u05b0-\u05bc\u05c1\u05c2]/.test(h)) bad.add('points, before there is a voice: ' + t);
  if (/קצה|ארוכה|שטוח.*צלע|מקדימה/.test(h) && !/רק לפינות/.test(h)) bad.add('a word of the old method: ' + h); if ((t.match(MOVE) || []).join() !== (h.match(MOVE) || []).join()) bad.add(`other letters: ${t} -> ${h}`);
}
const may = new Set([...all, ...Object.values(WHY)]), wrongs = new Set();
// a wrong barrel: what is said of it
for (let k = 0; k < 1500; k++) { const b = scramble(rnd), e = Object.fromEntries(PLACES.map(p => [p, look(b, p)])); for (let i = 1 + Math.floor(rnd() * 3); i; i--) { const p = any(PLACES); if (rnd() < .4) { const q = any(PLACES.filter(x => x.length === p.length)); [e[p], e[q]] = [e[q], e[p]]; } else e[p] = { ...e[p], flat: any(ways(p, e[p].shape)) || null }; } const r = check(e); if (!r.barrel && r.why) wrongs.add(r.why); }
for (const t of wrongs) { see('wrong barrel', t); may.add(t); }
for (const t of Object.keys(HE)) if (!may.has(t) && !/^[RLD]'?\.$/.test(t) && !/^This is your barrel|^The guide has no answer/.test(t)) bad.add('nobody says this any more: ' + t);
for (const s of [...steps, ...lessons]) { if (!s.sequence) see('heading', s.title); if (s.name) see('name', s.name); const [i, , , name] = STAGES[s.stage] || []; if (i) { see('where', `Step ${i} of 3: ${name}${s.count == null ? '' : ` · ${s.count} of 4`}`); see('link', `Step ${i} in the guide`); } }
for (const c of bank) { see('ready barrel', c.name); const [i, turns] = about(ready(c), RECIPES); see('about', `${['', 'All three steps', 'Steps 2 and 3', 'Only step 3'][i]} · ${turns} turns`); }
for (const t of Object.values(NAMES)) see('a move', t); see('the note', NOTE[0], NOTE[1]);
for (const t of ['Skip to step 2', 'Skip to the solved barrel', 'Skip to the next lesson', 'Barrel 2', 'Page 1 of 7', 'Now.', '1 turn back.', "3 turns back, just after L'.", 'Now, just after R.', '1 turn back, just after the bottom corner at the back right.', 'Now, after the turn of the whole barrel.', '12 turns back, the barrel you started with.', 'Advanced starts after these moves.', 'Beginner starts after these moves.']) see('made by app.js', t);
// by hand: the same keys in both languages, and the name of every place with every piece
const keys = o => Object.entries(o).flatMap(([k, v]) => (v && typeof v === 'object' ? keys(v).map(x => `${k}.${x}`) : [k])).sort().join();
if (keys(WORDS.en) !== keys(WORDS.he)) bad.add('by hand: other words in Hebrew than in English'); for (const s of SIDES) see('how to hold it', typeof s.how === 'string' ? s.how : s.how?.en ?? '');
for (const p of PLACES) for (const v of values(p)) { const t = named(p, v); if (/undefined|null|NaN/.test(JSON.stringify(t))) bad.add(`the name of ${p} ${v}: ${JSON.stringify(t)}`); }
// index.html: every text between tags, and the labels
const html = file('../index.html').replace(/<script.*?<\/script>/gs, '').replace(/<head>.*?<\/head>/s, '').replace(/<!--.*?-->/gs, '');
for (const [, t] of html.matchAll(/>([^<>]*[A-Za-z]{2}[^<>]*)</g)) see('index.html', t.trim()); for (const [, t] of html.matchAll(/aria-label="([^"]+)"/g)) see('label', t);
// app.js: a string that is a text for the reader (a capital, a space or a full stop) and isn't in the table
const app = file('../src/app.js').replace(/^\s*\/\/.*$/gm, ''); for (const [, t] of app.matchAll(/(?<!\\)'([A-Z][a-z]+(?: [^'\\]*|[^'\\ ]*))'/g)) if (!/^Arrow|^Security|^Escape|^Enter$|^(Now|English|BD|All three steps|Steps 2 and 3|Only step 3)$/.test(t)) see('app.js', t.trim());
// nothing of the app that this page was made from may be left
for (const f of ['index.html', 'src/app.js', 'src/words.js', 'src/he.js', 'src/guide.js', 'src/legal.js', 'src/notes.js', 'src/lesson.js']) for (const [t] of file('../' + f).replace('Your cube must look like this now.', '').replace(/\/\/.*$|\/\*.*?\*\//gm, '').matchAll(/.{0,40}(?:photo of|your cube|the cube\b|white on top|2x2x3|קובי|קוביי).{0,20}/gi)) bad.add(`${f} still has: ${t}`);
for (const [k, v] of Object.entries(n)) console.log(`${String(v).padStart(6)}  ${k}`);
console.log(bad.size ? [...bad].slice(0, 40).join('\n') + `\n${bad.size} WRONG` : 'all there'); process.exit(bad.size ? 1 : 0);
