// The steps as data (src/script.js), on many mixed cubes in both ways: at the end all corners are home; the count never goes back; every sentence and title has its Hebrew one, and every sentence is said by somebody;
// a change of the way in the middle still solves it; the address of a cube gives the same cube back; "I'm lost" shows each look once.     node test/script.mjs [HOW_MANY]
import fs from 'node:fs';
import { arrows } from '../src/arrows.js';
import { HIDDEN } from '../src/flat.js';
import { short } from '../src/notation.js';
import { AXIS, CORNERS, dot, on, step, solved, nameOf, cap } from '../src/cube.js';
import { mix } from '../src/live.js';
import { alike, packed, unpacked } from '../src/pack.js';
import { change, first, inside, made } from '../src/parts.js';
import { SAY, called, history, pieceAt, script } from '../src/script.js';
import { GUIDE } from '../src/guide.js';
import { NAMES } from '../src/say.js';
import { leafPlace, look, rightLeaves } from '../src/see.js';
import { LESSONS, lesson } from '../src/lesson.js';
import { CLOSE, OPEN, act, way } from '../src/way.js';
import { ready } from '../src/bank.js';
import { T, page } from '../src/words.js';
import { sentences } from '../build/sentences.mjs';
import { he, spoken } from '../src/he.js';
const N = +process.argv[2] || 300, bad = {}, wrong = t => { bad[t] = (bad[t] || 0) + 1; }, texts = new Set(['Left', 'Right']), said = new Set(); let seed = +process.argv[3] || 11; const random = () => (seed = seed * 16807 % 2147483647) / 2147483647, pages = { beginner: 0, advanced: 0 };
const pieceIn = (c, place) => Object.keys(c.pose).find(q => q.startsWith('corner') && nameOf(cap(c.pose[q], q)) === place);
const home = c => { const at = Object.keys(c.pose).filter(q => q.startsWith('corner')).map(q => [q.slice(7), nameOf(cap(c.pose[q], q))]), all = at.every(([, p]) => p); if (!all) return false; const sides = new Set(at.map(([q, p]) => [...'UDFBLR'].map(f => +q.includes(f)).join('') + p)); return sides.size === 8; };
const together = c => { const at = Object.fromEntries(Object.keys(c.pose).filter(q => q.startsWith('corner')).map(q => [nameOf(cap(c.pose[q], q)), q.slice(7)])); return [...'UDFBLR'].every(f => { const four = Object.keys(at).filter(p => p.includes(f)).map(p => at[p]); return [...'UDFBLR'].some(s => four.length === 4 && four.every(q => q.includes(s))); }); };      // around each face the four corners have one side in common
/** The colour that all four corners of this face have: the home of its star. */
const common = (see, f) => [...'WYBGRO'].find(c => CORNERS.map(nameOf).filter(p => p.includes(f)).every(p => [...p].some(x => see[`${p}.${x}`] === c)));
// the arrow of a turn or a twist goes round its corner the way the piece goes in the model, and its middle is on the corner's axis
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
for (const kind of ['turn', 'twist']) for (const c of CORNERS.map(nameOf)) for (const back of ['', "'"]) {
  const what = (kind === 'twist' ? c.toLowerCase() : c) + back, pts = arrows({ kind, what }, [.39, .37, .84])[0], open = step(solved(), OPEN).next, after = step(open, { kind, what }).next, axis = pts.axis, piece = pieceIn(open, c), point = [1, .2, 0];
  const goes = Math.sign(dot(axis, cross(on(open.pose[piece], point), on(after.pose[piece], point)))), middle = [0, 1, 2].map(i => pts.reduce((s, p) => s + p[i], 0) / pts.length), drawn = Math.sign(pts.slice(1).reduce((s, p, i) => s + dot(axis, cross(pts[i].map((v, k) => v - middle[k]), p.map((v, k) => v - middle[k]))), 0));
  if (!goes || goes !== drawn) wrong(`the arrow of ${what} goes the other way`);
}
/** The words of a page against its movements: which way, which corner, the whole puzzle or not. */
const PLACE = { ULF: 'top front left', ULB: 'top back left', URF: 'top front right', URB: 'top back right', DLF: 'bottom front left', DRF: 'bottom front right', DLB: 'bottom back left', DRB: 'bottom back right' };
const says = (s, what) => {
  const page = s.acts.map(a => a.say || a).join(' ');
  for (const { move: m, say } of s.acts.filter(a => a.move)) {
    const no = why => wrong(`${what}: "${say}" is said and the movement is ${m.kind} ${m.what}: ${why}`), t = m.kind === 'all' ? page : say, ways = t.match(/(anti)?clockwise/g) || [], way = m.kind === 'all' ? m.what > 0 ? 'anticlockwise' : 'clockwise' : m.what.endsWith("'") ? 'anticlockwise' : 'clockwise', where = Object.entries(PLACE).filter(([, p]) => say.includes(p) && !say.includes(`goes to the ${p}`));
    if (m.kind === 'hold') { if (!/^(y2?: t|T)urn the whole puzzle/.test(say) || /^y/.test(say) && say.split(':')[0] !== { UR: 'y', UB: 'y2' }[m.what]) no('the whole puzzle'); continue; }
    if (say.startsWith('Turn the whole') || ways.some(w => w !== way)) no('another way'); if (m.kind === 'all' && !(/every corner/i.test(page) && ways.length)) no('every corner'); if (m.kind === 'twist' && !/^[fr]'?:/.test(say) && !(/^(Twist|This corner)/.test(say) && ways.length)) no('a twist');
    const letter = say.match(/^([RLBFfr]'?):/)?.[1]; if (letter && letter !== short(m)) no('another letter'); if (m.kind === 'turn' && !letter && !(/^(Up|Down)[:.]/.test(say))) no('a turn'); if (where.some(([c]) => c !== m.what.replace("'", '').toUpperCase())) no('another corner');
    const go = say.match(/^(Right|Left) (up|down)/)?.[0]; if (go && called(m) !== go) no('another turn'); if (/^(Up|Down):/.test(say) && called(m) !== say.split(':')[0]) no('Up and Down');
  }
};
/** Every face of the closed cube has one colour: read from the 38 matrices, not with look(). */
const oneColour = c => !c.open && [...'UDFBLR'].every(x => new Set(Object.keys(c.pose).filter(q => GUIDE.pieces[q].colours.includes(x)).map(q => on(c.pose[q], AXIS[x]).map(Math.round).join())).size === 1), runs = {};
/** Step 2: is it true what a page says and shows about the stars? Counted from the cube itself: a star is in place when it lies between four corners with its colour. */
const starsSay = (s, what) => {
  const F = [...'UDFBLR'], good = c => { const see = look(c); return F.filter(f => common(see, f) === see[f]); }, at = (c, q) => F.find(f => pieceAt(c, f) === q), no = why => wrong(`${what}: "${s.title}": ${why}`), colourAt = (c, f) => look(c)[f];
  let c = s.cube, marks = s.before; const four = c => F.filter(f => { const l = marks.filter(m => m.badge === 'safe').map(m => at(c, m.star)); return !l.includes(f); });
  const signs = () => { for (const m of marks.filter(m => m.badge)) { const in4 = good(c).includes(at(c, m.star)); if (m.badge === 'no' ? in4 : m.badge === 'yes' && !in4) no(`a ${m.badge} on a star that is ${in4 ? '' : 'not '}in place`); } }; signs();
  for (const a of s.acts) {
    if (a.marks) marks = a.marks; if (a.move) c = step(c, a.move).next; const t = a.say || a, n = good(c).length, name = /(?:The|star,|the) (?:opposite star, )?(white|yellow|blue|green|red|orange)/.exec(t)?.[1], home = name && good(c).some(f => NAMES[colourAt(c, f)] === name); if (a.marks || a.move) signs();
    if (/^The .* is in place( already)?[.:]|^Exactly one/.test(t) && !home) no(`"${t}" is not so`); if (t === SAY.already.stars && n !== 6 || t === SAY.noStar && n) no(`"${t}" is not so`); if (t === SAY.six && n !== 6) no(`"${t}" is not so`); if (t === SAY.none4 && n !== 2 || (t === SAY.now4 || t.startsWith('Exactly one')) && n !== 3) no(`"${t}": ${n} stars are in place`);
    if (t.startsWith('Exactly one') && four(c).filter(f => good(c).includes(f)).length !== 1) no('not one of the four');
    const f = marks.filter(m => m.badge === 'safe').map(m => at(c, m.star)).sort().join('');
    if (t === SAY.safe.D && f !== 'D' || t === SAY.safe.all && f !== 'DLR' || [SAY.turnto.LR, SAY.held.LR].includes(t) && f !== 'LR') no(`"${t}" and the locks are at ${f}`); if ([SAY.turnto.D2, SAY.held.D2].includes(t)) { const g = good(c); if (!['L', 'R', 'D'].every(x => g.includes(x)) || common(look(c), 'U') !== look(c).B) no(`"${t}" is not so`); }
    if (t === SAY.facing && at(c, pieceAt(c, F.find(f => look(c)[f] === 'W'))) !== { U: 'D', D: 'U', F: 'B', B: 'F', L: 'R', R: 'L' }[F.find(f => common(look(c), f) === 'W')]) no('white is not opposite its home');
  }
  if (JSON.stringify(marks) !== JSON.stringify(s.marks) && !(s.turn.length && !s.acts.at(-1).marks && s.marks.every(m => m.place || marks.some(x => (x.piece || x.ids) === (m.piece || m.ids))))) no('the last sentence leaves other outlines than the page');
  if (s.sequence?.length === 10) {      // what the arrows say before the ten moves is what the stars do; the reader's star has the first arrow and ends at home; a broken arrow: that star is not said to come home; the locks before it: these stars stay
    const trips = s.acts.find(x => x.flies?.length === 3)?.flies || [], pink = s.marks.find(m => m.colour === 'orange')?.piece, cyan = s.marks.find(m => m.place)?.place; tens++;
    if (trips.length !== 3 || trips.some(([a, b]) => pieceAt(s.after, b) !== pieceAt(s.cube, a)) || F.filter(f => pieceAt(s.after, f) !== pieceAt(s.cube, f)).length !== 3 || pink && (trips[0][0] !== at(s.cube, pink) || trips[0][2] || at(s.after, pink) !== cyan)) no("the arrows of the stars don't say what the moves do");
    if ((good(s.after).length === 6) !== s.acts.some(a => a.say === SAY.six)) no('six stars, and it says something else'); if (trips.some(x => x[2]) !== !!(pink && good(s.after).length < 6)) no('broken arrows and what is said');
  }
}; let tens = 0;
const run = (steps, what) => {
  for (const s of steps.filter(s => s.stage === 'intro')) { texts.add(s.title); for (const x of s.acts) { texts.add(x.say || x); said.add(x.say || x); } } steps = steps.filter(s => s.stage !== 'intro');      // the introduction has a solved puzzle of its own: is it true what it says: lesson.mjs
  let count = 0, stage = '', cube = steps[0].cube;
  for (const s of steps) {
    if (!alike(cube, s.cube)) wrong(`${what}: a step doesn't begin where the last one ended`); cube = s.turn.reduce((c, m) => step(c, m).next, s.cube); if (!alike(cube, s.after)) wrong(`${what}: after`);
    if (s.stage !== stage) { stage = s.stage; count = 0; }
    if (s.stage === 'stars') starsSay(s, what);
    if (s.stage === 'leaves' && s.count !== null && !s.over) {
      const away = s.acts.includes(SAY.leaf.away.home), see = look(s.after), all = rightLeaves(see), says = k => s.acts.some(a => Object.values(SAY.leaf.more)[k] === a), here = s.cube, orange = l => l.filter(m => m.colour === 'orange').map(m => m.piece), cyan = (l, c) => l.filter(m => m.colour === 'cyan').map(m => m.piece || pieceAt(c, m.place));
      if (s.title === 'Which leaf?' && orange(s.marks).some(q => rightLeaves(look(here)).includes(leafPlace(here, q)))) wrong(`${what}: the leaf in question is right already`);
      for (const f of orange(s.marks).map(q => leafPlace(s.after, q))) { if (s.sequence && !away && !all.includes(f)) wrong(`${what}: the leaf didn't come to its place`); if (!s.sequence && !/^(U|DRF|DLF|DRB|DLB)/.test(f)) wrong(`${what}: after the hold the leaf is at ${f}`); }
      if (s.sequence) { const flies = s.acts.find(x => x.flies)?.flies || []; if (flies.length !== orange(s.marks).length || flies.some(([a, b]) => (flies.length === 3 ? leafPlace(s.after, a) !== leafPlace(s.cube, b) : leafPlace(s.after, a).split(':')[0] !== leafPlace(s.cube, b).split(':')[0] || cyan(s.before, s.cube)[0] !== b))) wrong(`${what}: the arrows of the leaves don't say what the moves do`); }
      if (s.sequence) { const up = all.length - rightLeaves(look(s.cube)).length, round = s.part === 'The last corner: wrong order'; const kind = round ? 'round' : away ? 'away' : 'store'; runs[kind] = 1 + (runs[kind] || 0); if (!round && !away && (says(0) !== (up === 2) || says(1) !== (up === 3) || s.acts.includes(SAY.leaf.left) !== (up < 1))) wrong(`${what}: ${up} leaves more, and the sentence says something else`); if (round && up !== 3) wrong(`${what}: round brings ${up}`);
        if (!round && cyan(s.marks, s.after)[0] !== orange(s.marks)[0]) wrong(`${what}: the leaf is not in the outlined place at the end`); if (s.acts.filter(a => a.move).length !== s.sequence.length) wrong(`${what}: the title has other moves`); }
      for (const [c, faces, when] of [[s.cube, s.shows || HIDDEN, 'before'], [s.after, s.shows || HIDDEN, 'after']]) for (const q of orange(s.marks)) { const f = leafPlace(c, q).split(':')[1]; if (HIDDEN.includes(f) && !faces.includes(f)) wrong(`${what}: "${s.title}", ${when}: a leaf is on a hidden face and nobody sees it`); }
      const shown = q => s.colour3(q); if ([...orange(s.marks), ...cyan(s.before, s.cube)].some(q => !shown(q))) wrong(`${what}: "${s.title}": an outlined piece is grey`);
    }
    if (s.count !== null) { if (s.count < count - 3) wrong(`${what}: the count goes back`); count = s.count; }
    says(s, what);
    texts.add(s.title); for (const a of s.acts) { const t = a.say || a; if (typeof t !== 'string') wrong(`${what}: no sentence in "${s.title}"`); texts.add(t); said.add(t); }
    for (const m of [...s.marks, ...s.before, ...s.acts.flatMap(a => a.marks || [])]) if (!m.piece && !m.place && !(m.star && m.badge && m.ids)) wrong(`${what}: an outline of nothing in "${s.title}"`);
    for (const [k, a] of s.acts.entries()) for (const [word, colour] of [['highlighted in cyan', 'cyan'], ['highlighted in pink', 'orange']]) if ((a.say || a).includes(word)) { const now = (a.marks || s.acts.slice(0, k).findLast(x => x.marks)?.marks || s.before), m = now.find(x => x.colour === colour), then = s.acts.slice(0, a.marks ? k : k + 1).filter(x => x.move).reduce((c, x) => step(c, x.move).next, s.cube); if (!m || colour === 'cyan' && now.some(x => x.piece === pieceAt(then, m.place))) wrong(`${what}: "${word}" is said and not to be seen`); }
    s.turn.forEach(m => texts.add(called(m)));
    if (s.stage === 'stars') for (const [when, marks, c] of [['before', s.before, s.cube], ['at the end', s.marks, s.after], ['while it is said', s.acts.find(a => a.say?.startsWith('All 4 corners'))?.marks || [], s.cube]]) { const to = marks.find(m => m.place?.length === 1), star = marks.find(m => m.piece?.startsWith('star')); if (!to) continue; const see = look(c), f = [...'UDFBLR'].find(x => pieceAt(c, x) === star.piece); if (common(see, to.place) !== see[f]) wrong(`${what}: "${s.title}", ${when}: the outlined home is not the one of the star`); }
  }
  if (steps.some(s => s.none)) wrong(`${what}: no answer`); if (!steps.at(-1).solved || !steps.at(-1).end || !oneColour(cube)) wrong(`${what}: the cube is not solved`);
};
for (const rare of ["URB'_ulb_drb_DLB'_urf_ulb_ULF'_ulb'_DLB'_DRB'_DRF_ULB'_drb_URF_urb'_dlf_urf'_URB_DRF'_URB'_DRB'_DLB'_URB'_DRB_ulb'_URF'_DRB_urf_ULF'_DRF'~UF~1",      // the corner of a wrong leaf is held right already
  "ULF'_ULB_ULF_ULB'_URB'_URF_URB_URF'_ULF'_ULB_ULF_ULB'_URB'_URF_URB_URF'_URB'_URF_URB_URF'_ULF'_ULB_ULF_ULB'_DLF'_DLB_DLF_DLB'_ULB'_ULF_ULB_ULF'~LU~1",      // every wrong star opposite its own face, and held right already
  "drf_URB_ULF'_DLB_ulf'_drf_DRB'_DRF'_urf_dlf'_ULB'_URF_ULF'_DRF_ULB_DLF'_DRB'_URF_ULF_DRF_ULB'_dlf'_DRB'_URB'_ulf~UF~1"]) run(script(unpacked(rare), 'beginner'), 'beginner');      // a leaf at its own corner, held right already
// the ready cubes, held at the first star moves as they have to be: then nothing is turned, and the page says "You hold it right"
for (const c of JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url), 'utf8'))) { const x = way(ready(c)).find(x => x.step === 'stars'); if (x) run(script(x.answer.acts.length === 11 ? step(x.before, act(x.answer.acts[0])).next : x.before, 'beginner'), 'held right'); }
for (let n = 0; n < N; n++) {
  let cube = n ? [OPEN, ...mix(3 + n % 30, random)].reduce((c, m) => step(c, m).next, solved()) : solved(); if (n % 2 && n > 1) cube = step(cube, CLOSE).next;
  if (!alike(cube, unpacked(packed(cube)))) wrong('packed');
  for (const way of ['beginner', 'advanced']) { const steps = script(cube, way, { from: ['bank', 'scramble', 'hand', 'photos'][n % 4] }); pages[way] += steps.length; run(steps, way); const looks = history(steps, steps.length - 1).map(h => packed(h.cube)); if (looks.some((l, i) => l === looks[i - 1])) wrong('lost: the same look twice'); for (const h of history(steps, steps.length - 1)) { const s = steps[h.on.step], c = s.turn.slice(0, h.on.done).reduce((c, m) => step(c, m).next, s.cube), next = steps[h.on.step + 1]; if (!alike(c, h.cube) || h.on.done === s.turn.length && next && !next.turn.length) wrong('lost: goes on from another look, or from an earlier page than needed'); } if (looks.at(-1) !== packed(cube)) wrong("lost: it doesn't end with the cube of the start"); }
  let parts = [first(cube, 'beginner')], at = 0, way = 'beginner';
  for (let k = 0; k < 3; k++) { const steps = made(parts, 'bank'); at += Math.floor(random() * (steps.length - at)); const s = steps[at], done = Math.floor(random() * (s.turn.length + 1)); way = way === 'beginner' ? 'advanced' : 'beginner'; const to = change(parts, 'bank', at, inside(s, done), way); parts = to.parts; const now = made(parts, 'bank'); at = to.go ?? at; if (!now[at]) wrong('change: the place is gone'); run(now, 'change'); }
}
for (const name in LESSONS) { texts.add(LESSONS[name][0]); for (const s of lesson(name)) { [s.title, `Page 2 of ${lesson(name).length}`].forEach(t => texts.add(t)); for (const a of s.acts) { texts.add(a.say || a); said.add(a.say || a); } } }      // is it true what they say: lesson.mjs
const list = sentences(), clip = new Set(list), silent = [...said].filter(t => !clip.has(t)); if (silent.length) console.log(`not in the list for the voice: ${silent.join(' | ')}`);
const badly = list.filter(t => he(t)).map(t => spoken(he(t) || '-')).filter(t => /[^א-ת\u05b0-\u05bc .,:!?()]/.test(t) || !t.trim()); if (badly.length) wrong(`the Hebrew voice can't say: ${badly.join(' | ')}`);
if (N >= 3000) { const idle = list.filter(t => !said.has(t) && ![SAY.already.leaves, SAY.names.chart, SAY.names.stroke].includes(t) && !/^Hold it with/.test(t)); if (idle.length) wrong(`in the list for the voice, but never said: ${idle.join(' | ')}`); }
const flat = o => Object.values(o).flatMap(v => (typeof v === 'string' ? [v] : typeof v === 'object' ? flat(v) : [])), never = flat(SAY).filter(t => !said.has(t) && ![SAY.no, SAY.names.chart, SAY.names.stroke].includes(t));      // chart, stroke: under the pictures of the button Moves
JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url), 'utf8')).filter(c => !c.example).forEach(c => texts.add(c.name)); flat(SAY).forEach(t => texts.add(t));
const html = fs.readFileSync(new URL('../index.html', import.meta.url), 'utf8'), body = html.slice(html.indexOf('<body>'), html.indexOf('<script type="module">')).replace(/<script>.*?<\/script>|<!--.*?-->/gs, '').replace(/<(\w+)[^>]* data-own[^>]*>.*?<\/\1>/gs, '');
for (const [, t] of body.matchAll(/>([^<>]*[A-Za-z][^<>]*)</g)) texts.add(t.trim()); for (const [, t] of body.matchAll(/aria-label="([^"]+)"/g)) if (t !== 'Menu') texts.add(t);
for (const f of ['app', 'draw', 'free']) for (const [, t] of fs.readFileSync(new URL(`../src/${f}.js`, import.meta.url), 'utf8').matchAll(/\bT\((?:[^()]*\? )?'((?:[^'\\]|\\.)+)'/g)) texts.add(t.replace(/\\n/g, '\n'));
['Introduction · 2 of 16', 'Step 2 of 3: The stars · 3 of 6 done', 'Steps 2 and 3: stars, leaves · 19 turns', 'White star', 'Skip to Step 2', 'Skip to Step 3', 'Skip to the end', 'Steps 1 to 3: corners, stars, leaves · 60 turns', 'Step 3 of 3: The leaves · 21 of 24 done', 'Yellow-orange leaf', 'Advanced starts after this leaf.', 'Beginner starts after this leaf.', '1 move back, just after Up.', '3 moves back, just after a twist.', 'Step 1 of 3: The corners · 2 of 4 done', 'Step 1 of 3: The corners', 'Step 2 in the guide', 'White-red corner', 'Step 3: leaves · 2 turns', 'Step 3: leaves · 1 turn', 'Now.', 'Now, just after Right down.', '1 move back, just after the turn to the left.', '9 moves back, the cube you started with.'].forEach(t => texts.add(t));
// from six photos: album.js and app.js
['Tap: show the corners', 'Found', 'Take it again', 'The same side?', 'Photo 2: Found', 'Remove photo 2', 'Tap photo 2 and show me the corners.', 'Tap photos 1, 2 and 6 and show me the corners.', '1 more to go.', '3 more to go.', 'There are more than six photos. Remove the extra ones with the trash icon.', 'Waiting for your photos…', 'Analyzing your cube…', 'Reading photo 2 of 6…', 'Photos 1 and 6 show the same side. Remove one of them, and add the side that is missing.', "a.heic: this browser can't open the photo. Use a JPG or PNG.",
  ...['', ' Photo 2 fits least: remove it and take it again.', ' Photos 3 and 4 fit least: remove them and take them again.'].map(t => `The six photos don't fit together.${t} Look that no lamp or window shines on the side, and that nothing was turned between the photos.`), 'Cube 2', 'The cube from your photos', 'Hold it so that the side in photo 1 is in front, the same way up. You see the front, the top and the left.', 'Hold it so that the side in photo 1 is in front, the same way up. Which one is yours?'].forEach(t => texts.add(t));
texts.delete('&nbsp;'); texts.delete('star'); texts.delete(', the cube you started with');
page.lang = 'he'; ['every corner was twisted half a click', 'every corner was twisted back half a click', 'the turn to the left', 'the whole puzzle was turned'].forEach(t => { texts.delete(t); texts.add(`2 moves back, just after ${t}.`); });
for (const t of [...texts]) if (/^[RLBFfry2' ]+$/.test(t)) texts.delete(t);      // the letters of moves are the same in both languages
const none = [...texts].filter(t => !/^([RLBFfr]'?|y2?)$/.test(t)).filter(t => { const h = T(t); return !/[א-ת]/.test(h) || /[A-Za-z]{3,}/.test(h.replace(/GitHub|JPG|PNG|a\.heic/g, '').replace('Cookie', '')); });
console.log(`${N} cubes: pages ${Math.round(pages.beginner / N)} beginner, ${Math.round(pages.advanced / N)} advanced; ${texts.size} texts; ${tens} times the star moves; leaves: ${JSON.stringify(runs)}`);
if (none.length) wrong(`no Hebrew for: ${none.join(' | ')}`); if (N >= 100 && never.length) wrong(`never said: ${never.join(' | ')}`);
for (const [t, n] of Object.entries(bad)) console.log(`WRONG ${n} times: ${t}`); process.exit(Object.keys(bad).length ? 1 : 0);
