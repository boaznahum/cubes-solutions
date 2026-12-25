// The page: photos, a scrambled or a ready cube -> check -> guiding. Everything runs in the browser.
import { onto, findFace, readFace } from './photos.js';
import { assemble } from './assemble.js';
import { NAMES, legal } from './legal.js';
import { Drawing, carried, placeOf } from './draw.js';
import { CELLS, Cube, SOLVED } from './cube.js';
import { readPage } from './page.js';
import { simple } from './simple.js';
import { changed } from './recipe.js';
import { SAY, STAGES, held, history, holding, matters, script } from './guide.js';
import { back as inColour, betterStart, startOf } from './colours.js';
import { Voice } from './voice.js';
import { about, ready } from './bank.js';
import { keepLasting, openLasting } from './lasting.js';
import { T, page as words, turnPage } from './words.js';

const $ = id => document.getElementById(id), KEEP = 'beginner-3x3', HEBREW = location.search === '?he', SCREENS = ['photos', 'bank', 'mix', 'corners', 'which', 'check', 'lost', 'guide'];
const screen = name => { SCREENS.forEach(s => { $(s).hidden = s !== name; }); $('tools').hidden = name !== 'guide'; $('lang').hidden = name !== 'photos' || !HEBREW; offer(); $('name').hidden = !['photos', 'corners'].includes(name); document.querySelector('main').classList.toggle('guiding', ['guide', 'lost'].includes(name)); scrollTo(0, 0); };
let noticed = '', told = '';
const say = t => { noticed = t; $('notice').textContent = T(t); $('notice').hidden = !t; }, hands = c => T(`the ${NAMES[c.see('U', 'U')]} face on top and the ${NAMES[c.see('F', 'F')]} face in front`);
const pause = ms => new Promise(r => setTimeout(r, ms));

// ---- the guide's page: the only place the cases come from. The beginner mode uses fewer of them (simple.js)
let rules = null;
const page = fetch('../../guides/beginner-3x3/index.html', { cache: 'no-cache' }).then(r => { if (!r.ok) throw new Error(r.status); return r.text(); }).then(html => {
  const p = readPage(html);
  rules = { beginner: simple(p.cases), advanced: p.cases };
  if (changed(p.words).length) say('The guide has changed. This page may not follow it yet.');
}).catch(() => say('The guide could not be read. Check your connection and open the page again.'));

// ---- 1. photos
let photos = [], open = null;                                      // photo: {img, small, q, sure}
async function add(file) {
  const im = new Image(), url = URL.createObjectURL(file);
  im.src = url;
  try { await im.decode(); } catch { throw new Error(`${file.name}: this browser can't open the photo. Use a JPG or PNG.`); } finally { URL.revokeObjectURL(url); }
  const c = document.createElement('canvas'), k = Math.min(1, 900 / Math.min(im.width, im.height));
  c.width = Math.round(im.width * k); c.height = Math.round(im.height * k);
  const g = c.getContext('2d', { willReadFrequently: true });
  g.drawImage(im, 0, 0, c.width, c.height);
  const p = { small: c, img: { data: g.getImageData(0, 0, c.width, c.height).data, w: c.width, h: c.height } };
  await pause(20);
  photos.push(Object.assign(p, findFace(p.img)));
}
function thumbs() {
  $('thumbs').replaceChildren(...photos.map((p, i) => {
    const b = document.createElement('button'), c = document.createElement('canvas'), s = document.createElement('span');
    c.width = 240; c.height = Math.round(240 * p.img.h / p.img.w);
    net(c, p); const state = !p.sure ? 'Tap: show the corners' : p.again ? 'Take it again' : 'Found'; s.textContent = T(state);
    b.className = p.sure && !p.again ? '' : 'bad'; b.setAttribute('aria-label', T(`Photo ${i + 1}: ${state}`)); b.append(c, s); b.onclick = () => corners(p);
    return b;
  }));
}
function net(c, p, dots) {
  const g = c.getContext('2d'), k = c.width / p.img.w;
  g.drawImage(p.small, 0, 0, c.width, c.height);
  g.strokeStyle = p.sure || dots ? '#00e08a' : '#ff4d4d'; g.lineWidth = Math.max(2, c.width / 160);
  for (let i = 0; i < 4; i++) for (const [a, b] of [[[i / 3, 0], [i / 3, 1]], [[0, i / 3], [1, i / 3]]]) { g.beginPath(); g.moveTo(...onto(p.q, ...a).map(v => v * k)); g.lineTo(...onto(p.q, ...b).map(v => v * k)); g.stroke(); }
  if (dots) for (const [x, y] of p.q) { g.beginPath(); g.arc(x * k, y * k, c.width / 28, 0, 7); g.fillStyle = 'rgba(0,224,138,.45)'; g.fill(); g.stroke(); }
}
function look() {
  photos.forEach(p => { p.again = false; });
  thumbs();
  const tell = t => { told = t; $('problem').textContent = T(t); }, list = a => a.map(c => NAMES[c]).join(' and ');
  if (photos.some(p => !p.sure)) return tell('Tap the red photos and show me the corners.');
  if (photos.length < 6) return tell(photos.length ? `${6 - photos.length} more to go.` : '');
  if (photos.length > 6) return tell('There are more than six photos. Tap the extra ones and remove them.');
  const r = assemble(photos.map(p => readFace(p.img, p.q)));
  if (r.error === 'twice') return tell(`Two photos show the ${list(r.twice)} face, and the ${list(r.missing)} face is missing. The middle square tells which face it is. Remove one and add the other.`);
  if (r.error) {
    photos.forEach((p, i) => { p.again = r.photos.includes(i); }); thumbs();
    return tell(`The six photos don't fit together.${r.photos.length ? ' The red ones fit least: tap them, remove them, and take them again.' : ''} Look that no lamp or window shines on the face, and that no layer was turned between the photos.`);
  }
  tell('');
  if (r.cubes.length === 1) return check(r.cubes[0], r.unsure);
  screen('which'); r.cubes = r.cubes.map(held);
  document.querySelector('#which .hold').textContent = hands(r.cubes[0]);
  $('cubes').replaceChildren(...r.cubes.map((cube, i) => { const b = document.createElement('button'), c = document.createElement('canvas'); c.className = 'cube'; b.setAttribute('aria-label', T(`Cube ${i + 1}`)); b.append(c); b.onclick = () => check(cube, []); return b; }));
  [...$('cubes').querySelectorAll('canvas')].forEach((c, i) => new Drawing(c).show(r.cubes[i]));
}
$('files').onchange = async e => {
  const files = [...e.target.files], bad = [];
  e.target.value = '';
  for (const [i, f] of files.entries()) { $('problem').textContent = T(`Reading photo ${i + 1} of ${files.length}…`); await pause(20); try { await add(f); } catch (x) { bad.push(T(x.message)); } thumbs(); }
  look();
  if (bad.length) $('problem').textContent = bad.join(' ');
};
function corners(p) {
  open = p; screen('corners');
  const c = $('big'); c.width = p.img.w; c.height = p.img.h; net(c, p, true);
  let held = -1;
  const at = e => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) * c.width / r.width, (e.clientY - r.top) * c.height / r.height]; };
  c.onpointerdown = e => { const [x, y] = at(e), d = p.q.map(q => Math.hypot(q[0] - x, q[1] - y)); held = d.indexOf(Math.min(...d)); c.setPointerCapture(e.pointerId); };
  c.onpointermove = e => { if (held < 0) return; p.q[held] = at(e); p.moved = true; net(c, p, true); };
  c.onpointerup = c.onpointercancel = () => { held = -1; };
}
$('cornersOk').onclick = () => { if (open.moved) { const f = findFace(open.img, open.q); if (f.sure) open.q = f.q; } open.sure = true; open.moved = false; screen('photos'); look(); };
$('remove').onclick = () => { photos = photos.filter(p => p !== open); screen('photos'); look(); };
$('whichBack').onclick = $('no').onclick = () => { screen('photos'); };

// ---- 2. Is this your cube? The reader can put a square right
const view = new Drawing($('checkCube'));
let cube = null, picked = null, unsure = [];
function check(c, hard = []) {                                       // held as at the start of the guiding; the squares that were hard to read go with it
  const moves = holding(c, startOf(c, lastWay())), now = new Cube(Object.fromEntries(CELLS.map(id => [id, id]))).turn(moves).colours;
  cube = c.copy().turn(moves); unsure = CELLS.filter(id => hard.includes(now[id])); picked = null;
  document.querySelector('#check .hold').textContent = hands(cube);
  screen('check'); checked();
}
function checked() {
  const r = legal(cube.colours), marks = r.ok ? unsure : r.squares;
  view.show(cube, picked ? [{ ids: [picked], colour: 'cyan' }] : marks.length ? [{ ids: marks, colour: 'orange' }] : []);
  $('warn').textContent = T(r.ok ? (unsure.length ? 'The squares with an orange frame were hard to read. Compare them well.' : '') : `${r.why}${r.unsolvable ? '' : ' Compare, and tap the wrong squares.'}`);
  $('yes').disabled = !r.ok;
  $('palette').hidden = !picked;
  $('palette').replaceChildren(...Object.keys(NAMES).map(k => { const b = document.createElement('button'); b.style.background = { Y: '#ffd800', W: '#fff', B: '#1f55d0', G: '#1d9b4e', R: '#c8202e', O: '#ff7f1f' }[k]; b.setAttribute('aria-label', T(NAMES[k])); b.setAttribute('aria-pressed', !!picked && cube.colours[picked] === k); b.onclick = () => { cube.colours[picked] = k; unsure = unsure.filter(id => id !== picked); picked = null; checked(); }; return b; }));
}
$('checkCube').onclick = e => { const id = view.squareAt(e.offsetX, e.offsetY); picked = id && placeOf(id) ? id : null; checked(); };      // (a centre is never wrong: it names the face)
$('yes').onclick = () => begin(held(cube), 'photos');

// ---- a scrambled cube, or a ready one, instead of photos
let mixed = null;
function mix() {
  const moves = [], axis = f => 'UDFBRL'.indexOf(f) >> 1;
  while (moves.length < 20) { const f = 'UDFBRL'[Math.floor(Math.random() * 6)], n = moves.length; if (n && moves[n - 1][0] === f || n > 1 && axis(moves[n - 1][0]) === axis(f) && axis(moves[n - 2][0]) === axis(f)) continue; moves.push(f + ['', "'", '2'][Math.floor(Math.random() * 3)]); }
  mixed = new Cube(SOLVED).turn('z2 ' + moves.join(' '));
  $('mixMoves').replaceChildren(...[0, 5, 10, 15].map(i => { const e = document.createElement('span'); e.textContent = moves.slice(i, i + 5).join(' '); return e; }));
  new Drawing($('mixCube')).show(mixed);
}
$('scramble').onclick = () => { screen('mix'); mix(); };
$('mixNew').onclick = mix;
$('mixGo').onclick = () => begin(held(mixed), 'scramble');
$('mixBack').onclick = $('bankBack').onclick = () => screen('photos');
let bank = null;
$('choose').onclick = async () => {
  await page;
  if (!rules) return;
  try { bank = bank || await (await fetch('cubes.json')).json(); } catch { say('The cubes could not be loaded. Check your connection and try again.'); return; }
  screen('bank');
  $('list').replaceChildren(...bank.map(c => {
    const cube = ready(c), b = document.createElement('button'), pic = document.createElement('canvas'), text = document.createElement('span'), name = document.createElement('b'), info = document.createElement('span');
    name.textContent = T(c.name); info.textContent = T(about(cube, rules.beginner)); pic.setAttribute('aria-hidden', 'true');
    text.append(name, info); b.append(pic, text); b.onclick = () => begin(cube, 'bank');
    return b;
  }));
  [...$('list').querySelectorAll('canvas')].forEach((e, i) => new Drawing(e, true).show(ready(bank[i])));
};

// ---- 3. guiding
const drawing = new Drawing($('cube')), voice = new Voice(t => { $('subtitle').textContent = T(t); });
// The steps are made from parts: {colours, way, base, open, cut}: a new part begins where the reader changed the way; `cut` steps before it stay. base: the start colour (colours.js).
let parts = [], from = 'photos', steps = [], at = 0, busy = false;
const wayNow = () => parts[parts.length - 1].way;
const build = () => { steps = parts.reduce((l, p) => [...l.slice(0, p.cut), ...script(new Cube(p.colours), rules[p.way], p.way, { from, open: p.open, base: p.base || 'W' })], []); };
const lookOf = s => JSON.stringify([s.title, s.after.colours]);
// The last cube, and the last one from photos, which another cube must not wipe out. Some browsers keep nothing for a page: then at least until it is closed.
const OWN = KEEP + '-photos', memory = {};
const kept = (key = KEEP) => { let t = memory[key]; try { t = localStorage.getItem(key) || t; } catch { /* not allowed here */ } try { const k = JSON.parse(t); return k && k.parts ? k : null; } catch { return null; } };
const keep = () => { const t = JSON.stringify({ parts, from, at, look: lookOf(steps[at]), sound: voice.on, time: Date.now() }); for (const key of from === 'photos' ? [KEEP, OWN] : [KEEP]) { keepLasting(key, t); memory[key] = t; try { localStorage.setItem(key, t); } catch { /* not allowed here */ } } };
const first = (colours, way, cut = 0) => ({ colours, way, base: startOf(new Cube(colours), way), open: null, cut });
/** Advanced, and at step i more is done of another colour: a new start there. */
const anew = i => { const s = steps[i]; if (betterStart(s.cube, s.base, s.stage)) { const p = first(s.cube.colours, 'advanced', i); parts = [...parts.filter(x => x.cut < i), p]; build(); return true; } return false; };
const lastWay = () => { const k = kept(); return k ? k.parts[k.parts.length - 1].way : 'beginner'; };
/** The buttons of the first screen that go on with a cube. */
function offer() { const last = kept(); $('resume').hidden = !last; $('own').hidden = !kept(OWN) || last.from === 'photos'; }

async function begin(cube, source, last = null) {
  voice.unlock();
  await page;
  if (!rules) return;
  from = source; parts = last ? last.parts : [first(cube.colours, lastWay())]; build(); at = 0;
  if (last) { const same = steps.map(lookOf); at = same[last.at] === last.look ? last.at : Math.max(0, same.indexOf(last.look)); if (wayNow() === 'advanced') anew(at); }      // the app may have changed since
  screen('guide'); go(at);
}
function paint(s) {
  const [n, title1, anchor] = STAGES[s.stage] || [], name = inColour(title1, s.base);
  document.querySelectorAll('[data-way]').forEach(b => b.setAttribute('aria-pressed', b.dataset.way === wayNow()));
  $('where').textContent = n && !s.done ? T(`Step ${n} of 6: ${name}${s.count === null ? '' : ` · ${s.count} of 4 done`}`) : '';
  $('part').textContent = [s.name, s.sum].filter(Boolean).map(T).join(' · ');
  title(s);
  const m = $('more'); m.replaceChildren();
  if (n && !s.done) { const a = document.createElement('a'); a.href = `../../guides/beginner-3x3/#${anchor}`; a.target = '_blank'; a.textContent = T(`Step ${n} in the guide`); m.append(a); }
  $('back').disabled = !at;
  $('sound').textContent = T(voice.on ? 'Turn the voice off' : 'Turn the voice on');
}
/** The heading; for moves the whole row, with the one that is played now in colour. */
function title(s, now = s.at) {
  const h = $('title'); h.className = s.big ? 'big' : ''; h.replaceChildren();
  h.style.fontSize = s.big ? `${Math.max(1.4, Math.min(2.2, 35 / s.sequence.join(' ').length))}rem` : '';      // the moves stay in one row
  h.dir = s.sequence ? 'ltr' : '';                                    // moves go from left to right, also in Hebrew
  if (!s.sequence) { h.textContent = T(s.title); return; }
  s.sequence.forEach((m, i) => { const e = document.createElement('span'); e.textContent = m; e.className = i === now ? 'now' : 'seq'; h.append(e, ' '); });
}
const WORD = 450, FADE = 1200, LOOK = 1500, GROW = 600, same = (a, b) => JSON.stringify(a) === JSON.stringify(b);                        // outlines start to fade in after the first words; time to find them on the cube
// Pause holds the step where it is: the sentence is said again when the reader goes on
let paused = false, holds = 0, release = () => {}, gate = Promise.resolve();
/** Next is on only when the page waits for the reader: the step is over, or they pressed Pause. */
function turnOf(reader) { const n = $('next'), on = reader && !steps[at].end; n.disabled = !on; n.classList.toggle('calls', on && !paused); }
function hold() { paused = true; holds++; gate = new Promise(r => { release = r; }); voice.stop(); $('pause').textContent = T('Go on'); turnOf(true); }
function free() { paused = false; release(); }

/** Shows step i. One thing after the other: a sentence, then the turn it speaks of, then the next sentence. */
async function go(i, done = 0) {               // done: turns of this step that the reader has made already
  free(); at = i; busy = true; keep();
  const s = steps[i], mine = ++go.run, on = () => mine === go.run;
  const speak = async t => { while (true) { await gate; if (!on()) return false; const h = holds, ok = await voice.say([t]); if (!on()) return false; if (ok) return true; if (h === holds) return false; } };
  const wait = async ms => { for (let t = 0; t < ms; t += 100) { await gate; if (!on()) return false; await pause(100); } await gate; return on(); };
  let cube = s.cube.copy().turn(s.turn.slice(0, done).join(' ')), acts = s.acts;
  if (done) { let n = 0; acts = acts.slice(acts.findIndex(a => a.move && ++n === done) + 1); }
  drawing.stop(); paint(s); $('pause').textContent = T('Pause'); turnOf(false);
  drawing.matters = matters(s) || null; drawing.arrow = !done && s.arrow || null; drawing.arrows = [];
  let drawn = !done && i && s.acts.some(a => a.marks) ? steps[i - 1].marks : s.turn.slice(0, done).reduce(carried, s.before);       // the outlines that are on the cube now
  drawing.show(cube, drawn);
  for (const a of acts) {
    if (a.move && s.together) title(s, done);
    if (a.marks) {
      const [said, there] = await Promise.all([speak(a.say), wait(WORD).then(async ok => ok && (a.arrows && same(drawn, a.marks) || await drawing.fade(cube, drawn, a.marks, FADE)) && (!a.arrows || drawing.grow(cube, a.marks, a.arrows, GROW)))]);
      if (!said || !there || !on()) return;
      drawn = a.marks;
    } else if (typeof a === 'string' || a.say) {
      if (a.arrows) drawing.grow(cube, drawn, a.arrows, a.move ? GROW / 2 : GROW);      // nobody waits for them; they stay until the first turn
      if (!(await speak(a.say || a))) return;
    }
    if (a.rest && !(await wait(LOOK))) return;
    if (!a.move) continue;
    drawing.arrow = null; drawing.arrows = [];
    if (!(await drawing.play(cube, [a.move], drawn)) || !on()) return;
    cube = cube.copy().turn(a.move); drawn = carried(drawn, a.move); done++;
  }
  if (s.together) title(s);
  drawing.arrows = [];
  drawing.show(cube, s.marks);
  if (s.done && !matchMedia('(prefers-reduced-motion: reduce)').matches && !(await drawing.play(cube, ['y2', 'y2']))) return;      // the solved cube shows itself all round
  busy = false; $('pause').textContent = T('Repeat'); turnOf(s.wait);
  if (!s.wait && !s.end) { await pause(500); if (on() && !busy) go(i + 1); }
}
go.run = 0;
function halt() { go.run++; busy = false; free(); voice.stop(); drawing.stop(); const s = steps[at]; paint(s); drawing.matters = matters(s) || null; drawing.arrow = null; drawing.arrows = []; drawing.show(s.after, s.marks); $('pause').textContent = T('Repeat'); turnOf(true); }
$('next').onclick = () => { if (at < steps.length - 1) go(at + 1); };
$('back').onclick = () => { if (at) go(at - 1); };
$('pause').onclick = () => { if (!busy) go(at); else if (paused) { $('pause').textContent = T('Pause'); free(); turnOf(false); } else hold(); };
$('sound').onclick = () => { voice.on = !voice.on; go(at); };
// the other way: from the start of the piece or the case that the reader is in. The two ways have different moves, so the rest is made anew
document.querySelectorAll('[data-way]').forEach(b => { b.onclick = () => {
  const way = b.dataset.way; if (way === wayNow()) return;
  const cut = [...parts].reverse().find(p => p.cut <= at).cut;
  let i = at; while (i > cut && steps[i - 1].round === steps[at].round) i--;
  const s = steps[i];
  if (way === 'advanced' && anew(i)) { go(i); return; }
  parts = s.stage === 'start' ? [...parts.filter(p => p.cut < cut), first(s.cube.colours, way, cut)] : [...parts.filter((p, k) => !k || p.cut < i), { colours: s.cube.colours, way, open: { stage: s.stage, intro: !!s.intro }, base: s.base, cut: i }];
  build(); go(i);
}; });
// lost: compare with how the cube should look, turn by turn backwards, and go on from there
let past = [], back = 0;
function compare(k) {
  back = k;
  const { step, done, cube } = past[k], last = done ? steps[step].turn[done - 1] : null;
  screen('lost');
  $('lostHold').textContent = `${T('Hold it with')}${words.lang === 'en' ? ' ' : ''}${hands(cube)}.`;
  $('lostWhen').textContent = T(`${k ? `${k} turn${k > 1 ? 's' : ''} back` : 'Now'}${last ? `, just after ${last}` : k === past.length - 1 ? ', the cube you started with' : ''}.`);
  $('lostNo').disabled = k === past.length - 1;
  new Drawing($('lostCube')).show(cube);
}
$('lostBtn').onclick = () => { halt(); past = history(steps, at); compare(0); };
$('lostNo').onclick = () => compare(back + 1);
$('lostYes').onclick = () => {
  const { step, done } = past[back];
  screen('guide');
  if (done < steps[step].turn.length) go(step, done);                 // the rest of its turns
  else { at = step; keep(); halt(); $('subtitle').textContent = T('Press Next to go on.'); }
};
$('lostPhotos').onclick = () => $('restart').click();
$('again').onclick = () => { halt(); parts = [first(parts[0].colours, wayNow())]; build(); go(0); $('where').textContent = T('Your cube must look like this, or press New cube.'); };
$('restart').onclick = () => { halt(); photos = []; look(); screen('photos'); };
document.onkeydown = e => { if ($('guide').hidden || e.target.closest('button,a')) return; const [on, off] = words.lang === 'he' ? ['ArrowLeft', 'ArrowRight'] : ['ArrowRight', 'ArrowLeft']; if (e.key === on) $('next').click(); if (e.key === off) $('back').click(); if (e.key === ' ') { e.preventDefault(); $('pause').click(); } };
addEventListener('resize', () => { if (!$('check').hidden) checked(); if (!$('guide').hidden && !busy) drawing.show(steps[at].after, steps[at].marks); });

// the language: a button on the first screen, for the page and its voice. On the site only at ...beginner-3x3/?he until Hebrew is ready (HEBREW, above)
const LANG = KEEP + '-lang';
function language(lang) { turnPage(lang); voice.load(lang === 'he' ? 'voice/he/index.json' : 'voice/index.json'); $('lang').textContent = lang === 'he' ? 'English' : 'עברית'; $('lang').lang = lang === 'he' ? 'en' : 'he'; say(noticed); thumbs(); $('problem').textContent = T(told); }
$('lang').onclick = () => { const lang = words.lang === 'he' ? 'en' : 'he'; try { localStorage.setItem(LANG, lang); } catch { /* not allowed here */ } language(lang); };
let spoken = 'en'; if (HEBREW) try { spoken = localStorage.getItem(LANG) || spoken; } catch { /* not allowed here */ }
language(spoken);

// opened again: always the first screen, with a button for the cube that was being solved
for (const [id, key] of [['resume', KEEP], ['own', OWN]]) $(id).onclick = () => { const k = kept(key); if (!k) return; voice.on = k.sound; begin(null, k.from, k); };
if (kept()?.from === 'photos' && !kept(OWN)) try { localStorage.setItem(OWN, localStorage.getItem(KEEP)); } catch { /* not allowed here */ }      // kept before there was a second place
screen('photos');
openLasting([KEEP, OWN], (key, t) => { const old = kept(key); let k = null; try { k = JSON.parse(t); } catch { return; } if (!k || old && (old.time || 0) >= (k.time || 0)) return; memory[key] = t; try { localStorage.setItem(key, t); } catch { /* not allowed here */ } offer(); });
