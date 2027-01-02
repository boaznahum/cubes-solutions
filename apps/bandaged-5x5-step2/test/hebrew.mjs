// Is there Hebrew for everything the app can show or say?   node test/hebrew.mjs
// Every sentence, every step of every ready cube in both ways, the texts of index.html, and the texts in app.js.
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { readLater, readPage } from '../src/page.js';
import { about, ready } from '../src/bank.js';
import { script } from '../src/guide.js';
import { spokenHe } from '../src/he.js';
import { hebrew, missing, setLang, show } from '../src/words.js';
const here = f => new URL('../' + f, import.meta.url), read = f => fs.readFileSync(here(f), 'utf8'), { cases } = readPage(read('../../guides/bandaged-5x5/index.html')), later = readLater(read('../../guides/bandaged-5x5/index.html'), JSON.parse(read('../../guides/bandaged-5x5/algs.json')), read('../../guides/beginner-3x3/index.html'));
const texts = new Set(execFileSync('node', [fileURLToPath(here('build/voice_list.mjs'))], { encoding: 'utf8' }).trim().split('\n').map(l => l.split('\t')[1]));
for (const c of JSON.parse(read('cubes.json'))) {
  const cube = ready(c), a = about(cube, cases, later);
  texts.add(c.name).add(a.part === 2 ? `${a.down} tiles not in place · ${a.used.length} cases to play` : `Starts with step ${a.part} · ${a.used.length} case${a.used.length > 1 ? 's' : ''} to play`);
  for (const x of a.colours) texts.add(`${x.colour} ${x.cases.join(', ')}`);
  for (const way of ['learn', 'quick']) for (const s of script(cube, cases, way, 'bank', later)) {
    for (const t of [s.title, ...s.lines.map(l => l.text), ...s.acts.map(x => x.say || (typeof x === 'string' ? x : '')), ...(s.tries || []).flatMap(t => t.say)]) if (t && !s.sequence?.join(' ').includes(t)) texts.add(t);
    if (s.place?.part) { if (s.place.name) texts.add(`Step ${s.place.part}: ${s.place.name}`); texts.add(`Step ${s.place.part} in the guide`); }
    else if (s.place) texts.add(s.place.colour).add(s.place.number ? `Case ${s.place.number}` : `Face ${s.place.side + 1} of 4 · Dw ${s.place.dw + 1} of 4`);
  }
}
const html = read('index.html').replace(/<script[\s\S]*?<\/script>/g, '').replace(/<style[\s\S]*?<\/style>/g, '');
for (const [, t] of html.matchAll(/>([^<>]+)</g)) if (t.trim() && t.trim() !== '?') texts.add(t.trim());   // "?", the button of the help (#226), is the same in Hebrew
for (const [, t] of html.matchAll(/aria-label="([^"]+)"/g)) texts.add(t);
// the texts in app.js: whole sentences and button words in quotes
for (const m of read('src/app.js').matchAll(/'((?:[^'\\\n]|\\.)*)'|"((?:[^"\\\n]|\\.)*)"/g)) { const t = m[1] ?? m[2]; if (/^[A-Z][a-z']+( .*)?$/.test(t) && !/^(Arrow.*|Now|English|Look at case 2)$/.test(t)) texts.add(t); }
for (const t of ["Some stickers seem to be in wrong places. Like this, the cube can't be solved.", "Pink frames: at least one of these stickers is in a wrong place. Is one of them different on your cube? Tap it.", 'Is a sticker different on your cube? Tap it.', 'Analyzing your cube…', "This cube can't be solved: at least one square is wrong. Compare, and tap the wrong ones.", 'Is every square right? Then a piece of your cube was twisted or put in wrongly.', 'Look straight at the yellow face, and keep the face with the blue middle square at the bottom. Tap the picture that looks the same.', 'Careful: the layers at the yellow face are turned. Go by the middle squares, not by the tiles.', 'The yellow face on top. In front the blue middle square, with orange tiles above it.', 'Step 1 in the guide', 'Go on with step 1 in the guide', 'Picture 2', 'Advanced: after this case', 'Step by step: after this case', 'Cube 1', 'Edit', 'Save', 'Cancel', 'Delete', 'Delete this cube?', 'Yes, delete', 'No', 'Fast forward', 'Back to the start of the step. Twice: the previous step', 'There must be 25 squares of each colour. Now: 26 blue, 24 white.', 'red', 'orange', 'yellow', 'white', 'blue', 'green', 'Skip to step 2', 'Skip to step 3', 'Skip to step 4', 'The voice is loading …', 'Repeat', '1 more to go.', '3 more to go.', 'Reading photo 2 of 6…', 'Photo 2: Found', 'Now.', '1 turn back.', '2 turns back, just after Dw.', '9 turns back, the cube you started with.', "a.heic: this browser can't open the photo. Use a JPG or PNG.",
  'Photos 1 and 6 show the blue face, and the white face is missing. The middle square tells which face it is. Remove one and add the other.', 'Photos 1, 2, 5 and 6 show the blue and red faces, and the white and green faces are missing. The middle square tells which face it is. Remove the extra ones and add the missing ones.', 'Tap photo 3 and show me the corners.', 'Tap photos 1, 2 and 5 and show me the corners.', 'Photo 3: The same face?', 'Photo 3: Put the four dots on the corners of the face', 'Remove photo 3', 'There are more than six photos. Remove the extra ones with the trash icon.', 'The yellow face on top, the red face in front.', 'Case 6 in the guide', 'Go on with step 3 in the guide', 'Go on with step 5 in the guide', 'Go on with step 6 in the guide', 'Skip to step 5', 'Skip to step 6a', 'Skip to step 6c', 'Step 6b in the guide', 'The white face on top, the red face in front.', 'left', 'back', 'front', 'right', 'bottom']) texts.add(t);
// why a cube can't be solved (#77): each reason, and two together
{ const { reason } = await import('../src/analyse.js'), { ready } = await import('../src/bank.js'), fs = await import('node:fs'), b = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url)))[0], turn = (c, l) => { const v = l.map(id => c.colours[id]); l.forEach((id, i) => { c.colours[id] = v[(i + 1) % l.length]; }); }, C = ['U55', 'F15', 'R11'], E = ['F13', 'U53'], E2 = ['R13', 'U35'];
  for (const spoil of [c => turn(c, C), c => { turn(c, C); turn(c, C); }, c => turn(c, E), c => { turn(c, [E[0], E2[0]]); turn(c, [E[1], E2[1]]); }, c => { turn(c, C); turn(c, E); }]) { const c = ready(b); spoil(c); const r = reason([c]); if (!r) throw Error('no reason'); r.forEach(t => texts.add(t)); } }
let bad = 0;
const wrong = (what, t) => { bad++; console.log(what + ':', JSON.stringify(t)); };
setLang('he');
for (const t of texts) {
  const h = hebrew(t);
  if (missing.has(t)) wrong('no Hebrew', t);
  else if (/undefined|null|NaN/.test(h)) wrong('broken', `${t} -> ${h}`);
  else if (/[A-Za-z]{2,}/.test(h.replace(/(?<![A-Za-z])[UDFBLR]w(?![A-Za-z])|JPG|PNG|GitHub|a\.heic/g, '')) && !/\d/.test(t)) wrong('English left', `${t} -> ${h}`);
  if (/[A-Za-z]/.test(spokenHe(h)) && !/JPG|heic|GitHub|5x5|שלב 6[abc]/.test(h)) wrong('not spoken in Hebrew', `${t} -> ${spokenHe(h)}`);
  if (/(?<!\u2066[^\u2069]*)['](?=\W|$)/.test(show(t)) && /[UDFBLRudfblry]'/.test(show(t).replace(/\u2066[^\u2069]*\u2069/g, ''))) wrong('a move can turn round', show(t));
}
console.log(`${texts.size} texts, ${bad} without good Hebrew`);
process.exit(bad ? 1 : 0);
