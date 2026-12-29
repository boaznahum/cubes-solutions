// Hebrew: does every text that the page can show have its Hebrew, and is nothing left in English?   node test/hebrew.mjs
// Sentences (he.js), the headings of 60 whole solutions, what is said of a wrong cube, and the texts of index.html and app.js.
import fs from 'node:fs';
import { HE, he, shown, spoken } from '../src/he.js';
import { T, page } from '../src/words.js';
import { sentences } from '../build/voice_list.mjs';
import { readPage } from '../src/page.js';
import { STAGES, script } from '../src/guide.js';
import { CELLS, Cube, SOLVED } from '../src/cube.js';
import { NAMES, legal } from '../src/legal.js';
import { about, ready } from '../src/bank.js';
page.lang = 'he';
const file = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), { cases } = readPage(file('../../../guides/2x2/index.html')), bad = new Set(), n = {};
/** English left over: any Latin letter that is no move and no L of a shape. */
const left = t => t.replace(/[\u2066\u2069]/g, '').replace(/JPG|PNG|GitHub|2x2/g, '').replace(/(?<![A-Za-z])[UDFBRLxyz]['2]?(?![A-Za-z0-9])/g, '').match(/[A-Za-z]+/);
const see = (what, t) => { n[what] = (n[what] || 0) + 1; const h = T(t); if (h === t && /[A-Za-z]{2}/.test(t) || left(h) || /undefined|null|NaN/.test(h)) bad.add(`${what}: ${t} -> ${h}`); };
const all = sentences(cases);
for (const t of all) {
  see('sentence', t); const h = he(t); if (!h) { bad.add('no Hebrew: ' + t); continue; }
  const points = /[\u05b0-\u05bc\u05c1\u05c2]/, said = spoken(h);
  if (/[A-Za-z0-9'"]/.test(said)) bad.add('spoken: ' + said);
  // the same colours in both languages; pink is the outline
  const inEn = [...t.matchAll(/white|yellow|blue|red(?!s)|green|orange/gi)].map(m => m[0].toLowerCase()), HEB = { white: /לבנ|לבן/g, yellow: /צהוב/g, blue: /כחול/g, red: /אדומ|אדום/g, green: /ירוק/g, orange: /(?<!ב)כתומ|(?<!ב)כתום/g };
  for (const [c, re] of Object.entries(HEB)) { const a = inEn.filter(x => x === c).length, b = (shown(h).match(re) || []).length; if (!!a !== !!b) bad.add(`other colours: ${t} -> ${shown(h)}`); }
  if (points.test(shown(h))) bad.add('the subtitle has points: ' + t);
  for (const w of h.match(/[\u0590-\u05ff]+/g) || []) if (w.length > 2 && !points.test(w)) bad.add(`no points: ${w} in ${t}`);
  if (t.length > 4 && (said.match(/[\u05b0-\u05bc]/g) || []).length > said.length / 4) bad.add('too many points for the voice: ' + said);
}
for (const t of Object.keys(HE)) if (!all.includes(t) && !/^[UDFBRL]['2]?\.$/.test(t)) bad.add('nobody says this any more: ' + t);
let seed = 7; const rnd = k => { seed = (seed * 48271) % 2147483647; return seed % k; }, mix = () => new Cube(SOLVED).turn(Array.from({ length: 25 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' '));
// every second cube has the layer done already, or the last corners in their places
const begun = (c, k) => { if (k % 2) { const s = script(c, cases, 'advanced'); return s[s.findIndex(x => x.stage === ['places', 'twist'][(k >> 1) % 2])].cube; } return c; };
for (let k = 0; k < 60; k++) for (const way of ['beginner', 'advanced']) for (const s of script(begun(mix(), k), cases, way, { from: ['photos', 'bank', 'scramble'][k % 3] })) {
  if (!s.sequence) see('heading', s.title); if (s.name) see('name', s.name); if (s.sum) see('part', s.sum);
  const [i, name] = STAGES[s.stage] || []; if (i) { see('where', `Step ${i} of 3: ${name}${s.count === null ? '' : ` · ${s.count} of 4 done`}`); see('link', `Step ${i} in the guide`); }
}
for (const c of JSON.parse(file('../cubes.json'))) { see('ready cube', c.name); for (const way of ['beginner', 'advanced']) see('about', about(ready(c), cases, way)); }
for (let k = 0; k < 400; k++) { const c = mix(), a = () => CELLS[rnd(24)]; for (let i = rnd(3); i >= 0; i--) { const [x, y] = [a(), a()]; [c.colours[x], c.colours[y]] = rnd(2) ? [c.colours[y], c.colours[x]] : [c.colours[x], 'WYBRGO'[rnd(6)]]; } const r = legal(c.colours); if (!r.ok) see(r.unsolvable ? 'not solvable' : 'wrong cube', r.why + (r.unsolvable ? '' : ' Compare, and tap the wrong squares.')); }
const c = mix(); for (const moves of ['R U', "F L'"]) { const w = c.copy().turn(moves).colours; for (const [x, y] of [['U22', 'R11'], ['F12', 'U22']]) { const t = { ...w }; [t[x], t[y]] = [t[y], t[x]]; const r = legal(t); if (!r.ok) see('not solvable', r.why); } }
for (const t of ['Skip to step 2', '6 more to go.', '1 more to go.', 'Reading photo 2 of 6…', 'Photo 3: Found', 'Photo 3: Take it again', 'Cube 2', "IMG_1.HEIC: this browser can't open the photo. Use a JPG or PNG.",
  "The six photos don't fit together. Photos 2 and 5 fit least: remove them and take them again. Look that no lamp or window shines on the face, and that no layer was turned between the photos.", "The six photos don't fit together. Look that no lamp or window shines on the face, and that no layer was turned between the photos.",
  "The six photos don't fit together. Photo 3 fits least: remove it and take it again. Look that no lamp or window shines on the face, and that no layer was turned between the photos.", 'Tap photo 3 and show me the corners.', 'Tap photos 1, 2 and 5 and show me the corners.', 'Remove photo 3', 'Photo 3: Put the four dots on the corners of the face', 'Photos 2 and 5 seem to show the same face. Is it so? Then remove one and add the face that is missing. If not, take both again.',
  'Now.', '1 turn back.', "3 turns back, just after R'.", 'Now, just after U.', '12 turns back, the cube you started with.', ...Object.values(NAMES), 'left', 'right', 'front', 'back', 'bottom', ...['Advanced', 'Beginner'].flatMap(w => ['this piece', 'these moves'].map(m => `${w} starts after ${m}.`)), 'the face of your photo in front, just as in the photo', 'Photo 2: The same face?']) if (!t.startsWith('IMG')) see('made by app.js', t); else if (!/הדפדפן/.test(T(t))) bad.add(t);
// index.html: every text between tags, and the labels
const html = file('../index.html').replace(/<script.*?<\/script>/gs, '').replace(/<head>.*?<\/head>/s, '');
for (const [, t] of html.matchAll(/>([^<>]*[A-Za-z]{2}[^<>]*)</g)) see('index.html', t.trim()); for (const [, t] of html.matchAll(/aria-label="([^"]+)"/g)) see('label', t);
// app.js: a string that is a text for the reader (a capital, a space or a full stop) and isn't in the table
const app = file('../src/app.js').replace(/^\s*\/\/.*$/gm, ''); for (const [, t] of app.matchAll(/(?<!\\)'([A-Z][a-z]+(?: [^'\\]*|[^'\\ ]*))'/g)) if (!/^Arrow|^Security|^(Now|English|Hold|Now hold)$/.test(t)) see('app.js', t.trim());
// a 2x2 has no middle square and no edges: nothing of the 3x3 app may be left (QA, 2026-12-27)
for (const f of ['index.html', 'src/app.js', 'src/words.js', 'src/he.js', 'src/guide.js', 'src/legal.js', 'src/notes.js']) for (const [t] of file('../' + f).matchAll(/.{0,40}(?:middle square|cent(?:re|er) square|אמצעי|white cross|second layer|3x3 cube|\b9 times).{0,20}/gi)) bad.add(`${f} still has: ${t}`);
for (const [k, v] of Object.entries(n)) console.log(`${String(v).padStart(6)}  ${k}`);
console.log([T('White-blue-red corner'), T('Step 1 of 3: First layer · 1 of 4 done'), T('Steps 2 and 3 · 41 turns'), T("3 turns back, just after R'.")].join('\n'));
console.log(bad.size ? [...bad].slice(0, 40).join('\n') + `\n${bad.size} WRONG` : 'all there'); process.exit(bad.size ? 1 : 0);
