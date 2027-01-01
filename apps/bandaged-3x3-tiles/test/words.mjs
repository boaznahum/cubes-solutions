// The app's words are those of the guide's page (#282): the names of the steps, which corner goes home in which step and where that is, the places on the way, the order of the loop and the circle, the sequences, and the sentences that the app took from the page.   node test/words.mjs [another copy of the page]
// It is a mistake too when the guide's words changed: then look at the app's sentence beside it (src/guide.js, src/lesson.js), change it if it must, and then this list. At the end every word of every one of them is changed once on a copy of the text, and each time the check must fail.
import { readFileSync } from 'node:fs';
import { SOLVED, anyCube, random } from './_solved.mjs';
import { LAYER, engine } from '../src/engine.js';
import { page, placeName } from '../src/guide.js';
import { CIRCLE, LESSONS, LOOP, lesson } from '../src/lesson.js';
import { pagesOf } from '../src/parts.js';
const file = process.argv[2] || new URL('../../../guides/bandaged-3x3-tiles/index.html', import.meta.url), SIGN = { amp: '&', lt: '<', gt: '>', quot: '"', nbsp: ' ', rarr: '→', larr: '←', uarr: '↑', prime: "'", rsquo: "'", lsquo: "'", ldquo: '"', rdquo: '"' };
const plain = t => t.replace(/&(\w+);/g, (m, n) => SIGN[n] ?? m).replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n)).replace(/[’‘′]/g, "'").replace(/[“”]/g, '"');
const guide = plain(readFileSync(file, 'utf8').replace(/^[\s\S]*<body[^>]*>/, '').replace(/<(script|style|svg)[\s\S]*?<\/\1>/g, '').replace(/<h[1-6][^>]*>/g, '\n## ').replace(/<(p|li|tr|td|figcaption|div|details|summary)\b[^>]*>/g, '\n').replace(/<[^>]+>/g, '')).split('\n').map(l => l.replace(/\s+/g, ' ').trim()).filter(Boolean).join('\n');
// ---- what the app says
const solved = SOLVED(), E = engine(solved), rnd = random(282), said = new Set(), titles = new Set(), homes = {}, stops = {}, rows = {}, at = p => placeName(p, 'en');
for (let i = 0; i < 300; i++) { const c = anyCube(rnd); for (const way of ['beginner', 'advanced']) for (const p of pagesOf(E, c, [{ way }])) {
  const { title, lines, then } = page(p, 'en'); titles.add(title); for (const [, t] of [...lines, ...then]) said.add(t);
  if (way === 'beginner' && p.pair && p.kind === 'begin') homes[p.sub] = [p.pair, at(p.to)]; if (way === 'beginner' && p.goal && p.sub && p.kind === 'loop' && p.goal !== E.homeOf(p.before, p.pair)) (stops[p.sub] ||= [p.name]).push(at(p.goal)); if (way === 'beginner' && p.pair && p.moves.length && p.kind === 'home') rows[p.sub] = p.moves.join(' ');
} }
for (const n of LESSONS) for (const p of lesson(n, E, solved)) p.says.forEach(s => said.add(s.t[0]));
// ---- what must be on the page: [the app's words, the guide's]
const need = [], wrong = [];
for (const t of titles) if (/straight home$/.test(t)) need.push([t, 'one corner after the other goes straight home']); else if (/^Step [1-3]: |^Step 1\.\d: /.test(t) && !/top circle/.test(t)) need.push([t, `## ${t}\n`]); else if (/^Step 2\.\d: /.test(t) && !/: the (loop|top circle)/.test(t)) need.push([t, `## ${t.replace(': ', ': the ')} corner\n`]); else if (/^Step 2\.\d\.\d: (the loop|the top circle)$/.test(t)) need.push([t, `## ${t}, to the temporary destination\n`]); else if (/^Step 2\.\d\.\d: home$/.test(t)) need.push([t, `## ${t.replace('home', 'from there to its home')}\n`]); else if (/^Step 2\.\d\.\d: /.test(t)) need.push([t, `## ${t}\n`]);
for (const [sub, [pair, home]] of Object.entries(homes)) need.push([`${sub}: ${pair}, home ${home}`, sub === '3' ? `the ${pair} corner is home, ${home}, and the cube is solved.` : `Step ${sub}: the ${pair} corner goes home, ${home}.`]);
for (const [sub, [name, ...l]] of Object.entries(stops)) for (const place of new Set(l)) need.push([`${sub}: the ${name} brings it ${place}`, `${name === 'top' ? 'the top circle' : 'the loop'} brings it to the temporary destination, ${place}.`]);
const round = (l, k = l.length) => l.slice(0, k).concat(l[0]).map(at).join(' → ');
need.push(['the way of the loop (lesson)', round(LOOP)], ['the loop, its letters', `do the loop, ${LAYER.loop}, again and again`], ['the top circle, its letters', `do the top circle, ${LAYER.top}, until the corner is home`]);
for (const [sub, row] of Object.entries(rows)) need.push([`${sub}: ${row}`, row]);
CIRCLE.slice(1).forEach(x => need.push([`the top circle goes through ${at(x)}`, `\n${at(x)}\n`]));
/** The sentences: [the app's, the guide's that it was taken from] */
for (const [mine, its] of [
  ['A tile is one coloured plate on it.', 'A tile is one coloured plate on the cube'], ['A long tile covers two squares.', 'a small tile covers one square, a long tile covers two'], ['A long tile joins the two pieces under it', 'A long tile joins the two pieces under it.'],
  ['White on top, blue in front, orange on the right.', 'White on top, blue in front, orange on the right.'], ['never change their face.', 'they never change their face.'], ['red, the left; green, the back; yellow, the bottom.', 'red is on the left, green at the back, yellow at the bottom.'],
  ['The red and the yellow centre are stuck together.', 'The red and the yellow centre are stuck together.'], ['So the red and the yellow face never turn.', 'so the red and the yellow face never turn.'],
  ['The cube is ready: step 1 is finished.', 'Step 1 is finished, the cube is ready.'], ['Orange on top, white in front, blue on the right.', 'Orange on top, white in front, blue on the right.'], ['The single corner stays there.', 'The single corner stays where it is'],
  ['Two places are not in the loop: bottom front right and bottom back left.', 'Only two corners are not in the loop: the grey ones, bottom front right and bottom back left.'], ['Goal: the four corners with red are home, in the bottom layer.', 'Goal: the four corners with red are home, in the bottom layer.'], ["The three corners without red don't matter yet.", "Doesn't matter: the three corners without red."],
  ['Its home is not in the loop. So the loop brings it top front left, and from there one sequence brings it home.', 'the home of this corner is not in the loop. So the loop brings it to a temporary destination, top front left, and from there one sequence brings it home.'],
  ['Only the three corners on top are left.', 'only the three corners on top are left.'], ['When one of them comes home, all three do.', 'when one of them comes home, all three come home.'], ['So look at one only.', 'You look at one corner only.'], ['once or twice.', 'That is once or twice.'], ['By Jaap Scherphuis.', 'By Jaap Scherphuis.'],
]) { need.push([mine, its]); if (![...said].some(t => t.includes(mine))) wrong.push(`the app doesn't say "${mine}" any more`); }
/** What of it isn't in this text */
const missing = text => need.filter(([, its]) => !`\n${text}\n`.includes(its));
for (const [mine, its] of missing(guide)) wrong.push(`not on the guide's page: "${its.trim()}"; the app: "${mine}"`);
// the proof: each word once wrong, on a copy of the text
let tries = 0; if (!wrong.length) for (const [, its] of need) { const words = its.split(/(\s+)/); words.forEach((w, i) => { if (!/\w/.test(w)) return; tries++; const other = words.map((x, j) => (i === j ? 'xx' : x)).join(''); if (!missing(`\n${guide}\n`.split(its).join(other)).length) wrong.push(`"${w}" changed in "${its.trim()}": nobody notices`); }); }
console.log(wrong.slice(0, 20).map(t => `WRONG ${t}`).join('\n') || `ok  ${need.length} names and sentences are those of the guide; ${tries} changed words, each was noticed`); process.exit(wrong.length ? 1 : 0);
