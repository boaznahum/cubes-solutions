// The page: entered by hand, a scrambled or a ready barrel -> check -> guiding. Everything runs in the browser.
import { Drawing, carried } from './draw.js';
import { Barrel, isWhole, words as movesOf } from './barrel.js';
import { readPage } from './page.js';
import { changed } from './recipe.js';
import { SAY, STAGES, history, turnName, matters as greyOf } from './guide.js';
import { LESSONS, TRIED, alone, course, pageAt } from './lesson.js';
import { asked as linkOf } from '../../shared/link.js';
import { pageOf } from './link.js';
import { needed } from './view.js';
import { standing } from './signs.js';
import { settings } from '../../shared/settings.js';
import { clicks } from '../../shared/click.js';
import { top } from '../../shared/top.js';
import { tutorial } from '../../shared/tutorial.js';
import { change, first, made, pending, starts } from './way.js';
import { LOADING, Voice } from '../../shared/voice.js';
import { PACE, timeFor } from './pace.js';
import { Speed } from '../../shared/auto.js';
import { wayBack } from '../../shared/back.js';
import { Bar } from '../../shared/bar.js';
import { list } from '../../shared/moves.js';
import { stays } from '../../shared/rolled.js';
import { MOVES, NAMES, NOTE, small } from './moves.js';
import { about, mixture, ready } from './bank.js';
import { T, page as words, turnPage } from './words.js';
import { VERSION } from './version.js';
import { ABOUT, NOTES } from './notes.js';
import { menu } from '../../shared/menu.js';
import { byHand } from '../../shared/byhand.js';
import { address, myCubes, row, store, sum } from '../../shared/cubes.js';
import * as hand from './hand.js';

const $ = id => document.getElementById(id), KEEP = 'redi-barrel', SCREENS = ['photos', 'library', 'bank', 'mix', 'hand', 'check', 'lost', 'tutorial', 'guide'];
$('version').textContent = VERSION; const click = clicks(), set = settings(KEEP, { signs: true, shadows: true, sound: click }, name => { if (name === 'shadows') return shadows(); if (name !== 'signs') return; drawing.signed = set.now.signs; if (!$('guide').hidden) drawing.again(); });      // the gear in the menu (#272)
const SPEAKS = false;      // no clips yet: then the loudspeaker is only for the click of a turn, and the help says nothing of a voice
const thing = { en: 'barrel', he: ['חבית', 'חביות'] };      // what the shared sentences call it (../../shared/thing.js)
menu({ version: VERSION, notes: NOTES, thing, voice: SPEAKS, ...ABOUT, settings: set, hold: (on, left) => bar.menu(on, left) });
top({ lost: $('lostBtn'), again: $('again'), back: $('out'), home: $('restart'), settings: set });      // icons at the top of the guiding, and the gear (#275)
const screen = name => { if (['photos', 'library'].includes(name)) address(''); SCREENS.forEach(s => { $(s).hidden = s !== name; }); $('tools').hidden = name !== 'guide'; $('lang').hidden = name !== 'photos'; $('name').hidden = name !== 'photos'; document.querySelector('main').classList.toggle('guiding', ['guide', 'lost'].includes(name)); scrollTo(0, 0); };
let noticed = '';
const say = t => { noticed = t; $('notice').textContent = T(t); $('notice').hidden = !t; };
const pause = ms => new Promise(r => setTimeout(r, ms));

// ---- the guide's page: the only place the recipes come from.
let rules = null;
const page = fetch('../../guides/redi-barrel/index.html', { cache: 'no-cache' }).then(r => { if (!r.ok) throw new Error(r.status); return r.text(); }).then(html => {
  const p = readPage(html);
  rules = p.recipes;
  if (changed(p.words).length) say('The guide has changed. This page may not follow it yet.');
}).catch(() => say('The guide could not be read. Check your connection and open the page again.'));

// ---- 1. Is this your barrel? What was entered by hand, once more as a whole
const view = new Drawing($('checkCube'));
let cube = null, saved = null;                                       // saved: the id of this barrel in "My barrels", if it has a name there
function check(b) { cube = b.copy(); nameHere(null); saved = named().find(k => start(k) === cube.key)?.id || null; screen('check'); address('check=' + cube.key); checked(); }
function checked() {
  $('save').querySelector('svg').toggleAttribute('hidden', !saved); $('save').setAttribute('aria-label', T(saved ? 'Saved' : 'Save')); $('save').title = saved ? T('Change the name') : '';
  view.sides = 'BD'; view.show(cube);
}
$('no').onclick = () => { const k = read(HAND); if (!k?.c || hand.barrelOf(k.c, k.side)?.key !== cube.key) write(HAND, { c: hand.whole(cube), side: 0, time: Date.now() }); enter(); };      // after "Yes, start", or from a link, nothing is kept there any more: the pieces come from the barrel
$('yes').onclick = () => { write(HAND, {}); begin(cube, 'hand', null, false, saved); };
// "Save": in "My barrels" with a name, also when it is never started (Boaz, issue 51)
const asKept = () => ({ parts: [first(cube, lastWay())], from: 'hand', at: 0, sound: heard, time: Date.now() });
function nameHere(form) { const row = $('no').parentNode; if (row.nextElementSibling) row.nextElementSibling.remove(); row.hidden = !!form; if (form) { row.after(form); form.ready(); } }
$('save').onclick = () => {
  const old = named().find(k => k.id === saved), n = 1 + Math.max(0, ...named().map(k => +(/^(?:Barrel|חבית) (\d+)$/.exec(k.name) || [])[1] || 0)), back = () => { nameHere(null); checked(); $('save').focus(); };
  nameHere(nameForm(old ? old.name : T(`Barrel ${n}`), name => {
    const k = old || recent().find(k => start(k) === cube.key) || { ...asKept(), id: Date.now().toString(36) }; saved = k.id; own.call(k, name);
    back();
  }, back));
};

// ---- or entered by hand, piece by piece (#328). What is there is kept until the guiding starts with it; it is in the address too, for a browser that keeps nothing.
const HAND = KEEP + '-hand', handView = new Map();
const byhand = byHand({ section: $('hand'), colours: hand.COLOURS, many: hand.MANY, sides: hand.SIDES, given: hand.GIVEN, check: hand.check, T, leave: () => screen('photos'), put: hand.put, paint: hand.paint, colourOf: hand.colourOf, named: hand.named, turns: hand.turns, words: hand.WORDS,
  draw(el, c, side, wrong, turn) {
    if (!handView.has(el)) handView.set(el, new Drawing(el, true)); const d = handView.get(el), marks = hand.marked(wrong, side), to = hand.soFar(c, side), turns = hand.TURNS[side];
    d.stop(); if (turn && turns.length) d.playing(hand.soFar(c, side - 1), turns).then(done => done && d.show(to, marks)); else d.show(to, marks);
  },
  keep: k => { write(HAND, { ...k, time: Date.now() }); address('hand=' + hand.packed(k.c, k.side)); },
  done: (c, side) => check(hand.barrelOf(c, side)) });
const enter = () => { screen('hand'); byhand.open(read(HAND)); };
$('byHand').onclick = enter;

// ---- a scrambled barrel, or a ready one
let mixed = null;
function mix() {
  const { barrel, rows } = mixture(); mixed = barrel;
  $('mixMoves').replaceChildren(...rows.map(l => { const e = document.createElement('span'); e.textContent = l.join(' '); return e; }));
  const d = new Drawing($('mixCube')); d.sides = 'BD'; d.show(mixed);
}
$('scramble').onclick = () => { screen('mix'); mix(); };
$('mixNew').onclick = mix;
$('mixGo').onclick = () => begin(mixed, 'scramble');
$('mixBack').onclick = $('bankBack').onclick = $('mineBack').onclick = () => screen('photos');
const listed = b => { const [n, turns] = about(b, rules); return `${['', 'All three steps', 'Steps 2 and 3', 'Only step 3'][n]} · ${turns} turns`; };
const pictures = (list, cubes) => [...list.querySelectorAll('canvas')].forEach((e, i) => new Drawing(e, true).show(cubes[i]));
let bank = null;
const loaded = async () => { await page; if (!rules) return false; try { bank = bank || await (await fetch('cubes.json')).json(); return true; } catch { say('The barrels could not be loaded. Check your connection and try again.'); return false; } };
$('choose').onclick = async () => {
  if (!await loaded()) return;
  screen('bank');
  const cubes = bank.map(ready);
  $('list').replaceChildren(...bank.map((c, i) => row(T(c.name), T(listed(cubes[i])), () => begin(cubes[i], 'bank'))));
  pictures($('list'), cubes);
};

// ---- 3. guiding
const drawing = new Drawing($('cube')), voice = new Voice(line);
/** There are no recorded clips yet (#308): the sentences are to read, and the speaker is for the click of a turn. With the clips: true, and the button is for both. */
let heard = true;
// The click of a turn (#274) is heard only while the voice is on (Boaz, 2027-01-01)
drawing.sound = { slide: ms => heard && click.slide(ms), click: quiet => heard && click.click(quiet), stop: () => click.stop() };
/** In a tap: the browser lets the voice and the click of a turn be heard from now on. */
const wake = () => { voice.unlock(); click.unlock(); };
drawing.signed = set.now.signs;
/** The boxes of the buttons on the picture: the cube leaves them free (view.js, #258). */
drawing.free = () => { const o = $('cubebox').getBoundingClientRect(); return [...['pace', 'movesBtn'].map($), lessons.box].filter(e => e && e.offsetWidth).map(e => e.getBoundingClientRect()).map(r => [r.left - o.left, r.top - o.top, r.right - o.left, r.bottom - o.top]); };
// The steps are made from parts (way.js).
let parts = [], from = 'hand', steps = [], at = 0, busy = false, moving = false, turned = 0, waits = null;      // turned: turns of this screen that the drawing has made; moving: it makes one now; waits: after a reload in the middle of a page: go on after so many turns (#223)
const wayNow = () => parts[parts.length - 1].way;
const build = () => { steps = made(parts, rules, from); bar.jumped = linkedAt = -1; };
let linkedAt = -1;                                                  // the page that a link opened: there the line says that it is an example (#219)
const lookOf = s => `${s.title} ${s.after.key}`;
// What is kept: the last cube, the last five without a name (another cube must not wipe one out: Boaz, issue 46), and the ones with a name: {time, list: [{id, name, parts, at, ...}]}.
// Some browsers keep nothing for a page: then at least until it is closed.
const SOUND = KEEP + '-sound', SPEED = KEEP + '-pace';
let mine = null;                                                    // the id of the cube that is being solved
const start = k => k.parts[0].barrel, own = store({ key: KEEP, start }), { read, write, last: kept, named, setNamed, recent, way: lastWay } = own;
let pace = read(SPEED)?.pace; if (!PACE.reader[pace]) pace = 'normal';
/** The speaker: the click of a turn, and the voice, if there is one. */
function sounds(on, now = false) { heard = on; if (now) voice.turn(SPEAKS && on); else voice.on = SPEAKS && on; }
sounds((read(SOUND) || { on: true }).on);
/** A page of the Tutorial (lesson.js), not of a solve: nothing of it is kept. */
const inLesson = () => !!steps[at]?.lesson, matters = s => (s.lesson ? s.grey : STAGES[s.stage] && !s.done ? greyOf(s.stage, s.cube) : null);
/** turn: only one more turn is made, so the lists stay as they are */
const keep = (turn = false) => { if (inLesson()) { if (!lessons.helping) address('learn=' + steps[at].id); return; } const k = { parts, from, at, turned, look: lookOf(steps[at]), sound: heard, id: mine }; if (turn) write(KEEP, { ...k, time: Date.now() }); else own.save(k); address('cube=' + short(k)); };
const short = k => [k.from, k.id || '', `${k.at}.${k.turned}`, sum(k.look), ...k.parts.map(p => [p.barrel, p.way, p.open ? p.open.stage + (p.open.intro ? '.' : '') + (p.open.over ? '-' : '') : '', p.cut].join())].join(';');
const known = key => { if (!/^[a-x]{20}$/.test(key)) throw new Error('no barrel'); const b = Barrel.from(key); about(b, rules); return b; };      // (one that can't be solved throws too)
function long(t) {
  try {
    const [source, id, at, look, ...l] = t.split(';'), parts = l.map(p => { const [key, way, stage, cut] = p.split(','), [, name, intro, over] = /^([a-z0-9]*)(\.?)(-?)$/.exec(stage) || []; if (!['beginner', 'advanced'].includes(way) || name === undefined || name && !STAGES[name]) throw new Error('no part'); Barrel.from(key); return { barrel: key, way, open: name ? { stage: name, intro: !!intro, over: !!over } : null, cut: +cut || 0 }; }); known(parts[0].barrel);
    const [page, turned] = at.split('.');
    return parts.length ? { parts, from: source, at: +page, turned: turned === undefined ? undefined : +turned, sum: look, sound: (kept() || { sound: true }).sound, id: id || null } : null;
  } catch { return null; }
}
/** The step where a kept cube goes on. The app may have changed since: then the step that looks the same. A solved one begins again. */
const stepOf = (steps, k) => { const all = steps.map(lookOf), look = k.look, same = t => (look ? t === look : sum(t) === k.sum), i = all[k.at] && same(all[k.at]) ? k.at : Math.max(0, all.findIndex(same)); return steps[i].end ? 0 : i; };
/** How many turns of page i a kept cube has made; null: all, or an older version kept it. */
const doneOf = (i, k) => (Number.isInteger(k.turned) && k.turned >= 0 && i === k.at ? Math.min(k.turned, steps[i].turn.length) : null);

// ---- my cubes: the last five without a name, and those with a name, each where the reader left it
const nameOf = (k, last) => T(last ? 'Last barrel' : { hand: 'The barrel you entered', scramble: 'The scrambled barrel' }[k.from] || 'The barrel you chose');
const { library, nameForm } = myCubes({ T, show: () => screen('library'), lasts: () => own.lasts , ready: async () => { await page; return !!rules; }, words: { ask: 'Delete this barrel?', field: 'A name for this barrel' },
  list: () => own.list(nameOf).map(c => { const { k } = c, steps = made(k.parts, rules, k.from), i = stepOf(steps, k), n = STAGES[steps[i].stage]; return { ...c, cube: steps[i].cube, line: n ? `Step ${n[0]} of 3: ${n[3]}` : steps[k.at]?.end ? 'Solved. Tap to start again.' : 'From the start' }; }),
  draw: (l, cubes) => l.forEach((e, i) => new Drawing(e, true).show(cubes[i])), open: c => begin(null, c.k.from, c.k), call: (c, name) => own.call(c.k, name), remove: c => own.remove(c.k) });

/** last: a kept cube, to go on with. still: after a reload; the page may not play a sound before a tap. id: the cube has a name already. */
async function begin(cube, source, last = null, still = false, id = null) {
  await page;
  if (!rules) return;
  if (still) addEventListener('click', () => wake(), { once: true, capture: true }); else wake();
  const anew = !last && source !== 'bank' && lastWay() === 'beginner' && !cube.solved();      // a new cube begins with the introduction (#230); Advanced, a ready cube and a kept one don't
  from = source; parts = last ? last.parts : [first(cube, lastWay())]; mine = last?.id || id || own.idFor({ parts }); build();      // the same cube again is not a second row
  at = last ? stepOf(steps, last) : 0;
  if (!still) opener.opened(); screen('guide'); if (anew) { halt(0, true); introduced = true; return lessons.help('puzzle'); }
  const done = last && doneOf(at, last);
  if (still) resume(done); else go(at, done || 0);
}
/** The page waits for Next. done: after so many of its turns, and Next makes the others; null: at its end. */
function resume(done, open) { halt(done, open); keep(); line('Press Next to go on.'); }
/** A link (link.js, #219). The reader's own cube stays in "My cubes". No such cube: the list; no such step: its first page. Here again with another link: that one. */
async function linked(hash = location.hash) {
  const taught = /^#learn=([\w.]+)$/.exec(hash); if (taught) { addEventListener('click', () => wake(), { once: true, capture: true }); return learn(taught[1]); }
  const a = linkOf(hash); if (!a) return; if (!$('guide').hidden) halt(); introduced = false; lessons.drop(); if (!await loaded()) return;
  const c = bank.find(c => c.id === a.ready); if (!c) return $('choose').click();
  addEventListener('click', () => wake(), { once: true, capture: true });
  from = 'bank'; parts = [first(ready(c), a.way)]; mine = own.idFor({ parts }); own.linked(mine, a.way); build(); at = Math.max(0, pageOf(steps, a.step)); linkedAt = at; if (at) bar.jumped = at;
  opener.opened(); say(''); screen('guide'); go(at);
}
addEventListener('hashchange', () => linked());
// The Tutorial (#230): lesson.js says what is in it, ../../shared/tutorial.js is its page and the way out of a step and back (#267).
const LINES = { puzzle: 'The pieces, and what turns', moves: 'What R, L\' and D mean', flat: 'The light side of a corner', place: 'The place of each colour', twins: 'For the end of Step 3' }, taught = async () => { await page; return !!rules; }; let pages = null, introduced = false;      // introduced: the lesson over the step is the introduction of a new cube
/** A lesson, or one page of it. help: only this lesson, over the step that is there. */
async function learn(id, help = false) {
  if (!help && !$('guide').hidden) halt(); if (!await taught()) return; pages ||= course(Barrel.from(TRIED.barrel), rules); if (pageAt(pages, id) < 0) return screen('tutorial');
  if (!help) { introduced = false; lessons.drop(); opener.opened(); say(''); wake(); }
  parts = [{ way: lastWay(), cut: 0 }]; mine = null; steps = help ? alone(pages, id) : pages; at = pageAt(steps, id); bar.jumped = linkedAt = -1; screen('guide'); go(at);
}
const lessons = tutorial({ T, screen, home: () => screen('photos'), ready: taught, play: learn, follow: link => { wake(); linked(link); }, keep: () => { if (!$('guide').hidden) keep(); },
  rows: Object.entries(LESSONS).flatMap(([id, name]) => (id === 'steps' ? [[1, 'The first layer'], [2, 'The middle layer'], [3, 'The last layer']].map(([n, title]) => ({ id: 'steps.' + n, name: `Step ${n}`, line: title, tries: `#ready=${TRIED.id}&step=${n}` })) : [{ id, name, line: LINES[id] }])),
  hold: () => { const was = { parts, from, mine, steps, at, linkedAt, jumped: bar.jumped }, done = busy || waits !== null ? turned : null; halt(done); return () => { const begins = introduced; introduced = false; halt(); ({ parts, from, mine, steps, at, linkedAt } = was); bar.jumped = was.jumped; screen('guide'); if (begins) go(at); else resume(done, done !== null); }; } });
$('learn').onclick = () => screen('tutorial');
/** The button beside the cube: one at a time, with two the cube gets too small on a small phone. */
function helps(s) {
  const to = (text, lesson) => [{ text, tap: () => lessons.help(lesson) }];
  if (lessons.helping) return [{ text: introduced ? 'Skip intro' : 'To your step', tap: lessons.leave }];
  if (s.lesson) return s.lesson === 'puzzle' ? [{ text: 'Skip intro', tap: () => go(pageAt(steps, 'moves')) }] : [];
  return s.done ? [] : { '1a': to('Where is its flat side?', 'flat'), '1b': to('Where does it belong?', 'place'), '2a': to('Where is its flat side?', 'flat'), '2b': to('Where does it belong?', 'place'), 3: s.case?.startsWith('two') ? to('Why two?', 'twins') : to('Where does it belong?', 'place') }[s.stage] || to('Read the moves', 'moves');
}
/** The two ways, and the small line under the heading. */
function ways() {
  const s = steps[at], then = pending(parts, steps, at); document.querySelectorAll('[data-way]').forEach(b => b.setAttribute('aria-pressed', b.dataset.way === wayNow()));
  $('part').textContent = then ? T(`${then === 'advanced' ? 'Advanced' : 'Beginner'} starts after these moves.`) : at === linkedAt ? T('This is an example.') : at === bar.jumped ? T('Your barrel must look like this now.') : [s.name].filter(Boolean).map(T).join(' · ');
}
function paint(s) {
  const [n, , anchor, name] = STAGES[s.stage] || [], taught = inLesson();
  $('guide').classList.toggle('taught', taught); $('lostBtn').hidden = $('again').hidden = taught; $('lesson').textContent = taught ? T(LESSONS[s.lesson]) : ''; if (lessons.beside(helps(s))) drawing.sat = null;      // other buttons: another room for the cube
  $('where').textContent = taught ? T(`Page ${s.nr} of ${s.of}`) : n && !s.done ? T(`Step ${n} of 3: ${name}${s.count === null ? '' : ` · ${s.count} of 4`}`) : '';
  ways();
  const to = bar.ahead(), k = to && !taught && !to.s.done && STAGES[to.s.stage][0]; $('skip').disabled = !to;
  $('skip').title = T(taught ? 'Skip to the next lesson' : k ? `Skip to step ${k}` : 'Skip to the solved barrel'); $('skip').setAttribute('aria-label', $('skip').title);
  title(s);
  const m = $('more'); m.replaceChildren();
  if (n && !s.done) { const a = document.createElement('a'); a.href = `../../guides/redi-barrel/#${anchor}`; a.target = '_blank'; a.textContent = T(`Step ${n} in the guide`); m.append(a); }
  $('back').disabled = $('first').disabled = !at; $('back').title = T('Back'); $('first').title = T('Back to the start of the step. Twice: the previous step'); for (const b of ['back', 'first']) $(b).setAttribute('aria-label', $(b).title);
  speaker();
}
/** The heading; for moves the whole row, with the one that is played now in colour. */
function title(s, now = s.at) {
  const h = $('title'); h.className = s.big ? 'big' : ''; h.replaceChildren();
  h.style.fontSize = s.big ? `${Math.max(1, Math.min(2.2, 30 / s.sequence.join(' ').length))}rem` : '';      // the moves stay in one row
  h.dir = s.sequence ? 'ltr' : '';                                    // moves go from left to right, also in Hebrew
  if (!s.sequence) { h.textContent = T(s.title); return; }
  const set = s.turn.length - s.sequence.length;      // turns of the whole barrel before them, which the heading doesn't show
  s.sequence.forEach((m, i) => { const e = document.createElement('span'); e.textContent = m; e.className = i + set === now ? 'now' : 'seq'; h.append(e, ' '); });
}
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
// The text. With the voice: one sentence, the subtitle. Without it the sentences roll like the credits of a film: the newest comes in at the bottom, dark, and pushes the older ones up, pale (Boaz, issue 95).
// The box keeps its place and height, so the page and the cube don't move. The reader can scroll back; then the text waits until they let go.
let newText = true, inHand = false, letGo = 0;                             // newText: the next sentence begins a new text; inHand: the reader has the text in hand
function line(t) {
  const now = $('subtitle'), text = T(t), was = now.textContent;
  if (newText) { $('rolled').querySelectorAll('.old').forEach(e => e.remove()); newText = false; }
  else if (was === text) return;
  else if (was && was !== T(LOADING)) { const o = document.createElement('p'); o.className = 'old'; o.textContent = was; now.before(o); const all = $('rolled').querySelectorAll('.old'); if (all.length > PACE.oldLines) all[0].remove(); }
  now.textContent = text; roll();
}
/** Where the text stands when it has rolled: the last sentence whole at the bottom; one that is longer than the box: its beginning. */
const rolledTo = () => { const box = $('rolled'), now = $('subtitle'); return now.offsetHeight > box.clientHeight + 2 ? now.offsetTop - box.offsetTop : box.scrollHeight - box.clientHeight + 1; };
function roll() {
  const box = $('rolled'), mine = ++roll.run; if (voice.on || inHand) return;
  const from = box.scrollTop, to = rolledTo(), over = drawing.clock(PACE.roll); 
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { box.scrollTop = to; return; }
  const move = () => { if (mine !== roll.run) return; const f = over(); box.scrollTop = from + (to - from) * f * (2 - f); if (f < 1) requestAnimationFrame(move); }; move();
}
roll.run = 0;
stays($('rolled'), $('subtitle'), () => !voice.on);
const held = on => { if (voice.on) return; clearTimeout(letGo); inHand = true; roll.run++; if (!on) letGo = setTimeout(() => { inHand = false; if (busy && !bar.paused) roll(); }, PACE.letGo); };
for (const [event, on] of [['touchstart', true], ['touchend', false], ['touchcancel', false], ['wheel', false]]) $('rolled').addEventListener(event, () => held(on), { passive: true });
// How fast it goes, with the voice and without it (#212): the reader's choice, one button for the voice, the text, the pauses and the turns. It is kept for the next visit.
const tempo = () => PACE.reader[pace];
voice.speed = tempo; voice.held = () => inHand; voice.time = t => timeFor(T(t));
/** What the page looks like with and without the voice. */
function quiet() { drawing.rate = bar.rush ? PACE.fast : tempo(); $('rolled').classList.toggle('off', !voice.on); speed.show(pace); Speed.spoken(voice.audio, PACE.spoken[pace]); if (voice.on) { inHand = false; $('rolled').scrollTop = 0; } }
// The buttons under the drawing, Pause and >> too: ../../shared/bar.js
const bar = new Bar({ T, voice, now: () => ({ steps, at, busy, turned }), number: i => number(i), go: i => (waits !== null && i !== bar.jumped && [at, at + 1].includes(i) ? go(at, waits) : go(i)), next, runOn: () => runOn(), hurried: () => { leaving = false; quiet(); }, auto: { box: $('pace'), PACE, thing } }), { auto } = bar;
// Next while the page still runs: the turns that are still to come are played, without the sentences, then the next page begins. A second tap, also while the cube turns, goes straight to the next move, or to the next page after the last one (issues 157, 158; Boaz, 2026-12-27).
let leaving = false;
// Fast forward: a tap on >>, at any moment, stops the voice and runs at three times the speed, over as many pages as it takes, to the start of the next sub-step (way.js).
// There the page begins as always. Next and >> are two buttons, each always in its own place (Boaz, issue 83).
const runOn = () => waits !== null ? go(at, waits, true) : go(at + 1, 0, !starts(parts, steps, at + 1));
list({ moves: MOVES, small, bar, cube: () => steps[at].cube, keep: () => keep(), name: m => (isWhole(m) ? T(NAMES[m]) : m), note: NOTE });      // the button "Moves" (#257)
const speed = new Speed({ box: $('pace'), PACE, turned: to => { pace = to; write(SPEED, { time: Date.now(), pace }); quiet(); } });      // below Auto

/** The outline that a sentence names flashes until the sentence is over: pink for a piece, cyan for its place (#202). t is the English sentence in Hebrew too: the words are translated only when they are shown or spoken. */
const namedIn = t => { const l = [...(t || '').matchAll(/highlighted in (pink|cyan)/g)].map(m => ({ pink: 'orange', cyan: 'cyan' })[m[1]]); return l.length ? l : null; };

/** The cube on page i, and its outlines, when so many of its turns are made. */
const inside = (s, done) => s.cube.copy().turn(s.turn.slice(0, done).join(' ')), marksAt = (i, done) => (!done && i && steps[i].acts.some(a => a.marks) ? steps[i - 1].marks : steps[i].turn.slice(0, done).reduce(carried, steps[i].before));
/** Shows step i. One thing after the other: a sentence, then the turn it speaks of, then the next sentence. */
async function go(i, done = 0, fast = false, seen = true) {               // done: turns of this step that the reader has made already; fast: it runs to the next sub-step; seen = false: the next turn begins at once, so the cube before it is not drawn, nobody would see it (the same while >> runs)
  if (i >= steps.length) return lessons.leave();                       // after the last page of a lesson: back to the step
  if (i !== at + 1 || done || fast) newText = true;                       // another place: the old sentences don't belong to it
  inHand = false; bar.free(); at = i; busy = true; moving = false; turned = done; waits = null; bar.hurry(fast); keep();
  const s = steps[i], mine = ++go.run, on = () => mine === go.run;
  const speak = async t => { while (true) { await bar.gate; if (!on()) return false; if (leaving) return true; if (bar.rush) { $('subtitle').textContent = ''; newText = true; $('rolled').querySelectorAll('.old').forEach(e => e.remove()); return true; } const h = bar.holds, ok = await voice.say([t]); if (!on()) return false; if (ok) return true; if (h === bar.holds && !bar.rush && !leaving) return false; } };
  const wait = async ms => { for (let t = 0; t < ms && !bar.rush && !leaving; t += 50 * tempo()) { await bar.gate; if (!on()) return false; await pause(50); } await bar.gate; return on(); };
  const soon = p => { let t; return Promise.race([p, new Promise(r => { t = setInterval(() => leaving && r(on()), 30); })]).finally(() => clearInterval(t)); };      // the reader taps Next: what still comes on the cube isn't waited for
  const flashing = async (text, marks, saying) => { const colour = namedIn(text); if (!colour || matchMedia('(prefers-reduced-motion: reduce)').matches) return true; let over = false; saying.then(() => { over = true; }); return drawing.flash(cube, marks, colour, () => over || leaving || bar.rush, () => bar.paused); };
  let cube = inside(s, done), acts = s.acts;
  if (done) { let n = 0; acts = acts.slice(acts.findIndex(a => a.move && ++n === done) + 1); }
  drawing.stop(); paint(s); bar.says('Pause'); bar.show(false);
  drawing.matters = matters(s) || null; drawing.arrows = [];
  drawing.signs = standing(steps, i, done);
  let drawn = marksAt(i, done);       // the outlines that are on the cube now
  const placed = drawing.look(set.sees(needed(steps)[i]), cube, drawn, bar.rush || $('guide').hidden || matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : PACE.zoom, () => leaving || bar.rush).then(ok => { if (!ok || !on()) return false; if (seen && !(fast && acts.some(a => a.move))) drawing.show(cube, drawn); return true; });      // other hidden faces: only where a new piece begins (#258, #271). The words don't wait for it, all else that is drawn does
  const look = bar.looks(i);
  if (look) { $('subtitle').textContent = ''; if (!(await wait(PACE.autoLook))) return; }
  for (const a of acts) {
    if (a.signs && !set.now.signs) continue;                          // nothing to explain
    if (a.move && s.together) title(s, done);
    if (a.marks) {
      const saying = speak(a.say), [said, there] = await Promise.all([saying, wait(PACE.firstWords).then(async ok => ok && await placed && (a.arrows && same(drawn, a.marks) || await soon(drawing.fade(cube, drawn, a.marks, namedIn(a.say) ? PACE.outlineNamed : PACE.outline))) && (!a.arrows || drawing.grow(cube, a.marks, a.arrows, PACE.arrow)) && flashing(a.say, a.marks, saying))]);
      if (!said || !there || !on()) return;
      drawn = a.marks;
    } else if (typeof a === 'string' || a.say) {
      const t = a.say || a, grown = a.arrows && placed.then(ok => ok && drawing.grow(cube, drawn, a.arrows, a.move ? PACE.arrow / 2 : PACE.arrow)), saying = speak(t);      // nobody waits for the arrows; they stay until the first turn
      if (drawn.some(m => namedIn(t)?.includes(m.colour))) { if (grown) await soon(grown); if (!(await placed) || !on() || !(await flashing(t, drawn, saying))) return; }      // the outline that it names is there already
      if (!(await saying)) return;
    }
    if (a.rest && !(await wait(PACE.beforeMoves))) return;
    if (!a.move) continue;
    if (!(await placed)) return; drawing.arrows = [];
    await bar.gate; if (!on()) return;
    moving = true; const played = await drawing.play(cube, [a.move], drawn); if (!on()) return; moving = false; if (!played) return;
    cube = cube.copy().turn(a.move); drawn = carried(drawn, a.move); turned = ++done; keep(true);
  }
  if (s.together) title(s);
  if (!(await placed)) return; drawing.arrows = [];
  drawing.signs = standing(steps, i, s.turn.length);
  if (bar.paused || s.end || !bar.rush && !leaving) drawing.show(cube, s.marks);      // (not when it runs on at once: the next page comes)
  if (bar.rush && !s.end) { await bar.gate; if (on()) runOn(); return; }
  if (leaving) { await bar.gate; if (on()) go(i + 1); return; }
  if (s.done && !matchMedia('(prefers-reduced-motion: reduce)').matches && !(await drawing.play(cube, ['y2', 'y2']))) return;      // the solved cube shows itself all round
  if (s.end) auto.end();
  if (auto.on) {
    await auto.rest(s.wait ? auto.after(s.turn.length) : PACE.nextPage, tempo, () => bar.gate, () => !on() || bar.rush || leaving); if (!on()) return;
    if (bar.rush) return runOn();
    if (leaving || auto.on) return go(at + 1);
  }
  busy = false; bar.says('Repeat'); bar.show(s.wait);
  if (!s.wait && !s.end) { await pause(PACE.nextPage / tempo()); if (await bar.left()) { if (on() && !busy) bar.show(true); return; } if (on() && !busy) go(i + 1); }
}
go.run = 0;
/** It stops, and shows the end of the page. done: after so many of its turns, to go on from there. */
function halt(done = null, open = false) {
  if (!$('guide').hidden && steps.length) keep();                     // the lists too: "My cubes" goes on at the same turn
  go.run++; auto.end(); busy = moving = false; bar.hurry(false); bar.free(); voice.stop(); drawing.stop(); const s = steps[at], part = done !== null && (open || done < s.turn.length); turned = part ? done : s.turn.length; waits = part ? done : null;
  paint(s); if (part && s.together) title(s, done); drawing.matters = matters(s) || null; drawing.arrows = []; drawing.sides = set.sees(needed(steps)[at]); stands(); bar.says(part ? 'Go on' : 'Repeat'); bar.show(true);
}
/** The page while nothing moves: its end, or where it waits. */
/** The switch for the hidden sides was tapped (#334): softly when the page stands still; while it plays at once, so that nothing that runs is stopped. */
function shadows() {
  if ($('guide').hidden || !steps.length) return; const sides = set.sees(needed(steps)[at]), [barrel, marks] = drawing.last || [];
  if (busy || !barrel || matchMedia('(prefers-reduced-motion: reduce)').matches) { drawing.sides = sides; drawing.again(); } else drawing.look(sides, barrel, marks, PACE.zoom);
}
function stands() { const s = steps[at]; drawing.signs = standing(steps, at, waits ?? s.turn.length); if (waits === null) drawing.show(s.after, s.marks); else drawing.show(inside(s, waits), marksAt(at, waits)); }
function next() {
  if (waits !== null) return go(at, waits);
  if (at >= steps.length - 1 && !lessons.helping) return;
  if (leaving && !bar.paused) { const to = turned + 1; if (to >= steps[at].turn.length) return go(at + 1); go(at, to, false, false); leaving = true; bar.show(false); return; }      // (go begins anew at this turn, and runs on without the sentences)
  if (!busy || turned >= steps[at].turn.length) return go(at + 1);
  bar.hurry(false); leaving = true; inHand = false; voice.stop(); bar.goOn(); bar.show(false);
}
/** The start of the next of the three steps, or the solved cube (Boaz, issue 29): {i, s}. */
const number = i => (steps[i].lesson ? Object.keys(LESSONS).indexOf(steps[i].lesson) + 1 : steps[i].done ? 4 : (STAGES[steps[i].stage] || [0])[0]);
/** The speaker at the top. Off or on in the middle: it goes on from the sentence that is there. On when the step is over: the step is said again. The choice holds for every cube, also the next time. */
function speaker() { const b = $('sound'), what = SPEAKS ? 'voice' : 'sound'; b.className = heard ? '' : 'muted'; b.setAttribute('aria-label', T(heard ? `Turn the ${what} off` : `Turn the ${what} on`)); b.title = b.getAttribute('aria-label'); quiet(); }
$('sound').onclick = () => { sounds(!heard, true); write(SOUND, { time: Date.now(), on: heard }); speaker(); keep(); if (!SPEAKS) return; bar.show(bar.waits); if (voice.on && !busy) go(at, waits || 0); else roll(); };
// the other way: at once, or after the moves that are played now (way.js)
document.querySelectorAll('[data-way]').forEach(b => { b.onclick = () => {
  if (b.dataset.way === wayNow()) return;
  const s = steps[at], to = change(parts, rules, from, at, s.cube.copy().turn(s.turn.slice(0, moving ? turned + 1 : turned).join(' ')), b.dataset.way);
  parts = to.parts; build(); if (to.go === null) { keep(); ways(); } else go(to.go);
}; });
// lost: compare with how the cube should look, turn by turn backwards, and go on from there
let past = [], back = 0;
function compare(k) {
  back = k;
  const { step, done, cube } = past[k], last = done ? steps[step].turn[done - 1] : null;
  screen('lost');
  $('lostWhen').textContent = T(`${k ? `${k} turn${k > 1 ? 's' : ''} back` : 'Now'}${last ? (isWhole(last) ? ', after the turn of the whole barrel' : `, just after ${turnName(last)}`) : k === past.length - 1 ? ', the barrel you started with' : ''}.`);
  $('lostNo').disabled = k === past.length - 1;
  const d = new Drawing($('lostCube')); d.sides = 'BD'; d.show(cube);
}
let left = null, talked = false;                                     // so many turns of the page were made when the reader was lost; null: all; talked: it was in the middle of it
$('lostBtn').onclick = () => { left = busy || waits !== null ? turned : null; talked = left !== null; halt(); past = history(steps, at); compare(0); };
$('lostBack').onclick = () => { screen('guide'); resume(left, talked); };      // where the reader was, and it waits, also on a page that only talks (#231)
$('lostNo').onclick = () => compare(back + 1);
$('lostYes').onclick = () => {
  const { step, done } = past[back];
  screen('guide');
  if (done < steps[step].turn.length) go(step, done);                 // the rest of its turns
  else { at = step; resume(null); }
};
$('lostPhotos').onclick = () => { $('restart').click(); enter(); };
$('again').onclick = () => { halt(); parts = [first(parts[0].barrel, wayNow())]; build(); go(0); $('where').textContent = T('Your barrel must look like this, or press Home.'); };
$('restart').onclick = () => { halt(); introduced = false; lessons.drop(); screen('photos'); };
const opener = wayBack({ key: KEEP, screens: SCREENS, screen, halt, opens: { tutorial: () => screen('tutorial'), bank: () => $('choose').click(), library, mix: () => (mixed ? screen('mix') : false), check: () => (cube ? check(cube) : false) } });      // "Back", beside it
const out = $('out').onclick; $('out').onclick = () => {      // from a lesson over a step: to the step; from another one: to the Tutorial; from the introduction of a new cube: to where it was opened, when the lesson's own place in the history is gone
  if (!lessons.helping) { if (!inLesson()) return out(); halt(); return screen('tutorial'); }
  const begins = introduced; introduced = false; lessons.leave(); if (!begins) return;
  let gone = false; const on = () => { if (!gone) { gone = true; out(); } }; addEventListener('popstate', on, { once: true }); setTimeout(on, 400);
};
document.onkeydown = e => { if ($('guide').hidden || e.target.closest('button,a')) return; const [on, off] = words.lang === 'he' ? ['ArrowLeft', 'ArrowRight'] : ['ArrowRight', 'ArrowLeft']; if (e.key === on) $('next').click(); if (e.key === off) $('back').click(); if (e.key === ' ') { e.preventDefault(); $('pause').click(); } };
addEventListener('resize', () => { if (!$('check').hidden) checked(); if (!$('guide').hidden && !busy) stands(); });

// the language: a button on the first screen, and one beside the speaker while guiding (the step is said again), for the page and its voice. For everyone since 2026-12-25 (Boaz)
const LANG = KEEP + '-lang';
function language(lang) { turnPage(lang); if (SPEAKS) voice.load(lang === 'he' ? 'voice/he/index.json' : 'voice/index.json'); const other = lang === 'he' ? ['en', 'English', 'EN'] : ['he', 'עברית', 'עב']; for (const b of [$('lang'), $('lang2')]) [b.lang, b.title, b.textContent] = [other[0], other[1], b === $('lang') ? other[1] : other[2]]; $('lang2').setAttribute('aria-label', other[1]); say(noticed); if (!$('check').hidden) checked(); }
$('lang').onclick = $('lang2').onclick = () => { const lang = words.lang === 'he' ? 'en' : 'he'; try { localStorage.setItem(LANG, lang); } catch { /* not allowed here */ } language(lang); if (!$('guide').hidden) go(at, waits || 0); };
let spoken = 'en'; try { spoken = localStorage.getItem(LANG) || spoken; } catch { /* not allowed here */ }
language(spoken);

// Opened again: the first screen, with "My cubes". A reload, or an address with a cube: that cube, where it was.
const opened = location.hash, [what, given] = [location.hash.slice(1).split('=')[0], decodeURIComponent(location.hash).split('=')[1]];
screen('photos');
if (what === 'ready' || what === 'learn') linked(opened);
if (what === 'cube') page.then(() => { const k = rules && long(given); if (k) begin(null, k.from, k, true); });
if (what === 'check') page.then(() => { try { if (rules) check(known(given)); } catch { /* not a barrel */ } });
if (what === 'hand') { const k = hand.unpacked(given); if (k && !read(HAND)?.c) write(HAND, k); enter(); }
