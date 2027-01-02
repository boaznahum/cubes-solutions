// The page: a scrambled cube, a ready one or one of the reader's own -> guiding; and the live cube to turn (free.js). Everything runs in the browser.
import { album } from './album.js';
import { byHand } from '../../shared/byhand.js';
import { stays } from '../../shared/rolled.js';
import { none } from '../../shared/none.js';
import { menu } from '../../shared/menu.js';
import { clicks } from '../../shared/click.js';
import { top } from '../../shared/top.js';
import { settings } from '../../shared/settings.js';
import { Voice } from '../../shared/voice.js';
import { address, myCubes, row, store, sum } from '../../shared/cubes.js';
import { wayBack } from '../../shared/back.js';
import { Bar } from '../../shared/bar.js';
import { Speed } from '../../shared/auto.js';
import { about, ready } from './bank.js';
import { PIECES, solved, step as move } from './cube.js';
import { camera } from './render.js';
import { Drawing, VIEW, VIEW3 } from './draw.js';
import { HIDDEN } from './flat.js';
import { again as freeAgain, openFree } from './free.js';
import { LESSONS, lesson } from './lesson.js';
import { ABOUT, NOTES } from './notes.js';
import { asked as linkOf, pageOf } from './link.js';
import { before, chart, map } from './notation.js';
import { PACE, timeFor } from './pace.js';
import { packed, unpacked } from './pack.js';
import { change, first, inside, lessonPart, made, pending, starts } from './parts.js';
import { ALL, STAGES, called, carried, history, matters, pieceAt } from './script.js';
import { NAMES, SAY } from './say.js';
import { FIELDS, HOME, SIDES, SPOTS, TURNS, asHeld, check as sound, cubes as canBe, entered, heldFor, nearest, paint as painted, possible } from './hand.js';
import { look } from './see.js';
import { VERSION } from './version.js';
import { OPEN, act } from './way.js';
import { FIELD, NONE, T, page as words, turnPage } from './words.js';

if (window.history.state?.again) window.history.replaceState(null, '');
const $ = id => document.getElementById(id), KEEP = 'polaris-guided', SCREENS = ['begin', 'tutorial', 'library', 'bank', 'mix', 'hand', 'corners', 'which', 'none', 'check', 'lost', 'guide', 'play'];      // begin: the first screen. ('polaris-cube' is the live cube of free.js)
$('version').textContent = VERSION; const click = clicks(), set = settings(KEEP, { signs: true, sound: click }, name => { if (name !== 'signs') return; drawing.signed = set.now.signs; drawing.again(); });      // the gear in the menu (#272)
menu({ version: VERSION, notes: NOTES, ...ABOUT, settings: set, hold: (on, left) => bar.menu(on, left) });
top({ lost: $('lostBtn'), again: $('again'), back: $('out'), home: $('restart'), settings: set });      // icons at the top of the guiding, and the gear (#275)
const inLesson = () => !!LESSONS[from];
const screen = name => { if (['begin', 'tutorial', 'library'].includes(name)) address(''); SCREENS.forEach(s => { $(s).hidden = s !== name; }); $('tools').hidden = name !== 'guide' || inLesson(); $('lessonBack').hidden = $('lesson').hidden = !(name === 'guide' && inLesson()); $('twoWays').hidden = inLesson(); $('lang').hidden = name !== 'begin'; $('playBack').hidden = name !== 'play'; $('mineBack').hidden = !['library', 'tutorial'].includes(name); $('name').hidden = !['begin', 'play'].includes(name); document.querySelector('main').classList.toggle('guiding', ['guide', 'lost'].includes(name)); scrollTo(0, 0); };
const say = t => { say.now = t; $('problem').textContent = T(t); $('problem').hidden = !t; }, pause = ms => new Promise(r => setTimeout(r, ms));

// ---- a scrambled cube, or a ready one
let mixed = null;
const HAND = [{ turn: "URF'" }, { turn: 'URF' }, { turn: 'ULF' }, { turn: "ULF'" }].map(act);
/** Five rows of three turns, Right and Left in turn, and between them the whole cube is turned: so every corner gets its turn. The corners are twisted half a click before. */
function mix() {
  const rnd = n => Math.floor(Math.random() * n), whole = [{ hold: 'FD' }, { hold: 'UR' }].map(act), rows = Array.from({ length: 5 }, (_, k) => { const from = rnd(2); return { turns: [0, 1, 2].map(i => HAND[(i + from) % 2 * 2 + rnd(2)]), then: k < 4 ? whole[k % 2] : null }; });
  mixed = rows.flatMap(r => [...r.turns, ...(r.then ? [r.then] : [])]).reduce((c, m) => move(c, m).next, move(solved(), OPEN).next);
  $('mixMoves').replaceChildren(...rows.map(r => { const e = document.createElement('li'), b = document.createElement('b'), t = document.createElement('span'); b.textContent = r.turns.map(m => T(called(m))).join(', '); t.textContent = r.then ? T(r.then.what === 'UR' ? 'then turn the whole cube left' : 'then tip it back: the front goes to the top') : ''; e.append(b, t); return e; }));
  new Drawing($('mixCube'), true).show(mixed);
}
$('scramble').onclick = () => { screen('mix'); mix(); };
$('mixNew').onclick = mix;
$('mixGo').onclick = () => begin(mixed, 'scramble');
$('mixBack').onclick = $('bankBack').onclick = $('mineBack').onclick = $('playBack').onclick = () => screen('begin');
const play = async () => { say(''); screen('play'); address('turn'); await openFree(); freeAgain(); };
$('free').onclick = play; $('tutorialLink').onclick = () => { say(''); screen('tutorial'); };
const pictures = (list, cubes) => [...list.querySelectorAll('canvas')].forEach((e, i) => new Drawing(e, true).show(cubes[i]));
let bank = null;
const loaded = async () => { try { bank ||= await (await fetch('cubes.json', { cache: 'no-cache' })).json(); say(''); return true; } catch { say('The cubes could not be loaded. Check your connection and try again.'); return false; } };
/** Straight to one of the three steps: the first ready cube, at the page where this step begins. */
Object.keys(STAGES).forEach(stage => { $('step' + STAGES[stage][0]).onclick = async () => { if (await loaded()) begin(ready(bank[0]), 'bank', null, false, stage, true); }; });
$('choose').onclick = async () => {
  if (!await loaded()) return;
  screen('bank'); const shown = bank.filter(c => !c.example), cubes = shown.map(ready);
  $('list').replaceChildren(...shown.map((c, i) => row(T(c.name), T(about(cubes[i])), () => begin(cubes[i], 'bank')))); [...$('list').children].forEach((b, i) => { b.dataset.cube = shown[i].id; }); pictures($('list'), cubes);
};

// ---- guiding
const drawing = new Drawing($('cube')), voice = new Voice(line); drawing.signed = set.now.signs;
drawing.sound = { slide: ms => voice.on && click.slide(ms), click: quiet => voice.on && click.click(quiet), stop: () => click.stop() };      // voice off: no click either (#274)
let parts = [], from = 'bank', steps = [], at = 0, busy = false, moving = false, turned = 0, waits = null;      // the steps are made from parts (parts.js). turned: movements of this page that the drawing has made; moving: it makes one now; waits: after a reload the page waits after so many of them, and goes on from there (#223)
const wayNow = () => parts[parts.length - 1].way, build = () => { steps = made(parts, from); bar.jumped = -1; }, lookOf = s => `${s.title} ${packed(s.after)}`;
// What is kept: the last cube, the last five without a name (another cube must not wipe one out: Boaz, issue 46), and the ones with a name: {time, list: [{id, name, parts, at, ...}]}.
// Some browsers keep nothing for a page: then at least until it is closed.
const SPEED = KEEP + '-pace', LANG = KEEP + '-lang', SOUND = KEEP + '-sound';
let mine = null;                                                    // the id of the cube that is being solved
let linkedAt = -1;                                                  // the page that a link opened: there the line says that it is an example (#219, #220)
const start = k => k.parts[0].cube;
const good = k => { try { return !!k.parts.length && made(k.parts, k.from).length > 0; } catch { return false; } };      // one that this version can't read any more is left out
const own = store({ key: KEEP, start, good }), { read, write, last: kept, way: lastWay } = own;
voice.on = (read(SOUND) || { on: true }).on;                          // the speaker: the choice holds for every cube and the next visit
let pace = read(SPEED)?.pace; if (!PACE.reader[pace]) pace = 'normal';
/** Where the reader is, for a reload: also how many movements of the page are done (#223). step: only a movement more: quick, the lists follow with the next page. */
const keep = (step = false) => {
  if (inLesson()) { address(`lesson=${from};${at};${outer ? 1 : 0};${turned}`); return; }      // no cube of the reader's: only a reload finds it again
  const k = { parts, from, at, turned, look: lookOf(steps[at]), id: mine }; if (step) write(KEEP, { ...k, time: Date.now() }); else own.save(k); address('cube=' + short(k));
};
const MIND = m => (m ? `${m.done}${m.turned ? 't' : ''}` : ''), short = k => [k.from, k.id || '', `${k.at}.${k.turned}`, sum(k.look), ...k.parts.map(p => [p.cube, p.way, p.open ? p.open.stage + (p.open.intro ? '.' : p.open.end ? '!' : '') : '', p.cut, MIND(p.open?.mine)].join())].join(';');
function long(t) {
  try {
    const [source, id, at, look, ...l] = t.split(';'), parts = l.map(p => { const [cube, way, stage, cut, mind] = p.split(','), name = stage.replace(/[.!]/, ''); if (!['beginner', 'advanced'].includes(way) || stage && !STAGES[name]) throw new Error('no part'); unpacked(cube); return { cube, way, open: stage ? { stage: name, intro: stage.endsWith('.'), end: stage.endsWith('!'), mine: mind ? { done: parseInt(mind, 10), turned: mind.endsWith('t') } : null } : null, cut: +cut || 0 }; });
    const [page, turned] = at.split('.'), k = { parts, from: source, at: +page, turned: turned === undefined ? undefined : +turned, sum: look, id: id || null }; return good(k) ? k : null;
  } catch { return null; }
}
/** The step where a kept cube goes on. The app may have changed since: then the step that looks the same. A finished one begins again. */
const stepOf = (steps, k) => { const all = steps.map(lookOf), look = k.look, same = t => (look ? t === look : sum(t) === k.sum), i = all[k.at] && same(all[k.at]) ? k.at : Math.max(0, all.findIndex(same)); return steps[i].end ? 0 : i; };
/** So many movements of page i are done; null: an older version kept no number. */
const doneOf = (i, n) => (Number.isInteger(n) && n >= 0 && !steps[i].end ? Math.min(n, steps[i].turn.length) : null);

// ---- or entered by hand, colour by colour (#188). What is there is kept; it is in the address too, for a browser that keeps nothing.
const spelled = (c, side) => FIELDS.map(id => c[id] || '-').join('') + side;      // the address of these pages, for a browser that keeps nothing: a letter for each field, and the side
const BYHAND = KEEP + '-hand', COLOURS = Object.fromEntries(Object.entries({ W: '#f4f4f2', Y: '#fbd62f', O: '#f0692b', R: '#d8303a', G: '#5bc95a', B: '#2c5aa8' }).map(([k, v]) => [k, [v, NAMES[k]]])), handView = new Map();
const byhand = byHand({ section: $('hand'), colours: COLOURS, many: 13, sides: SIDES, check: sound, T, words: FIELD, leave: () => screen('begin'),
  draw(el, c, side, wrong, turn) {      // small, as it is held for this side; turn: first the turn that the reader makes
    if (!handView.has(el)) handView.set(el, new Drawing(el, true)); const d = handView.get(el); d.closed = true; const cube = n => ({ ...solved(), pose: Object.fromEntries(PIECES.map(q => [q, heldFor(n)])) }), marks = [...new Set(wrong.map(id => id.split('|')[0]))].map(piece => ({ piece, colour: 'orange' }));
    d.paint = painted(c); d.stop(); if (!turn) { d.show(cube(side), marks); return; }
    d.show(cube(side - 1)); d.play(cube(side - 1), act({ hold: TURNS[side][2] }), []).then(done => done && d.show(cube(side), marks));
  },
  keep: k => { write(BYHAND, { ...k, time: Date.now() }); address('hand=' + spelled(k.c, k.side)); },
  done: (c, side) => mineIs(fitting(c, side), side) });
/** The cubes that have the sides that were entered, each side held any way round (#203), as the reader holds the cube now. */
const fitting = (c, side) => canBe(c).map(k => asHeld(k, side));
/** Is this your cube? All six sides, in two pictures. What was entered stays, also when the guiding has begun: it is 78 taps, and a field can still be put right. */
let checked = null, checkAt = '', others = null, came = null;      // others: "No" shows the next cube that fits, if there is one; came: {colours, back} when it is from photos
function isIt(cube, marks = []) { checked = cube; saved = own.named().find(k => start(k) === first(cube, 'beginner').cube)?.id || null; nameHere(null); tick(); screen('check'); address(checkAt); $('checkBack').hidden = !came; new Drawing($('checkCube'), true).show(cube, marks); new Drawing($('checkOther'), true).show(move(cube, act({ hold: 'DL' })).next, marks); }
function mineIs(all, side, n = 0) { const c = all[n]; came = null; others = n + 1 < all.length ? () => mineIs(all, side, n + 1) : null; $('checkNo').textContent = T(others ? 'No, another one' : 'No, change it'); $('checkHold').textContent = T(AS_HELD); $('checkHard').hidden = true; checkAt = 'check=' + spelled(c, side); isIt(entered(c, side)); }
$('checkYes').onclick = () => begin(checked, came ? 'photos' : 'hand', null, false, null, false, saved);
// "Save": in "My cubes" with a name, also when it is never started (#51)
let saved = null;      // the id of this cube in "My cubes", if it has a name there
function tick() { const b = $('save'); b.querySelector('svg').toggleAttribute('hidden', !saved); b.setAttribute('aria-label', T(saved ? 'Saved' : 'Save')); b.title = saved ? T('Change the name') : ''; }
function nameHere(form) { const row = $('checkYes').parentNode; if (row.nextElementSibling) row.nextElementSibling.remove(); row.hidden = !!form; if (form) { row.after(form); form.ready(); } }
$('save').onclick = () => {
  const old = own.named().find(k => k.id === saved), n = 1 + Math.max(0, ...own.named().map(k => +(/^(?:Cube|קובייה) (\d+)$/.exec(k.name) || [])[1] || 0)), back = () => { nameHere(null); tick(); $('save').focus(); };
  nameHere(nameForm(old ? old.name : T(`Cube ${n}`), name => {
    const parts = [first(checked, lastWay())], k = old || own.recent().find(k => start(k) === parts[0].cube) || { parts, from: came ? 'photos' : 'hand', at: 0, turned: 0, look: lookOf(made(parts, came ? 'photos' : 'hand')[0]), time: Date.now(), id: Date.now().toString(36) };
    saved = k.id; own.call(k, name); back();
  }, back));
};
$('checkNo').onclick = () => { if (came) byHandAgain({ c: came.colours, side: 0, turned: false }); else (others || byHandAgain)(); };      // from photos: all six sides by hand, filled with what was read, so that a field can be put right
$('checkBack').onclick = () => came.back();

// ---- from six photos (#236). The first photo is in front, as it was taken
const AS_HELD = 'As you hold it now: the front, the top and the left.', FRONT = n => `Hold it so that the side in photo ${n} is in front, the same way up. You see the front, the top and the left.`;
/** The pieces with a field that was hard to read, for the pink frames. */
const hardOnes = (c, unsure) => SPOTS.filter(s => s.fields.some(id => unsure.includes(id))).map(s => ({ piece: HOME.get(s.kind + s.fields.map(id => c[id]).join('')), colour: 'orange' }));
function photographed(c, unsure, n, back) { came = { colours: c, back }; others = null; $('checkNo').textContent = T('No, change it'); $('checkHold').textContent = T(FRONT(n)); $('checkHard').hidden = !unsure.length; checkAt = `check=${spelled(c, 0)}p${n}`; isIt(entered(c, 0), hardOnes(c, unsure)); }
const MOST = 4, fits = none({ screen, hold: () => T(whichHold), fresh: () => pictured.fresh(), words: NONE }); let whichHold = '';
/** The photos fit more than one cube: the reader chooses, the app never does (#58). Each one from the front and from behind, the likeliest first. */
function which(all, n) {
  return function ask() {
    screen('which'); address(''); whichHold = `the side in photo ${n} in front, the same way up`; $('whichHold').textContent = T(FRONT(n).replace(' You see the front, the top and the left.', ' Which one is yours?'));
    const box = $('cubes'), views = all.map(o => { const c = entered(o.c, 0); return [c, move(c, act({ hold: 'DL' })).next]; });
    box.replaceChildren(...all.map((o, i) => { const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', T(`Cube ${i + 1}`)); b.append(...views[i].map(() => { const e = document.createElement('canvas'); e.className = 'cube'; return e; })); b.onclick = () => photographed(o.c, o.unsure, n, ask); return b; }));
    const draw = () => views.forEach((l, i) => l.forEach((c, k) => new Drawing(box.children[i].children[k], true).show(c))); draw(); if (fits()) draw();
  };
}
$('whichBack').onclick = () => screen('begin');
const pictured = album({ screen, T, found(cubes, unsures, n) {
  const all = cubes.map((c, i) => ({ c: c.colours, unsure: unsures[i] })).filter(o => { try { return !!entered(o.c, 0); } catch { return false; } }).slice(0, MOST);      // only one that the app can solve
  return !all.length ? null : all.length > 1 ? which(all, n) : () => photographed(all[0].c, all[0].unsure, n, () => screen('begin'));
} });
$('hand').addEventListener('click', e => {      // between two fields: the nearer one
  if (!e.target.matches('.face')) return; const b = e.target.getBoundingClientRect(), field = n => e.target.querySelector(`[data-key="${n}"]`), side = SIDES.find(s => field(s.cells[0][0])); field(nearest(side, (e.clientX - b.left) / b.width, (e.clientY - b.top) / b.height)).click();
});
const byHandAgain = (k = read(BYHAND)) => { say(''); screen('hand'); byhand.open(k); };
$('byHand').onclick = () => byHandAgain();
const whole = k => FIELDS.every(id => k.c[id]) && SIDES[k.side] && !possible(k.c).why, unhand = t => ({ c: Object.fromEntries(FIELDS.map((id, i) => [id, t[i]]).filter(([, k]) => COLOURS[k])), side: +t[FIELDS.length] || 0, turned: false });

// ---- my cubes: the last five without a name, and those with a name, each where the reader left it
const nameOf = (k, last) => T(last ? 'Last cube' : { photos: 'The cube from your photos', hand: 'The cube you entered', scramble: 'The scrambled cube' }[k.from] || 'The cube you chose');
const { library, nameForm } = myCubes({ T, show: () => screen('library'), lasts: () => own.lasts,
  list: () => own.list(nameOf).map(c => { const { k } = c, steps = made(k.parts, k.from), i = stepOf(steps, k), n = STAGES[steps[i].stage]; return { ...c, cube: steps[i].cube, line: n ? `Step ${n[0]} of 3: ${n[1]}` : steps[k.at]?.end ? 'Done. Tap to start again.' : 'From the start' }; }),
  draw: (l, cubes) => l.forEach((e, i) => new Drawing(e, true).show(cubes[i])), open: c => begin(null, c.k.from, c.k), call: (c, name) => own.call(c.k, name), remove: c => own.remove(c.k) });

/** A phone lets a page speak only after a tap: this one, or after a reload the next one. */
const wake = () => { voice.unlock(); click.unlock(); };
function unlock(still) { if (still) addEventListener('click', wake, { once: true, capture: true }); else wake(); }
/** All cubes of the page "Tutorial" are one row of "My cubes", so that they don't push out the reader's own; one with a name stays. */
const idOf = taught => (taught && !own.named().some(k => k.id === 'tutorial') ? 'tutorial' : own.idFor({ parts }));
/** last: a kept cube, to go on with. still: after a reload. stage: straight to this step. */
function begin(cube, kind, last = null, still = false, stage = null, taught = false, id = null) {      // id: this cube has a name already
  linkedAt = -1; unlock(still); if (!still) opener.opened(); from = kind; parts = last ? last.parts : [first(cube, lastWay())]; mine = last?.id || id || idOf(taught); build();      // the same cube again is not a second row
  at = last ? stepOf(steps, last) : stage ? bar.jumped = steps.findIndex(s => s.stage === stage) : 0; screen('guide'); const done = last && doneOf(at, last.turned);
  if (still) again(done); else go(at, done || 0);
}
/** Where the reader was before a reload: it waits there, and Next plays the rest of the page. */
function again(done) { halt(done); keep(); line('Press Next to go on.'); }
/** A lesson, over the cube that is being solved, or from the first screen. outer: that cube, where the reader left it; Back, or Next on the last page, goes on with it. */
let outer = null;
function teach(name, page = 0, back = null, still = false, done = null) { unlock(still); outer = back; from = name; parts = [lessonPart(lastWay())]; build(); at = Math.min(page, steps.length - 1); $('lesson').textContent = T(LESSONS[name][0]); screen('guide'); if (still) again(doneOf(at, done)); else go(at); }
/** done: the reader has seen the last page. */
function leave(done = false) { const back = outer, step = done && LESSONS[from][1] === 'step'; halt(); outer = null; if (back) begin(null, back.from, back, true); else if (step) $('step1').click(); else { from = 'bank'; screen('tutorial'); } }
$('puzzle').onclick = () => { say(''); teach('puzzle'); }; $('skipIntro').onclick = () => { bar.jumped = steps.findIndex(s => s.stage !== 'intro'); go(bar.jumped); };
$('lessonBack').onclick = () => leave();
for (const b of document.querySelectorAll('[data-lesson]')) b.onclick = () => { keep(); halt(); teach(b.dataset.lesson, 0, kept()); };
/** The two ways, and the small line under the heading. */
function ways() {
  const s = steps[at], then = pending(parts, steps, at); document.querySelectorAll('[data-way]').forEach(b => b.setAttribute('aria-pressed', b.dataset.way === wayNow()));
  $('part').textContent = then ? T(`${then === 'advanced' ? 'Advanced' : 'Beginner'} starts after this ${{ stars: 'star', leaves: 'leaf' }[s.stage] || 'corner'}.`) : at === bar.jumped && s.stage !== 'intro' ? T(at === linkedAt ? 'This is an example.' : 'Your cube must look like this now.') : s.big ? T(`White-${NAMES[s.colour]} corner`) : s.part ? T(s.part) : '';
}
/** The title; the moves of a sequence stand there one after the other, the one that comes now is dark. */
function heading(s, now = -1) {
  const h = $('title'); h.className = s.big ? 'big moves' : s.sequence ? s.sequence.length > 7 ? 'moves long' : 'moves' : ''; h.dir = s.big || s.sequence ? 'ltr' : 'auto'; if (!s.sequence) { h.textContent = T(s.title); return; }
  h.replaceChildren(...s.sequence.flatMap((m, i) => { const e = document.createElement('span'); e.className = i === now || now < 0 ? 'now' : 'seq'; e.textContent = T(m); return i ? [' ', e] : [e]; }));
}
function paint(s) {
  const [n, name, anchor] = STAGES[s.stage] || [];
  $('tips').hidden = s.stage !== 'stars'; $('lesson').textContent = inLesson() ? T(LESSONS[from][0]) : '';
  $('where').textContent = inLesson() ? T(`Page ${at + 1} of ${steps.length}`) : s.page ? T(`Introduction · ${s.page[0]} of ${s.page[1]}`) : n ? T(`Step ${n} of 3: ${name}${s.count === null ? '' : ` · ${s.count} of ${ALL[s.stage]} done`}`) : ''; ways();
  const to = bar.ahead(); $('skip').disabled = !to; $('skip').title = to ? T(to.s.end ? 'Skip to the end' : number(to.i) < 1 ? 'Skip to your cube' : `Skip to Step ${number(to.i)}`) : ''; heading(s);
  const m = $('more'); m.replaceChildren(); if (n && !s.solved) { const a = document.createElement('a'); a.href = `../../guides/polaris-cube/#${anchor}`; a.target = '_blank'; a.textContent = T(`Step ${n} in the guide`); m.append(a); }
  $('back').disabled = $('first').disabled = !at; $('back').title = T('Back'); $('first').title = T('Back to the start of the step. Twice: the previous step'); for (const b of ['back', 'first', 'skip']) $(b).setAttribute('aria-label', $(b).title);
}
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
// The text. With the voice: one sentence, the subtitle. Without it the sentences roll like the credits of a film: the newest comes in at the bottom, dark, and pushes the older ones up, pale (issue 95).
// The box keeps its place and height, so the page and the cube don't move. The reader can scroll back; then the text waits until they let go.
let newText = true, inHand = false, letGo = 0;                             // newText: the next sentence begins a new text; inHand: the reader has the text in hand
function line(t) {
  const now = $('subtitle'), text = T(t), was = now.textContent;
  if (newText) { $('rolled').querySelectorAll('.old').forEach(e => e.remove()); newText = false; } else if (was === text) return;
  else if (was) { const o = document.createElement('p'); o.className = 'old'; o.textContent = was; now.before(o); const all = $('rolled').querySelectorAll('.old'); if (all.length > PACE.oldLines) all[0].remove(); }
  now.textContent = text; roll();
}
function roll() {
  const box = $('rolled'), mine = ++roll.run; if (voice.on || inHand) return;
  const from = box.scrollTop, now = $('subtitle'), to = now.offsetHeight > box.clientHeight + 2 ? now.offsetTop - box.offsetTop : box.scrollHeight - box.clientHeight + 1, over = drawing.clock(PACE.roll);      // a sentence longer than the box: its beginning
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { box.scrollTop = to; return; }
  const go = () => { if (mine !== roll.run) return; const f = over(); box.scrollTop = from + (to - from) * f * (2 - f); if (f < 1) requestAnimationFrame(go); }; go();
}
roll.run = 0; stays($('rolled'), $('subtitle'), () => !voice.on);      // also after the phone is turned (#312)
const hand = on => { if (voice.on) return; clearTimeout(letGo); inHand = true; roll.run++; if (!on) letGo = setTimeout(() => { inHand = false; if (busy && !bar.paused) roll(); }, PACE.letGo); };
for (const [event, on] of [['touchstart', true], ['touchend', false], ['touchcancel', false], ['wheel', false]]) $('rolled').addEventListener(event, () => hand(on), { passive: true });
// How fast it goes, with the voice and without it (#212): the reader's choice, one button for the voice, the text, the pauses and the movements. It is kept for the next visit.
const tempo = () => PACE.reader[pace];
voice.speed = tempo; voice.held = () => inHand; voice.time = t => timeFor(T(t));
function quiet() { drawing.rate = bar.rush ? PACE.fast : tempo(); $('rolled').classList.toggle('off', !voice.on); speed.show(pace); Speed.spoken(voice.audio, PACE.spoken[pace]); }
/** The speaker at the top: off at once, also in the middle of a sentence or while the voice is loading (#8, #21); the step goes on with the text. */
function speaker() { const b = $('sound'); b.className = voice.on ? '' : 'muted'; b.title = T(voice.on ? 'Turn the voice off' : 'Turn the voice on'); b.setAttribute('aria-label', b.title); quiet(); }
$('sound').onclick = () => { voice.turn(!voice.on); write(SOUND, { time: Date.now(), on: voice.on }); speaker(); bar.show(bar.waits); if (voice.on && !busy) go(at, waits || 0); else roll(); };
// The buttons under the drawing, Pause and >> too: ../../shared/bar.js
const bar = new Bar({ T, voice, now: () => ({ steps, at, busy, turned }), number: i => number(i), go: i => (waits !== null && i !== bar.jumped && [at, at + 1].includes(i) ? go(at, waits) : go(i)), next, runOn: () => runOn(), hurried: quiet, rushes: () => { through = false; }, goal: i => number(at) >= 1 || number(i) < 9, auto: { box: $('pace'), PACE } }), { auto } = bar; bar.waits = true;
const speed = new Speed({ box: $('pace'), PACE, turned: to => { pace = to; write(SPEED, { time: Date.now(), pace }); quiet(); if (through && !bar.rush) drawing.rate = PACE.fast; } });      // below Auto
// Fast forward: a tap on >>, at any moment, stops the talk and runs at three times the speed, over as many pages as it takes, to the start of the next sub-step (parts.js). There the page begins as always (issue 83).
const runOn = () => waits !== null ? go(at, waits, true) : go(at + 1, 0, !!steps[at + 1] && !starts(parts, steps, at + 1));

/** The hidden faces float below the cube on every page (#217). */
const facesOf = s => s.shows || HIDDEN;      // shows: only these hidden faces; without the back and the bottom the cube is larger
/** The buttons over the drawing on this kind of page: the cube keeps clear of them. Also of "Moves" where it is hidden: the cube keeps its size and its place. */
drawing.boxes = () => { const at = $('cube').getBoundingClientRect(); return ['pace', 'movesBtn', drawing.page.split(' ')[1]].filter(Boolean).map(id => { const e = $(id), was = e.hidden; e.hidden = false; const r = e.getBoundingClientRect(); e.hidden = was; return [r.left - at.left, r.top - at.top, r.right - at.left, r.bottom - at.top]; }); };
/** What a page shows beside the cube or in its stead: the simple cube, large or as a small map (Step 1), the numbers of the corners, or moves as small cubes. */
function extras(s) { drawing.view = s.stage === 'leaves' ? VIEW3 : null; drawing.close = null; Object.assign(drawing, { simple: s.simple || null, numbers: s.numbers || null }); drawing.stays = s.stays; drawing.inSight = !!s.inSight; drawing.only = s.shows || null; drawing.out = s.out || ''; drawing.page = `${words.lang} ${s.stage === 'stars' ? 'tips' : s.map || s.was ? 'map' : ''}`; $('movesBtn').hidden = $('lostBtn').hidden = inLesson() || s.stage === 'intro'; $('skipIntro').hidden = inLesson() || s.stage !== 'intro'; $('map').hidden = !s.map && !s.was; if (s.map) map($('map'), s.map.front, s.map.numbers); if (s.was) before($('map'), s.was, camera(VIEW.yaw, VIEW.pitch).slice(6), s.stays); moves(!!s.chart, s.chart); }
/** The names of the moves over the cube: on their own page, and at any time with the button "Moves". Then the button says "Close"; the button back and a tap on the list close it too. */
function moves(on, which = null) { const box = $('chart'); $('cubebox').classList.toggle('asked', asked); if (on) { box.hidden = false; const c = steps[at].cube; chart(box, c.open ? c : move(c, OPEN).next, Array.isArray(which) ? '' : `${T(SAY.names.chart)} ${T(SAY.names.stroke)}`, camera(VIEW.yaw, VIEW.pitch).slice(6), Array.isArray(which) ? which : null); } else { box.hidden = true; box.replaceChildren(); } }
let asked = false, ours = false;      // ours: a line in the phone's history, so that its own Back only closes the list
let closing = false;      // the step back in the history is the list's own
const shut = () => { if (ours) { ours = false; closing = true; window.history.back(); } }, ask = (on, gone = false) => { if (asked === on) return; asked = on; if (on) { try { window.history.pushState({ moves: true }, ''); ours = true; } catch { ours = false; } } else if (gone) ours = false; else shut(); bar.menu(on); moves(on || !!steps[at].chart, on ? null : steps[at].chart); };
/** While the list is open every way back closes it, and the step is as it was (Boaz, 2026-12-31: "pressing moves no way back to the step I was"): one large button in place of the row, Back at the top, the phone's own. */
addEventListener('popstate', () => { const own = closing || asked; closing = false; if (asked) ask(false, true); if (own && !$('guide').hidden && steps.length) keep(); }); $('movesDone').onclick = () => ask(false);      // (another step back is a link into the app: its address must stay as it is)
$('movesBtn').onclick = () => ask(!asked); $('chart').onclick = () => { if (asked) ask(false); }; for (const b of ['back', 'out']) $(b).addEventListener('click', e => { if (asked) { e.stopImmediatePropagation(); ask(false); } }, true);
/** The outline that a sentence names flashes until the sentence is over: pink the piece, cyan its place (#202). In Hebrew too (Boaz, 2026-12-28); t is always the English sentence. */
const namedIn = t => ({ pink: 'orange', cyan: 'cyan' })[/highlighted in (pink|cyan)/.exec(t)?.[1]] || null;
/** What flashes while this is said: what its sentence names, or what it asks for itself (the 8 corners of Step 1, #284). */
const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches, flashOf = a => a.flash || namedIn(a.say);
/** The outlines on page i when so many of its movements are done. */
const marksAt = (i, done) => { const s = steps[i]; return done ? s.turn.slice(0, done).reduce(carried, s.marks) : i && s.acts.some(a => a.marks) ? steps[i - 1].marks : s.before; };
/** Shows step i. One thing after the other: a sentence, then the movement it speaks of, then the next sentence. */
async function go(i, done = 0, fast = false) {
  if (i >= steps.length) { leave(true); return; }               // the last page of a lesson.    done: movements of this step that the reader has made already; fast: it runs to the next sub-step
  if (i !== at + 1 || done || fast) newText = true;                       // another place: the old sentences don't belong to it
  if (asked) shut(); inHand = through = asked = false; bar.free(); const near = Math.abs(i - at) === 1; at = i; busy = true; moving = false; turned = done; waits = null; bar.hurry(fast); keep();
  const s = steps[i], mine = ++go.run, on = () => mine === go.run;
  const speak = async t => { while (true) { await bar.gate; if (!on()) return false; if (bar.rush) { $('subtitle').textContent = ''; newText = true; $('rolled').querySelectorAll('.old').forEach(e => e.remove()); return true; } if (through) { if ($('subtitle').textContent !== T(t)) voice.onSentence(t); return true; } const h = bar.holds, ok = await voice.say([t]); if (!on()) return false; if (ok) return true; if (h === bar.holds && !bar.rush && !through) return false; } };
  const wait = async ms => { for (let t = 0; t < ms && !bar.rush && !through; t += 50 * tempo()) { await bar.gate; if (!on()) return false; await pause(50); } await bar.gate; return on(); };
  const flashing = async (a, marks, saying) => { const colour = flashOf(a); if (!colour || calm()) return true; let over = false; saying.then(() => { over = true; }); return drawing.flash(s.picture || cube, marks, colour, () => over || through || bar.rush, () => bar.paused); };
  let cube = inside(s, done), acts = s.acts.filter(a => set.now.signs || a.say !== SAY.signs);      // without the signs nothing explains them (#272)
  if (done) { let n = 0; acts = acts.slice(acts.findIndex(a => a.move && ++n === done) + 1); }
  drawing.stop(); drawing.away = false; paint(s); bar.says('Pause'); bar.show(false);
  drawing.matters = matters(s); drawing.leaves = s.stage === 'leaves'; drawing.arrows = []; extras(s); drawing.faces = facesOf(s);
  let drawn = marksAt(i, done), aimed = null;       // the outlines that are on the cube now; the move whose arrow is there already
  if (!(await drawing.look(s.picture || cube, drawn, near && !done && !bar.rush && !calm() ? PACE.zoom : 0)) || !on()) return;      // near: the page after or before; from anywhere else it is another cube
  if (bar.looks(i) && !s.end) { $('subtitle').textContent = ''; if (!(await wait(PACE.autoLook))) return; }
  for (const a of acts) {
    if (a.shown !== undefined) { drawing.matters = a.shown; drawing.show(cube, drawn); }
    if (a.marks) {
      const saying = speak(a.say), [said, there] = await Promise.all([saying, wait(PACE.firstWords).then(async ok => ok && (same(drawn, a.marks) || await drawing.fade(s.picture || cube, drawn, a.marks, flashOf(a) ? PACE.outlineNamed : PACE.outline)) && flashing(a, a.marks, saying))]);
      if (!said || !there || !on()) return;
      drawn = a.marks;
    } else {
      if (a.aim) drawing.grow(cube, drawn, aimed = a.aim, PACE.arrow);      // its arrow, while the page still speaks about it
      if (a.move) { if (s.sequence) heading(s, done); hurryUp(); if (aimed !== a.move && (!s.sequence || s.arrows || !done || a.move.kind === 'hold')) drawing.grow(cube, drawn, a.move, PACE.arrow); aimed = null; }      // nobody waits for the arrow; it stays until the movement; in a sequence only the first move has one (#2, #3)
      if (a.flies) drawing.fly(cube, drawn, a.flies, PACE.arrow);
      if (!(await speak(a.say || a))) return;
    }
    if (a.rest && !(await wait(PACE.beforeMoves))) return;
    if (!a.move) continue;
    drawing.arrows = []; await bar.gate; if (!on()) return;
    if (s.sequence) heading(s, done); quiet(); hurryUp(); moving = true; const last = done === s.turn.length - 1, played = await drawing.play(cube, a.move, drawn, facesOf(s), !last && !!s.sequence); if (!on()) return; moving = false; if (!played) return;
    cube = move(cube, a.move).next; drawn = carried(drawn, a.move); turned = ++done; keep(true);
    if (through) { await bar.gate; if (!on()) return; if (done === s.turn.length) { go(at + 1); return; } }
  }
  drawing.arrows = drawing.flown(s.flies, cube); drawing.faces = facesOf(s); drawing.show(s.picture || cube, s.marks); if (s.sequence) heading(s);
  if (bar.rush && !s.end && !s.last) { await bar.gate; if (on()) runOn(); return; }
  if (s.end || s.last) auto.end();
  if (auto.on) {
    await auto.rest(s.wait ? auto.after(s.turn.length) : PACE.nextPage, tempo, () => bar.gate, () => !on() || bar.rush); if (!on()) return;
    if (bar.rush) return runOn();
    if (auto.on) return go(at + 1);
  }
  if (bar.rush) bar.hurry(false); busy = false; bar.says('Repeat'); bar.show(s.wait);
  if (!s.wait && !s.end) { await pause(PACE.nextPage / tempo()); if (await bar.left()) { if (on() && !busy) bar.show(true); return; } if (on() && !busy) go(i + 1); }
}
go.run = 0;
const hurryUp = () => { if (through) drawing.rate = PACE.fast; };
/** It stops, and shows the end of the page. done: after so many of its movements, to go on from there. */
function halt(done = null) { go.run++; auto.end(); busy = moving = through = false; bar.hurry(false); bar.free(); voice.stop(); drawing.stop(); drawing.away = false; const s = steps[at], part = done !== null && done < s.turn.length, cube = part ? inside(s, done) : s.after; turned = part ? done : s.turn.length; waits = part ? done : null; paint(s); if (part && s.sequence) heading(s, done); drawing.matters = matters(s); drawing.leaves = s.stage === 'leaves'; drawing.arrows = part ? [] : drawing.flown(s.flies, cube); extras(s); drawing.faces = facesOf(s); drawing.show(s.picture || cube, part ? marksAt(at, done) : s.marks); bar.says(part ? 'Go on' : 'Repeat'); bar.show(true); }
/** Next, before the movements of this page are over: the talk ends at once, they are all played, and then the next page comes. A second tap, also while the puzzle turns, goes straight to the next page (Boaz, #183). So with one tap for each page every movement is seen. */
let through = false;
function next() {
  if (steps[at].end) return;
  if (waits !== null) { go(at, waits); return; }
  if (!busy || turned >= steps[at].turn.length || through) { go(at + 1); return; }
  through = true; bar.hurry(false); if (!moving) hurryUp(); voice.stop(); bar.goOn();
}
/** The buttons at the two ends: to the next step, and back as in a music player (issue 36): to the start of this step; again within 2 seconds, or at the start already, to the start of the one before. */
const number = i => (steps[i].end ? 9 : steps[i].stage === 'start' ? .5 : (STAGES[steps[i].stage] || [0])[0]);      // 0: the introduction, .5: the reader's cube, before Step 1
// the other way: at once, or after the corner that is played now (parts.js)
document.querySelectorAll('[data-way]').forEach(b => { b.onclick = () => {
  if (b.dataset.way === wayNow()) return;
  const to = change(parts, from, at, inside(steps[at], moving ? turned + 1 : turned), b.dataset.way);
  parts = to.parts; build(); if (to.go === null) { keep(); ways(); } else go(to.go);
}; });
// lost: compare with how the cube should look, movement by movement backwards, and go on from there
let past = [], back = 0;
function compare(k) {
  back = k; const { step, done, cube } = past[k], last = done ? called(steps[step].turn[done - 1]) : '', see = look(cube.open ? cube : move(cube, OPEN).next); screen('lost');
  $('lostHold').textContent = T(SAY.hold(see.U, see.F));
  $('lostWhen').textContent = T(`${k ? `${k} move${k > 1 ? 's' : ''} back` : 'Now'}${last ? `, just after ${last}` : k === past.length - 1 ? ', the cube you started with' : ''}.`);
  $('lostNew').hidden = from !== 'photos'; $('lostNo').disabled = k === past.length - 1; new Drawing($('lostCube'), true).show(cube);
}
$('lostBtn').onclick = () => { halt(); past = history(steps, at); compare(0); };
$('lostNo').onclick = () => compare(back + 1); $('lostPhotos').onclick = () => { screen('begin'); pictured.fresh(); };
$('lostYes').onclick = () => {
  const { step, done } = past[back].on; screen('guide');
  if (done < steps[step].turn.length) go(step, done); else { at = step; again(null); }      // the rest of its movements
};
$('again').onclick = () => { halt(); parts = [{ ...parts[0], way: wayNow() }]; build(); go(0); $('where').textContent = T('Your cube must look like this, or press Home.'); };
const opener = wayBack({ key: KEEP, screens: SCREENS, screen, halt: () => { keep(); halt(); }, opens: { bank: () => $('choose').click(), library, tutorial: () => $('tutorialLink').click(), mix: () => (mixed ? screen('mix') : false), check: () => { if (!checked) return false; screen('check'); address(checkAt); } } });      // "Back", beside "Home"
$('restart').onclick = () => { if (asked) ask(false); if (!inLesson()) keep(); halt(); screen('begin'); };
document.onkeydown = e => { if ($('guide').hidden || e.target.closest('button,a')) return; const [on, off] = words.lang === 'he' ? ['ArrowLeft', 'ArrowRight'] : ['ArrowRight', 'ArrowLeft']; if (e.key === on) $('next').click(); if (e.key === off) $('back').click(); if (e.key === ' ') { e.preventDefault(); $('pause').click(); } };
new ResizeObserver(() => { if (!$('guide').hidden && drawing.last && !drawing.moving) drawing.show(...drawing.last); }).observe($('cubebox'));

// the language: a button on the first screen, and one beside the speaker while guiding (the step is said again), for the page and its voice
function language(lang) { turnPage(lang); voice.load(lang === 'he' ? 'voice/he/index.json' : 'voice/index.json'); speaker(); const other = lang === 'he' ? ['en', 'English', 'EN'] : ['he', 'עברית', 'עב']; for (const b of [$('lang'), $('lang2')]) [b.lang, b.title, b.textContent] = [other[0], other[1], b === $('lang') ? other[1] : other[2]]; $('lang2').setAttribute('aria-label', other[1]); say(say.now || ''); freeAgain(); pictured.again(); }
$('lang').onclick = $('lang2').onclick = () => { const lang = words.lang === 'he' ? 'en' : 'he'; try { localStorage.setItem(LANG, lang); } catch { /* not allowed here */ } language(lang); if (!$('guide').hidden) go(at, waits || 0); };
let spoken = 'en'; try { spoken = localStorage.getItem(LANG) || spoken; } catch { /* not allowed here */ }
language(spoken);

// Opened again: the first screen, with "My cubes". A reload, or an address with a cube: that one, where it was.
const blind = !document.createElement('canvas').getContext('webgl2'); if (blind) { say("This browser can't draw the cube."); $('ways').hidden = $('mine').hidden = true; }
/** A link from the guide (link.js). The reader's own cube stays in "My cubes". No such cube: the list; no such step: its first page. Here again with another link: that one. */
async function linked() {      // learn: a page of the introduction or of one move
  const a = linkOf(location.hash); if (!a) return false; if (at >= 0 && !$('guide').hidden) halt(); if (a.learn) { say(''); if (!LESSONS[a.learn]) screen('begin'); else { const page = name => lesson(name).findIndex(s => s.id === a.step), name = page(a.learn) < 0 && page('puzzle') >= 0 ? 'puzzle' : a.learn; teach(name, Math.max(0, page(name))); } return true; } if (!await loaded()) { screen('begin'); return true; }
  const c = bank.find(c => c.id === a.ready); if (!c) { screen('begin'); $('choose').click(); return true; }
  const taught = !$('tutorial').hidden; opener.opened(); outer = null; from = 'bank'; const cube = ready(c); parts = [first(cube, a.way)]; mine = idOf(taught); own.linked(mine, a.way); build(); at = bar.jumped = linkedAt = Math.max(0, pageOf(steps, a.step)); say(''); screen('guide'); unlock(true); go(at); return true;
}
addEventListener('hashchange', linked);
const hash = decodeURIComponent(location.hash.slice(1)), given = hash.startsWith('cube=') ? long(hash.slice(5)) : null;
if (blind) screen('begin'); else if (linkOf(location.hash)) linked(); else if (given) begin(null, given.from, given, true); else if (hash.startsWith('check=') && whole(unhand(hash.slice(6)))) { const k = unhand(hash.slice(6)), was = read(BYHAND), all = was && FIELDS.every(id => was.c[id]) ? fitting(was.c, k.side) : [], n = all.findIndex(c => FIELDS.every(id => c[id] === k.c[id])), photo = /p(\d+)$/.exec(hash); photo ? photographed(k.c, [], +photo[1], () => screen('begin')) : n < 0 ? mineIs([k.c], k.side) : mineIs(all, k.side, n); } else if (/^(hand|check)=/.test(hash)) byHandAgain(read(BYHAND) || unhand(hash.split('=')[1])); else if (hash.startsWith('lesson=') && LESSONS[hash.slice(7).split(';')[0]]) { const [name, page, back, done] = hash.slice(7).split(';'); teach(name, +page || 0, +back ? kept() : null, true, done ? +done : null); } else if (hash === 'turn') play(); else screen('begin');
globalThis.app = { get at() { return at; }, get turned() { return turned; }, get steps() { return steps; }, get busy() { return busy; }, go, drawing, PACE };      // for the tests
