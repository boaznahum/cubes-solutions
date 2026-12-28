// The page: a scrambled cube, a ready one or one of the reader's own -> guiding; and the live cube to turn (free.js). Everything runs in the browser.
import { byHand } from '../../shared/byhand.js';
import { menu } from '../../shared/menu.js';
import { Voice } from '../../shared/voice.js';
import { about, ready } from './bank.js';
import { PIECES, solved, step as move } from './cube.js';
import { Drawing } from './draw.js';
import { again as freeAgain, openFree } from './free.js';
import { LESSONS } from './lesson.js';
import { ABOUT, NOTES } from './notes.js';
import { PACE, timeFor } from './pace.js';
import { packed, unpacked } from './pack.js';
import { change, first, inside, lessonPart, made, pending, starts } from './parts.js';
import { ALL, STAGES, called, carried, history, matters, pieceAt } from './script.js';
import { NAMES, SAY } from './say.js';
import { FIELDS, SIDES, TURNS, asHeld, check as sound, cubes as canBe, entered, heldFor, nearest, paint as painted, possible } from './hand.js';
import { look } from './see.js';
import { VERSION } from './version.js';
import { OPEN, act } from './way.js';
import { FIELD, T, page as words, turnPage } from './words.js';

if (window.history.state?.again) window.history.replaceState(null, '');
const $ = id => document.getElementById(id), KEEP = 'polaris-guided', SCREENS = ['begin', 'library', 'bank', 'mix', 'hand', 'check', 'lost', 'guide', 'play'];      // begin: the first screen. ('polaris-cube' is the live cube of free.js)
$('version').textContent = VERSION; menu({ version: VERSION, notes: NOTES, ...ABOUT, hold: (on, left) => behindMenu(on, left) });
const inLesson = () => !!LESSONS[from];
const screen = name => { if (['begin', 'library'].includes(name)) address(''); SCREENS.forEach(s => { $(s).hidden = s !== name; }); $('tools').hidden = name !== 'guide' || inLesson(); $('lessonBack').hidden = $('lesson').hidden = !(name === 'guide' && inLesson()); $('twoWays').hidden = inLesson(); $('lang').hidden = name !== 'begin'; $('playBack').hidden = name !== 'play'; $('mineBack').hidden = name !== 'library'; $('name').hidden = !['begin', 'play'].includes(name); document.querySelector('main').classList.toggle('guiding', ['guide', 'lost'].includes(name)); scrollTo(0, 0); };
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
$('free').onclick = play;
/** One cube in a list: its picture, its name, a line about it. */
function row(title, line, onclick) {
  const b = document.createElement('button'), pic = document.createElement('canvas'), text = document.createElement('span'), name = document.createElement('b'), info = document.createElement('span');
  b.className = 'pick'; name.textContent = title; name.dir = 'auto'; info.textContent = line; pic.setAttribute('aria-hidden', 'true'); text.append(name, info); b.append(pic, text); b.onclick = onclick;
  return b;
}
const pictures = (list, cubes) => [...list.querySelectorAll('canvas')].forEach((e, i) => new Drawing(e, true).show(cubes[i]));
let bank = null;
const loaded = async () => { try { bank ||= await (await fetch('cubes.json', { cache: 'no-cache' })).json(); say(''); return true; } catch { say('The cubes could not be loaded. Check your connection and try again.'); return false; } };
/** Straight to one of the three steps: the first ready cube, at the page where this step begins. */
Object.keys(STAGES).forEach(stage => { $('step' + STAGES[stage][0]).onclick = async () => { if (await loaded()) begin(ready(bank[0]), 'bank', null, false, stage); }; });
$('choose').onclick = async () => {
  if (!await loaded()) return;
  screen('bank'); const cubes = bank.map(ready);
  $('list').replaceChildren(...bank.map((c, i) => row(T(c.name), T(about(cubes[i])), () => begin(cubes[i], 'bank')))); pictures($('list'), cubes);
};

// ---- guiding
const drawing = new Drawing($('cube')), voice = new Voice(line);
let parts = [], from = 'bank', steps = [], at = 0, busy = false, moving = false, jumped = -1, turned = 0;      // the steps are made from parts (parts.js). jumped: where a button to the start of a step went last; turned: movements of this page that the drawing has made; moving: it makes one now
const wayNow = () => parts[parts.length - 1].way, build = () => { steps = made(parts, from); jumped = -1; }, lookOf = s => `${s.title} ${packed(s.after)}`;
// What is kept: the last cube, the last five without a name (another cube must not wipe one out: Boaz, issue 46), and the ones with a name: {time, list: [{id, name, parts, at, ...}]}.
// Some browsers keep nothing for a page: then at least until it is closed.
const RECENT = KEEP + '-recent', MINE = KEEP + '-mine', SPEED = KEEP + '-pace', LANG = KEEP + '-lang', SOUND = KEEP + '-sound', memory = {};
let mine = null, lasts = true;                                      // the id of the cube that is being solved; does this browser keep anything?
const read = key => { let t = memory[key]; try { t = localStorage.getItem(key) || t; } catch { lasts = false; } try { return JSON.parse(t) || null; } catch { return null; } };
const write = (key, k) => { const t = JSON.stringify(k); memory[key] = t; try { localStorage.setItem(key, t); } catch { lasts = false; } };
const good = k => { try { return !!k.parts.length && made(k.parts, k.from).length > 0; } catch { return false; } };      // one that this version can't read any more is left out
const kept = () => { const k = read(KEEP); return k && k.parts && good(k) ? k : null; }, named = () => (read(MINE)?.list || []).filter(good), setNamed = list => write(MINE, { time: Date.now(), list });
voice.on = (read(SOUND) || { on: true }).on;                          // the speaker: the choice holds for every cube and the next visit
let pace = read(SPEED)?.pace; if (!PACE.reader[pace]) pace = 'normal';
const start = k => k.parts[0].cube, sum = t => { let h = 0; for (const c of t) h = h * 31 + c.charCodeAt(0) | 0; return (h >>> 0).toString(36); }, idOf = k => k.id || 'k' + sum(start(k));
/** The cubes without a name, the newest first, each once. */
const recent = () => { const names = new Set(named().map(x => x.id)), seen = new Set(); return [...(read(RECENT)?.list || []).filter(good), kept()].filter(Boolean).map(k => ({ ...k, id: idOf(k) })).sort((a, b) => (b.time || 0) - (a.time || 0)).filter(k => !names.has(k.id) && !seen.has(start(k)) && seen.add(start(k))); };
const setRecent = list => write(RECENT, { time: Date.now(), list: list.slice(0, 5) });
const keep = () => {
  if (inLesson()) { address(`lesson=${from};${at};${outer ? 1 : 0}`); return; }      // no cube of the reader's: only a reload finds it again
  const k = { parts, from, at, look: lookOf(steps[at]), time: Date.now(), id: mine }, list = named();
  if (list.some(x => x.id === mine)) { setRecent(recent()); setNamed(list.map(x => (x.id === mine ? { ...k, name: x.name } : x))); } else setRecent([k, ...recent().filter(x => x.id !== mine && start(x) !== start(k))]);
  write(KEEP, k); address('cube=' + short(k));
};
// The page's address carries the cube too (after #: it is never sent anywhere), so that a reload goes on with it, also where the browser keeps nothing.
const address = t => { try { window.history.replaceState(null, '', location.pathname + location.search + (t && '#' + t)); } catch { /* not allowed here */ } };
const MIND = m => (m ? `${m.done}${m.turned ? 't' : ''}` : ''), short = k => [k.from, k.id || '', k.at, sum(k.look), ...k.parts.map(p => [p.cube, p.way, p.open ? p.open.stage + (p.open.intro ? '.' : p.open.end ? '!' : '') : '', p.cut, MIND(p.open?.mine)].join())].join(';');
function long(t) {
  try {
    const [source, id, at, look, ...l] = t.split(';'), parts = l.map(p => { const [cube, way, stage, cut, mind] = p.split(','), name = stage.replace(/[.!]/, ''); if (!['beginner', 'advanced'].includes(way) || stage && !STAGES[name]) throw new Error('no part'); unpacked(cube); return { cube, way, open: stage ? { stage: name, intro: stage.endsWith('.'), end: stage.endsWith('!'), mine: mind ? { done: parseInt(mind, 10), turned: mind.endsWith('t') } : null } : null, cut: +cut || 0 }; });
    const k = { parts, from: source, at: +at, sum: look, id: id || null }; return good(k) ? k : null;
  } catch { return null; }
}
/** The step where a kept cube goes on. The app may have changed since: then the step that looks the same. A finished one begins again. */
const stepOf = (steps, k) => { const all = steps.map(lookOf), look = k.look, same = t => (look ? t === look : sum(t) === k.sum), i = all[k.at] && same(all[k.at]) ? k.at : Math.max(0, all.findIndex(same)); return steps[i].end ? 0 : i; };
const lastWay = () => { const k = read(KEEP); return k?.parts ? k.parts[k.parts.length - 1].way : k?.way || 'beginner'; };      // a deleted cube leaves only its way

// ---- or entered by hand, colour by colour (#188). What is there is kept; it is in the address too, for a browser that keeps nothing.
const spelled = (c, side) => FIELDS.map(id => c[id] || '-').join('') + side;      // the address of these pages, for a browser that keeps nothing: a letter for each field, and the side
const BYHAND = KEEP + '-hand', COLOURS = Object.fromEntries(Object.entries({ W: '#f4f4f2', Y: '#fbd62f', O: '#f0692b', R: '#d8303a', G: '#5bc95a', B: '#2c5aa8' }).map(([k, v]) => [k, [v, NAMES[k]]])), handView = new Map();
const byhand = byHand({ section: $('hand'), colours: COLOURS, many: 13, sides: SIDES, check: sound, T, words: FIELD, leave: () => screen('begin'),
  draw(el, c, side, wrong, turn) {      // small, as it is held for this side; turn: first the turn that the reader makes
    if (!handView.has(el)) handView.set(el, new Drawing(el, true)); const d = handView.get(el), cube = n => ({ ...solved(), pose: Object.fromEntries(PIECES.map(q => [q, heldFor(n)])) }), marks = [...new Set(wrong.map(id => id.split('|')[0]))].map(piece => ({ piece, colour: 'orange' }));
    d.paint = painted(c); d.stop(); if (!turn) { d.show(cube(side), marks); return; }
    d.show(cube(side - 1)); d.play(cube(side - 1), act({ hold: TURNS[side][2] }), []).then(done => done && d.show(cube(side), marks));
  },
  keep: k => { write(BYHAND, { ...k, time: Date.now() }); address('hand=' + spelled(k.c, k.side)); },
  done: (c, side) => mineIs(fitting(c, side), side) });
/** The cubes that have the sides that were entered, each side held any way round (#203), as the reader holds the cube now. */
const fitting = (c, side) => canBe(c).map(k => asHeld(k, side));
/** Is this your cube? All six sides, in two pictures. What was entered stays, also when the guiding has begun: it is 78 taps, and a field can still be put right. */
let checked = null, others = null;      // others: "No" shows the next cube that fits, if there is one
function mineIs(all, side, n = 0) { const c = all[n]; others = n + 1 < all.length ? () => mineIs(all, side, n + 1) : null; $('checkNo').textContent = T(others ? 'No, another one' : 'No, change it'); checked = entered(c, side); screen('check'); address('check=' + spelled(c, side)); new Drawing($('checkCube'), true).show(checked); new Drawing($('checkOther'), true).show(move(checked, act({ hold: 'DL' })).next); }
$('checkYes').onclick = () => begin(checked, 'hand');
$('checkNo').onclick = () => (others || byHandAgain)();
$('hand').addEventListener('click', e => {      // between two fields: the nearer one
  if (!e.target.matches('.face')) return; const b = e.target.getBoundingClientRect(), field = n => e.target.querySelector(`[data-key="${n}"]`), side = SIDES.find(s => field(s.cells[0][0])); field(nearest(side, (e.clientX - b.left) / b.width, (e.clientY - b.top) / b.height)).click();
});
const byHandAgain = (k = read(BYHAND)) => { say(''); screen('hand'); byhand.open(k); };
$('byHand').onclick = () => byHandAgain();
const whole = k => FIELDS.every(id => k.c[id]) && SIDES[k.side] && !possible(k.c).why, unhand = t => ({ c: Object.fromEntries(FIELDS.map((id, i) => [id, t[i]]).filter(([, k]) => COLOURS[k])), side: +t[FIELDS.length] || 0, turned: false });

// ---- my cubes: the last five without a name, and those with a name, each where the reader left it
function cubes() {
  const last = kept() && idOf(kept()), name = k => T(k.id === last ? 'Last cube' : { scramble: 'The scrambled cube', hand: 'The cube you entered' }[k.from] || 'The cube you chose');
  return [...recent().map(k => ({ k, name: name(k) })), ...named().sort((a, b) => b.time - a.time).map(k => ({ k, name: k.name, saved: true }))];
}
function library() {
  const all = cubes().map(c => { const steps = made(c.k.parts, c.k.from), i = stepOf(steps, c.k), n = STAGES[steps[i].stage]; return { ...c, cube: steps[i].cube, line: n ? `Step ${n[0]} of 3: ${n[1]}` : steps[c.k.at]?.end ? 'Done. Tap to start again.' : 'From the start' }; });
  screen('library'); $('mineNone').hidden = !!all.length; $('mineHow').hidden = !all.length; $('mineLost').hidden = lasts;
  $('mineList').replaceChildren(...all.map(c => {
    const box = document.createElement('div'); box.className = 'own';
    box.append(row(c.name, T(c.line), () => begin(null, c.k.from, c.k)), symbol('M4 20l1-4.5L16.5 4a2.1 2.1 0 0 1 3 3L8.5 19zM14.5 6l3.5 3.5', `${T(c.saved ? 'Edit' : 'Name it')}: ${c.name}`, () => naming(box, c)), symbol('M4 7h16M9 7V4h6v3M6.5 7l1 13h9l1-13M10.2 11v5.5M13.8 11v5.5', `${T('Delete')}: ${c.name}`, () => deleting(box, c))); return box;
  }));
  pictures($('mineList'), all.map(c => c.cube));
}
/** A button of the row, only a symbol: a pencil, a trash. */
function symbol(path, name, onclick) { const b = document.createElement('button'); b.className = 'link'; b.title = name; b.setAttribute('aria-label', name); b.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${path}"/></svg>`; b.onclick = onclick; return b; }
/** The row asks once; then this cube is gone, and no other one (issue 43). */
function deleting(box, { k, name, saved }) {
  const ask = document.createElement('p'), title = document.createElement('b'), yes = document.createElement('button'), no = document.createElement('button');
  box.style.minHeight = `${box.offsetHeight}px`; box.setAttribute('role', 'group'); title.textContent = name; title.dir = 'auto'; ask.append(T('Delete this cube?'), ' ', title); yes.textContent = T('Yes, delete'); no.textContent = T('No'); no.onclick = library;
  yes.onclick = () => { const rest = recent().filter(x => x.id !== k.id), last = kept(); if (last && idOf(last) === k.id) write(KEEP, { time: Date.now(), way: lastWay() }); if (saved) setNamed(named().filter(x => x.id !== k.id)); setRecent(rest); library(); };
  box.replaceChildren(ask, yes, no); no.focus();
}
/** The row turns into a field for the name. */
function naming(box, { k, name, saved }) {
  const form = document.createElement('form'), field = document.createElement('input'), [ok, no] = ['OK', 'Cancel'].map(t => { const b = document.createElement('button'); b.type = 'button'; b.textContent = T(t); return b; });
  form.className = 'naming'; field.maxLength = 30; field.dir = 'auto'; field.value = saved ? name : ''; field.placeholder = T('A name for this cube'); field.setAttribute('aria-label', field.placeholder); field.enterKeyHint = 'done'; ok.className = 'go'; ok.type = 'submit'; no.onclick = library;
  form.onsubmit = e => {
    e.preventDefault(); const now = field.value.trim(); if (!now) { field.focus(); return; }
    if (saved) setNamed(named().map(x => (x.id === k.id ? { ...x, name: now } : x))); else { setNamed([...named(), { ...k, name: now }]); setRecent(recent()); }      // the same id: from now on it is a named one
    library();
  };
  form.append(field, ok, no); box.replaceChildren(form); field.focus(); field.select(); form.scrollIntoView({ block: 'nearest' });
}
$('mine').onclick = library;

/** A phone lets a page speak only after a tap: this one, or after a reload the next one. */
function unlock(still) { if (still) addEventListener('click', () => voice.unlock(), { once: true, capture: true }); else voice.unlock(); }
/** last: a kept cube, to go on with. still: after a reload. stage: straight to this step. */
function begin(cube, source, last = null, still = false, stage = null) {
  unlock(still); from = source; parts = last ? last.parts : [first(cube, lastWay())]; mine = last?.id || recent().find(k => start(k) === start({ parts }))?.id || Date.now().toString(36); build();      // the same cube again is not a second row
  at = last ? stepOf(steps, last) : stage ? jumped = steps.findIndex(s => s.stage === stage) : 0; screen('guide');
  if (still) { keep(); halt(); line('Press Next to go on.'); } else go(at);
}
/** A lesson, over the cube that is being solved, or from the first screen. outer: that cube, where the reader left it; Back, or Next on the last page, goes on with it. */
let outer = null;
function teach(name, page = 0, back = null, still = false) { unlock(still); outer = back; from = name; parts = [lessonPart(lastWay())]; build(); at = Math.min(page, steps.length - 1); $('lesson').textContent = T(LESSONS[name][0]); screen('guide'); if (still) { keep(); halt(); line('Press Next to go on.'); } else go(at); }
/** done: the reader has seen the last page. */
function leave(done = false) { const back = outer, step = done && LESSONS[from][1] === 'step'; halt(); outer = null; if (back) begin(null, back.from, back, true); else if (step) $('step1').click(); else { from = 'bank'; screen('begin'); } }
$('puzzle').onclick = () => { say(''); teach('puzzle'); };
$('lessonBack').onclick = () => leave();
for (const b of document.querySelectorAll('[data-lesson]')) b.onclick = () => { halt(); keep(); teach(b.dataset.lesson, 0, kept()); };
/** The two ways, and the small line under the heading. */
function ways() {
  const s = steps[at], then = pending(parts, steps, at); document.querySelectorAll('[data-way]').forEach(b => b.setAttribute('aria-pressed', b.dataset.way === wayNow()));
  $('part').textContent = then ? T(`${then === 'advanced' ? 'Advanced' : 'Beginner'} starts after this ${{ stars: 'star', leaves: 'leaf' }[s.stage] || 'corner'}.`) : at === jumped ? T('Your cube must look like this now.') : s.big ? T(`White-${NAMES[s.colour]} corner`) : s.part ? T(s.part) : '';
}
/** The title; the moves of a sequence stand there one after the other, the one that comes now is dark. */
function heading(s, now = -1) {
  const h = $('title'); h.className = s.big ? 'big' : s.sequence?.length > 3 ? 'four' : ''; if (!s.sequence) { h.textContent = T(s.title); return; }
  h.replaceChildren(...s.sequence.flatMap((m, i) => { const e = document.createElement('span'); e.className = i === now || now < 0 ? 'now' : 'seq'; e.textContent = T(m); return i ? [m === 'twist' ? ' ' : ', ', e] : [e]; }));
}
function paint(s) {
  const [n, name, anchor] = STAGES[s.stage] || [];
  $('tips').hidden = s.stage !== 'stars'; $('lesson').textContent = inLesson() ? T(LESSONS[from][0]) : '';
  $('where').textContent = inLesson() ? T(`Page ${at + 1} of ${steps.length}`) : n ? T(`Step ${n} of 3: ${name}${s.count === null ? '' : ` · ${s.count} of ${ALL[s.stage]} done`}`) : ''; ways();
  $('skip').disabled = ahead() < 0; const to = steps[ahead()]; $('skip').title = to ? T(to.end ? 'Skip to the end' : `Skip to Step ${number(ahead())}`) : ''; heading(s);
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
roll.run = 0;
const hand = on => { if (voice.on) return; clearTimeout(letGo); inHand = true; roll.run++; if (!on) letGo = setTimeout(() => { inHand = false; if (busy && !paused) roll(); }, PACE.letGo); };
for (const [event, on] of [['touchstart', true], ['touchend', false], ['touchcancel', false], ['wheel', false]]) $('rolled').addEventListener(event, () => hand(on), { passive: true });
// How fast it goes: the reader's choice, one dial for the text, the pauses and the movements. It is kept for the next visit.
const tempo = () => (voice.on ? 1 : PACE.reader[pace]);
voice.speed = () => PACE.reader[pace]; voice.held = () => inHand; voice.time = t => timeFor(T(t));
document.querySelectorAll('[data-pace]').forEach(b => { b.onclick = () => { pace = b.dataset.pace; write(SPEED, { time: Date.now(), pace }); quiet(); }; });
function quiet() { drawing.rate = rush ? PACE.fast : tempo(); $('rolled').classList.toggle('off', !voice.on); $('pace').hidden = voice.on; document.querySelectorAll('[data-pace]').forEach(b => b.setAttribute('aria-pressed', b.dataset.pace === pace)); }
/** The speaker at the top: off at once, also in the middle of a sentence or while the voice is loading (#8, #21); the step goes on with the text. */
function speaker() { const b = $('sound'); b.className = voice.on ? '' : 'muted'; b.title = T(voice.on ? 'Turn the voice off' : 'Turn the voice on'); b.setAttribute('aria-label', b.title); quiet(); }
$('sound').onclick = () => { voice.turn(!voice.on); write(SOUND, { time: Date.now(), on: voice.on }); speaker(); turnOf(waits); if (voice.on && !busy) go(at); else roll(); };
// Pause holds the step where it is: the sentence is said again when the reader goes on
let paused = false, holds = 0, release = () => {}, gate = Promise.resolve();
// Pause, Go on, Repeat: one button, with the symbol of what a tap does now
const DRAWN = { Pause: 'M7 5h3.5v14H7zM13.5 5H17v14h-3.5z', 'Go on': 'M7 4.5v15l12-7.5z', Repeat: 'M12 5V1.8L7 6l5 4.2V7a5.5 5.5 0 1 1-5.5 5.5h-2A7.5 7.5 0 1 0 12 5z' };
function pauseIs(word) { const b = $('pause'); b.className = word === 'Go on' ? 'on' : ''; b.title = T(word); b.setAttribute('aria-label', b.title); b.querySelector('path').setAttribute('d', DRAWN[word]); }
/** With the voice Next is on only when the page waits for the reader; without it at any moment (issue 95). >> is on always, but at the very end. */
let waits = true;                                                     // does the page wait for the reader?
function turnOf(reader) { waits = reader; const n = $('next'), f = $('fast'), end = steps[at].end; n.disabled = !!end || voice.on && !reader; n.classList.toggle('calls', reader && !end && !paused); f.disabled = !busy && !!end; f.className = rush ? 'on' : ''; f.setAttribute('aria-pressed', rush); }
// Fast forward: a tap on >>, at any moment, stops the talk and runs at three times the speed, over as many pages as it takes, to the start of the next sub-step (parts.js). There the page begins as always (issue 83).
let rush = false;
function hurry(on) { rush = on; quiet(); }
const runOn = () => go(at + 1, 0, !!steps[at + 1] && !starts(parts, steps, at + 1));
$('fast').onclick = () => { tapped = 0; if (!busy) { runOn(); return; } if (rush && !paused) return; through = false; hurry(true); voice.stop(); if (paused) { pauseIs('Pause'); free(); } turnOf(false); };
function hold() { paused = true; holds++; gate = new Promise(r => { release = r; }); voice.stop(); pauseIs('Go on'); turnOf(true); }
function free() { paused = false; release(); }
let menuHolds = false, menuShut = Promise.resolve(), shutIt = () => {};      // the menu is open: Pause, and it goes on after it, but not when the reader had pressed Pause before. left: they went to the guide, so it stays on Pause
function behindMenu(on, left) { if (on) menuShut = new Promise(r => { shutIt = r; }); else shutIt(!left || menuHolds); if (on) { menuHolds = !$('guide').hidden && busy && !paused; if (menuHolds) hold(); } else if (menuHolds) { menuHolds = false; if (!left && busy && paused) $('pause').click(); } }

/** What the page shows beside the cube: the corner in question, straight on. */
const beside = s => (s.close ? { piece: pieceAt(s.cube, s.close.place), round: !!s.close.round } : null);
/** The outline that a sentence names flashes until the sentence is over: pink the piece, cyan its place (#202). In Hebrew too (Boaz, 2026-12-28); t is always the English sentence. */
const namedIn = t => ({ pink: 'orange', cyan: 'cyan' })[/highlighted in (pink|cyan)/.exec(t)?.[1]] || null;
/** Shows step i. One thing after the other: a sentence, then the movement it speaks of, then the next sentence. */
async function go(i, done = 0, fast = false) {
  if (i >= steps.length) { leave(true); return; }               // the last page of a lesson.    done: movements of this step that the reader has made already; fast: it runs to the next sub-step
  if (i !== at + 1 || done || fast) newText = true;                       // another place: the old sentences don't belong to it
  inHand = through = false; free(); at = i; busy = true; moving = false; turned = done; hurry(fast); keep();
  const s = steps[i], mine = ++go.run, on = () => mine === go.run;
  const speak = async t => { while (true) { await gate; if (!on()) return false; if (rush) { $('subtitle').textContent = ''; newText = true; $('rolled').querySelectorAll('.old').forEach(e => e.remove()); return true; } if (through) { if ($('subtitle').textContent !== T(t)) voice.onSentence(t); return true; } const h = holds, ok = await voice.say([t]); if (!on()) return false; if (ok) return true; if (h === holds && !rush && !through) return false; } };
  const wait = async ms => { for (let t = 0; t < ms && !rush && !through; t += 50 * tempo()) { await gate; if (!on()) return false; await pause(50); } await gate; return on(); };
  const flashing = async (text, marks, saying) => { const colour = namedIn(text); if (!colour || matchMedia('(prefers-reduced-motion: reduce)').matches) return true; let over = false; saying.then(() => { over = true; }); return drawing.flash(cube, marks, colour, () => over || through || rush, () => paused); };
  let cube = inside(s, done), acts = s.acts;
  if (done) { let n = 0; acts = acts.slice(acts.findIndex(a => a.move && ++n === done) + 1); }
  drawing.stop(); drawing.away = false; paint(s); pauseIs('Pause'); turnOf(false);
  drawing.matters = matters(s); drawing.leaves = s.stage === 'leaves'; drawing.arrows = []; drawing.close = beside(s); drawing.faces = (done ? s.then : null) || s.faces || [];
  let drawn = done ? s.turn.slice(0, done).reduce(carried, s.marks) : i && s.acts.some(a => a.marks) ? steps[i - 1].marks : s.before;       // the outlines that are on the cube now
  drawing.show(cube, drawn);
  for (const a of acts) {
    if (a.shown !== undefined) { drawing.matters = a.shown; drawing.show(cube, drawn); }
    if (a.marks) {
      const saying = speak(a.say), [said, there] = await Promise.all([saying, wait(PACE.firstWords).then(async ok => ok && (same(drawn, a.marks) || await drawing.fade(cube, drawn, a.marks, namedIn(a.say) ? PACE.outlineNamed : PACE.outline)) && flashing(a.say, a.marks, saying))]);
      if (!said || !there || !on()) return;
      drawn = a.marks;
    } else {
      if (a.move) { if (s.sequence) heading(s, done); hurryUp(); if (!s.sequence || s.arrows || !done) drawing.grow(cube, drawn, a.move, PACE.arrow); }      // nobody waits for the arrow; it stays until the movement; in a sequence only the first move has one (#2, #3)
      if (!(await speak(a.say || a))) return;
    }
    if (a.rest && !(await wait(PACE.beforeMoves))) return;
    if (!a.move) continue;
    drawing.arrows = []; await gate; if (!on()) return;
    if (s.sequence) heading(s, done); quiet(); hurryUp(); moving = true; const last = done === s.turn.length - 1, played = await drawing.play(cube, a.move, drawn, last ? s.then || s.faces || [] : drawing.faces, !last && !!s.sequence); if (!on()) return; moving = false; if (!played) return;
    cube = move(cube, a.move).next; drawn = carried(drawn, a.move); turned = ++done;
    if (through) { await gate; if (!on()) return; if (done === s.turn.length) { go(at + 1); return; } }
  }
  drawing.arrows = []; drawing.faces = s.then || s.faces || []; drawing.show(cube, s.marks); if (s.sequence) heading(s);
  if (rush && !s.end && !s.last) { await gate; if (on()) runOn(); return; }
  if (rush) hurry(false); busy = false; pauseIs('Repeat'); turnOf(s.wait);
  if (!s.wait && !s.end) { await pause(PACE.nextPage / tempo()); if (await menuShut === false) { menuShut = Promise.resolve(); if (on() && !busy) turnOf(true); return; } if (on() && !busy) go(i + 1); }
}
go.run = 0;
const hurryUp = () => { if (through) drawing.rate = PACE.fast; };
function halt() { go.run++; busy = moving = through = false; hurry(false); free(); voice.stop(); drawing.stop(); drawing.away = false; const s = steps[at]; turned = s.turn.length; paint(s); drawing.matters = matters(s); drawing.leaves = s.stage === 'leaves'; drawing.arrows = []; drawing.close = beside(s); drawing.faces = s.then || s.faces || []; drawing.show(s.after, s.marks); pauseIs('Repeat'); turnOf(true); }
/** Next, before the movements of this page are over: the talk ends at once, they are all played, and then the next page comes. A second tap, also while the puzzle turns, goes straight to the next page (Boaz, #183). So with one tap for each page every movement is seen. */
let through = false;
$('next').onclick = () => {
  tapped = 0; if (steps[at].end) return;
  if (!busy || turned >= steps[at].turn.length || through) { go(at + 1); return; }
  through = true; hurry(false); if (!moving) hurryUp(); voice.stop(); if (paused) { pauseIs('Pause'); free(); }
};
$('back').onclick = () => { tapped = 0; if (at) go(at - 1); };
/** The buttons at the two ends: to the next step, and back as in a music player (issue 36): to the start of this step; again within 2 seconds, or at the start already, to the start of the one before. */
const number = i => (steps[i].end ? 9 : (STAGES[steps[i].stage] || [0])[0]), ahead = () => steps.findIndex((s, k) => k > at && number(k) > number(at) && !s.none && (number(at) || number(k) < 9));
$('skip').onclick = () => { const to = ahead(); tapped = 0; if (to >= 0) { jumped = to; go(to); } };
let tapped = 0;                                                       // when the button back was tapped last
const startAt = i => { while (i && number(i - 1) === number(i)) i--; return i; };
$('first').onclick = () => { const again = tapped && performance.now() - tapped < 2000, start = startAt(at), i = start && (again || (at === start && !turned)) ? startAt(start - 1) : start; tapped = performance.now(); jumped = i; go(i); };
$('pause').onclick = () => { if (!busy) go(at); else if (paused) { pauseIs('Pause'); free(); turnOf(false); } else hold(); };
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
  $('lostNo').disabled = k === past.length - 1; new Drawing($('lostCube'), true).show(cube);
}
$('lostBtn').onclick = () => { halt(); past = history(steps, at); compare(0); };
$('lostNo').onclick = () => compare(back + 1);
$('lostYes').onclick = () => {
  const { step, done } = past[back].on; screen('guide');
  if (done < steps[step].turn.length) go(step, done); else { at = step; keep(); halt(); line('Press Next to go on.'); }      // the rest of its movements
};
$('again').onclick = () => { halt(); parts = [{ ...parts[0], way: wayNow() }]; build(); go(0); $('where').textContent = T('Your cube must look like this, or press New cube.'); };
$('restart').onclick = () => { halt(); screen('begin'); };
document.onkeydown = e => { if ($('guide').hidden || e.target.closest('button,a')) return; const [on, off] = words.lang === 'he' ? ['ArrowLeft', 'ArrowRight'] : ['ArrowRight', 'ArrowLeft']; if (e.key === on) $('next').click(); if (e.key === off) $('back').click(); if (e.key === ' ') { e.preventDefault(); $('pause').click(); } };
new ResizeObserver(() => { if (!$('guide').hidden && drawing.last && !drawing.moving) drawing.show(...drawing.last); }).observe($('cubebox'));

// the language: a button on the first screen, and one beside the speaker while guiding (the step is said again), for the page and its voice
function language(lang) { turnPage(lang); voice.load(lang === 'he' ? 'voice/he/index.json' : 'voice/index.json'); speaker(); const other = lang === 'he' ? ['en', 'English', 'EN'] : ['he', 'עברית', 'עב']; for (const b of [$('lang'), $('lang2')]) [b.lang, b.title, b.textContent] = [other[0], other[1], b === $('lang') ? other[1] : other[2]]; $('lang2').setAttribute('aria-label', other[1]); say(say.now || ''); freeAgain(); }
$('lang').onclick = $('lang2').onclick = () => { const lang = words.lang === 'he' ? 'en' : 'he'; try { localStorage.setItem(LANG, lang); } catch { /* not allowed here */ } language(lang); if (!$('guide').hidden) go(at); };
let spoken = 'en'; try { spoken = localStorage.getItem(LANG) || spoken; } catch { /* not allowed here */ }
language(spoken);

// Opened again: the first screen, with "My cubes". A reload, or an address with a cube: that one, where it was.
const blind = !document.createElement('canvas').getContext('webgl2'); if (blind) { say("This browser can't draw the cube."); $('ways').hidden = $('mine').hidden = true; }
const hash = decodeURIComponent(location.hash.slice(1)), given = hash.startsWith('cube=') ? long(hash.slice(5)) : null;
if (blind) screen('begin'); else if (given) begin(null, given.from, given, true); else if (hash.startsWith('check=') && whole(unhand(hash.slice(6)))) { const k = unhand(hash.slice(6)), was = read(BYHAND), all = was && FIELDS.every(id => was.c[id]) ? fitting(was.c, k.side) : [], n = all.findIndex(c => FIELDS.every(id => c[id] === k.c[id])); n < 0 ? mineIs([k.c], k.side) : mineIs(all, k.side, n); } else if (/^(hand|check)=/.test(hash)) byHandAgain(read(BYHAND) || unhand(hash.split('=')[1])); else if (hash.startsWith('lesson=') && LESSONS[hash.slice(7).split(';')[0]]) { const [name, page, back] = hash.slice(7).split(';'); teach(name, +page || 0, +back ? kept() : null, true); } else if (hash === 'turn') play(); else screen('begin');
globalThis.app = { get at() { return at; }, get steps() { return steps; }, get busy() { return busy; }, drawing, PACE };      // for the tests
