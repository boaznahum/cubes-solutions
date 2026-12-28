// Hebrew: does every text that the page can show have its Hebrew, and is nothing left in English?   node test/hebrew.mjs
// Sentences (he.js), the headings of 60 whole solutions, what is said of a wrong cube, and the texts of index.html and app.js.
import fs from 'node:fs';
import { HE, he, shown, spoken } from '../src/he.js';
import { T, page } from '../src/words.js';
import { sentences } from '../build/voice_list.mjs';
import { readPage } from '../src/page.js';
import { simple } from '../src/simple.js';
import { STAGES, held, script } from '../src/guide.js';
import { CELLS, Cube, SOLVED } from '../src/cube.js';
import { back, real } from '../src/colours.js';
import { NAMES, legal } from '../src/legal.js';
import { about, ready } from '../src/bank.js';
page.lang = 'he';
const file = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), { cases } = readPage(file('../../../guides/beginner-3x3/index.html')), bad = new Set(), n = {};
/** English left over: any Latin letter that is no move and no L of a shape. */
const left = t => t.replace(/[\u2066\u2069]/g, '').replace(/JPG|PNG|GitHub|3x3/g, '').replace(/(?<![A-Za-z])[UDFBRLxy]['2]?(?![A-Za-z0-9])/g, '').match(/[A-Za-z]+/);
const see = (what, t) => { n[what] = (n[what] || 0) + 1; const h = T(t); if (h === t && /[A-Za-z]{2}/.test(t) || left(h) || /undefined|null|NaN/.test(h)) bad.add(`${what}: ${t} -> ${h}`); };
const all = sentences(cases);
for (const t of all) {
  see('sentence', t); const h = he(t); if (!h) { bad.add('no Hebrew: ' + t); continue; }
  const points = /[\u05b0-\u05bc\u05c1\u05c2]/, said = spoken(h);
  if (/[A-Za-z0-9'"]/.test(said)) bad.add('spoken: ' + said);
  // the same colours in both languages; pink is the outline
  const inEn = [...t.replace(/: pink\.$/, '').matchAll(/white|yellow|blue|red(?!s)|green|orange/gi)].map(m => m[0].toLowerCase()), HEB = { white: /לבנ|לבן/g, yellow: /צהוב/g, blue: /כחול/g, red: /אדומ|אדום/g, green: /ירוק/g, orange: /(?<!ב)כתומ|(?<!ב)כתום/g };
  for (const [c, re] of Object.entries(HEB)) { const a = inEn.filter(x => x === c).length, b = (shown(h).match(re) || []).length; if (!!a !== !!b) bad.add(`other colours: ${t} -> ${shown(h)}`); }
  if (points.test(shown(h))) bad.add('the subtitle has points: ' + t);
  for (const w of h.match(/[\u0590-\u05ff]+/g) || []) if (w.length > 2 && !points.test(w)) bad.add(`no points: ${w} in ${t}`);
  if (t.length > 4 && (said.match(/[\u05b0-\u05bc]/g) || []).length > said.length / 4) bad.add('too many points for the voice: ' + said);
}
for (const t of Object.keys(HE)) if (!all.includes(t) && !/^[UDFBRL]['2]?\.$/.test(t)) bad.add('nobody says this any more: ' + t);
let seed = 7; const rnd = k => { seed = (seed * 48271) % 2147483647; return seed % k; }, mix = () => new Cube(SOLVED).turn(Array.from({ length: 25 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' '));
const both = { beginner: simple(cases), advanced: cases };
// every second cube has the cross or the layer of another colour already
const begun = (c, k) => (k % 2 ? turnedTo(script(held(c), cases, 'advanced', { base: 'W' }), k) : c), turnedTo = (steps, k) => real(steps[steps.findIndex(s => s.stage === ['corners', 'middle'][(k >> 1) % 2])].cube, 'YBRGO'[(k >> 2) % 5]);
for (let k = 0; k < 60; k++) for (const way of ['beginner', 'advanced']) for (const s of script(begun(mix(), k), both[way], way, { from: ['photos', 'bank', 'scramble'][k % 3] })) {
  if (!s.sequence) see('heading', s.title); if (s.name) see('name', s.name); if (s.sum) see('part', s.sum);
  const [i, name] = STAGES[s.stage] || []; if (i) { see('where', `Step ${i} of 6: ${back(name, s.base)}${s.count === null ? '' : ` · ${s.count} of 4 done`}`); see('link', `Step ${i} in the guide`); }
}
for (const c of JSON.parse(file('../cubes.json'))) { see('ready cube', c.name); see('about', about(ready(c), both.beginner)); }
for (let k = 0; k < 400; k++) { const c = mix(), a = () => { let id; do id = CELLS[rnd(54)]; while (id.slice(1) === '22'); return id; }; for (let i = rnd(3); i >= 0; i--) { const [x, y] = [a(), a()]; [c.colours[x], c.colours[y]] = rnd(2) ? [c.colours[y], c.colours[x]] : [c.colours[x], 'WYBRGO'[rnd(6)]]; } const r = legal(c.colours); if (!r.ok) see(r.unsolvable ? 'not solvable' : 'wrong cube', r.why + (r.unsolvable ? '' : ' Compare, and tap the wrong squares.')); }
const c = mix(); for (const moves of ['R U', "F L'"]) { const w = c.copy().turn(moves).colours; for (const [x, y] of [['U23', 'R12'], ['F12', 'U32']]) { const t = { ...w }; [t[x], t[y]] = [t[y], t[x]]; const r = legal(t); if (!r.ok) see('not solvable', r.why); } }
for (const t of ['Skip to step 2', '6 more to go.', '1 more to go.', 'Reading photo 2 of 6…', 'Photo 3: Found', 'Photo 3: Take it again', 'Cube 2', "IMG_1.HEIC: this browser can't open the photo. Use a JPG or PNG.", 'Photos 1 and 6 show the red face, and the blue face is missing. The middle square tells which face it is. Remove one and add the other.', 'Photos 1, 2, 5 and 6 show the red and white faces, and the blue and green faces are missing. The middle square tells which face it is. Remove the extra ones and add the missing ones.', 'Remove photo 3', 'Tap photo 3 and show me the corners.', 'Tap photos 1, 2 and 5 and show me the corners.', 'Photo 3: The same face?', 'Photo 3: Put the four dots on the corners of the face',
  "The six photos don't fit together. Photo 3 fits least: remove it and take it again. Look that no lamp or window shines on the face, and that no layer was turned between the photos.", "The six photos don't fit together. Photos 2 and 5 fit least: remove them and take them again. Look that no lamp or window shines on the face, and that no layer was turned between the photos.", "The six photos don't fit together. Look that no lamp or window shines on the face, and that no layer was turned between the photos.",
  'Now.', '1 turn back.', "3 turns back, just after R'.", 'Now, just after U.', '12 turns back, the cube you started with.', ...Object.values(NAMES), 'left', 'right', 'front', 'back', 'bottom', 'Hold it with', ...['Advanced', 'Beginner'].flatMap(w => ['this piece', 'these moves'].map(m => `${w} starts after ${m}.`)), 'the white face on top and the blue face in front', ...['Hold', 'Now hold'].flatMap(w => [['yellow', 'blue'], ['white', 'red'], ['orange', 'green']].map(([a, b]) => `${w} the cube with the ${a} middle square on top and the ${b} middle square in front. Which one is yours?`))]) if (!t.startsWith('IMG')) see('made by app.js', t); else if (!/הדפדפן/.test(T(t))) bad.add(t);
// index.html: every text between tags, and the labels
const html = file('../index.html').replace(/<script.*?<\/script>/gs, '').replace(/<head>.*?<\/head>/s, '');
for (const [, t] of html.matchAll(/>([^<>]*[A-Za-z]{2}[^<>]*)</g)) see('index.html', t.trim()); for (const [, t] of html.matchAll(/aria-label="([^"]+)"/g)) see('label', t);
// app.js: a string that is a text for the reader (a capital, a space or a full stop) and isn't in the table
const app = file('../src/app.js').replace(/^\s*\/\/.*$/gm, ''); for (const [, t] of app.matchAll(/(?<!\\)'([A-Z][a-z]+(?: [^'\\]*|[^'\\ ]*))'/g)) if (!/^Arrow|^Security|^(Now|English|Hold|Now hold)$/.test(t)) see('app.js', t.trim());
for (const [k, v] of Object.entries(n)) console.log(`${String(v).padStart(6)}  ${k}`);
console.log([T('White-blue-red corner'), T('Blue-red edge'), T('Step 3 of 6: Second layer · 1 of 4 done'), T('Steps 3 to 6 · 81 turns'), T("3 turns back, just after R'."), T('Photos 1, 2, 5 and 6 show the red and white faces, and the blue and green faces are missing.'), T('Photos 1 and 6 show the red face, and the blue face is missing.'), T('Tap photos 1, 2 and 5 and show me the corners.'), T("The six photos don't fit together. Photo 3 fits least: remove it and take it again. Look")].join('\n'));
console.log(bad.size ? [...bad].slice(0, 40).join('\n') + `\n${bad.size} WRONG` : 'all there'); process.exit(bad.size ? 1 : 0);
