// The page: a scrambled or a ready cube -> guiding. Everything runs in the browser. From the 3x3 app's app.js; photos, colours by hand, free play and the voice are still to come (#351, #352).
import { Drawing, carried } from './draw.js';
import { CELLS, Cube } from './cube.js';
import { readPages } from './page.js';
import { rulesOf, WAYS } from './simple.js';
import { changed } from './recipe.js';
import { NAMES, PARTS, SAY, STAGES, history, matters, part } from './guide.js';
import { change, first, made, pending, starts } from './way.js';
import { Voice } from '../../shared/voice.js';
import { stays } from '../../shared/rolled.js';
import { PACE, timeFor } from './pace.js';
import { Speed } from '../../shared/auto.js';
import { needed } from './view.js';
import { wayBack } from '../../shared/back.js';
import { list as movesList } from '../../shared/moves.js';
import { MOVES, NOTE, small as movePicture } from './moves.js';
import { Bar } from '../../shared/bar.js';
import { settings } from '../../shared/settings.js';
import { top } from '../../shared/top.js';
import { standing } from './signs.js';
import { packed, ready } from './bank.js';
import { KINDS, scramble } from './scramble.js';
import { met, solve, turns } from './solve.js';
import { asked as linkOf, pageOf } from './link.js';
import { TEXT } from './words.js';
import { T, page as words, turnPage } from './text.js';
import { VERSION } from './version.js';
import { ABOUT, NOTES } from './notes.js';
import { menu } from '../../shared/menu.js';
import { address, myCubes, row, store, sum } from '../../shared/cubes.js';

const $ = id => document.getElementById(id), KEEP = '4x4', SCREENS = ['home', 'library', 'bank', 'mix', 'lost', 'guide'];
$('version').textContent = VERSION; const set = settings(KEEP, { signs: true }, () => { drawing.signed = set.now.signs; if (!$('guide').hidden) drawing.again(); });      // the gear in the menu (#272)
menu({ version: VERSION, notes: NOTES, ...ABOUT, settings: set, hold: (on, left) => bar.menu(on, left) });
// The common help says of Next: "Grey: the voice is still speaking." There is no voice yet: that sentence goes. With the voice, this goes.
$('helpBtn').addEventListener('click', () => document.querySelectorAll('#menu .h .h-go + span').forEach(e => { const l = e.lastChild; l.data = l.data.replace(/(\.) .*$/, '$1'); }));
top({ lost: $('lostBtn'), again: $('again'), back: $('out'), home: $('restart'), settings: set });      // icons at the top of the guiding, and the gear (#275)
const screen = name => { if (['home', 'library'].includes(name)) address(''); SCREENS.forEach(s => { $(s).hidden = s !== name; }); $('tools').hidden = name !== 'guide'; $('lang').hidden = name !== 'home'; $('name').hidden = name !== 'home'; document.querySelector('main').classList.toggle('guiding', ['guide', 'lost'].includes(name)); scrollTo(0, 0); };
let noticed = '';
const say = t => { noticed = t; $('notice').textContent = T(t); $('notice').hidden = !t; }, pause = ms => new Promise(r => setTimeout(r, ms));
/** How to hold it, in words; before the centres are done no side has a colour, and the picture says it. */
const hold = c => T(c.see('U', 'U') && c.see('F', 'F') ? `Hold it with the ${NAMES[c.see('U', 'U')]} face on top and the ${NAMES[c.see('F', 'F')]} face in front.` : 'Hold it as in the picture.');

// ---- the guides' pages: the only place the cases come from. The beginner mode uses other ones than the advanced (simple.js)
let rules = null;
const page = Promise.all(['4x4', 'big-cubes', 'beginner-3x3'].map(g => fetch(`../../guides/${g}/index.html`, { cache: 'no-cache' }).then(r => { if (!r.ok) throw new Error(r.status); return r.text(); }).then(html => [g, html]))).then(all => {
  const p = readPages(Object.fromEntries(all));
  rules = Object.fromEntries(WAYS.map(w => [w, rulesOf(p, w)]));
  if (changed(p.words).length) say('The guide has changed. This page may not follow it yet.');
}).catch(() => say('The guide could not be read. Check your connection and open the page again.'));

// ---- a scrambled cube, or a ready one
let mixed = null;
async function mix() {
  await page; if (!rules) return;
  const { moves, cube } = scramble($('mixKind').value, rules[lastWay()]); mixed = cube;
  $('mixMoves').replaceChildren(...Array.from({ length: Math.ceil(moves.length / 4) }, (_, i) => { const e = document.createElement('span'); e.textContent = moves.slice(4 * i, 4 * i + 4).join(' '); return e; }));
  new Drawing($('mixCube')).show(mixed);
}
/** The names of the five kinds, in the language of the page. */
const kinds = () => { const now = $('mixKind').value || 'any'; $('mixKind').replaceChildren(...Object.keys(KINDS).map(k => { const o = document.createElement('option'); o.value = k; o.textContent = T(TEXT[k][0]); return o; })); $('mixKind').value = now; };
$('scramble').onclick = () => { screen('mix'); mix(); };
$('mixNew').onclick = $('mixKind').onchange = mix;
$('mixGo').onclick = () => mixed && begin(mixed, 'scramble');
$('mixBack').onclick = $('bankBack').onclick = $('mineBack').onclick = () => screen('home');
const pictures = (list, cubes) => [...list.querySelectorAll('canvas')].forEach((e, i) => new Drawing(e, true).show(cubes[i]));
let bank = null;
const loaded = async () => { await page; if (!rules) return false; try { bank = bank || await (await fetch('cubes.json')).json(); return true; } catch { say('The cubes could not be loaded. Check your connection and try again.'); return false; } };
/** What comes up on the way with this cube, solved now in the reader's way: with A the two ways meet the opposite about B. */
const about = cube => { const steps = solve(cube.copy(), rules[lastWay()]), { A, B } = met(steps); return `${A && B ? 'special cases A and B' : A ? 'special case A' : B ? 'special case B' : 'no special case'} · ${turns(steps.flatMap(s => [...s.before, ...s.moves, ...s.after]))} turns`; };
$('choose').onclick = async () => {
  if (!await loaded()) return;
  screen('bank');
  const cubes = bank.map(ready);
  $('list').replaceChildren(...bank.map((c, i) => row(T(c.name), T(about(cubes[i])), () => begin(cubes[i], 'bank'))));
  pictures($('list'), cubes);
};

// ---- guiding
const drawing = new Drawing($('cube')), voice = new Voice(line); voice.on = false;      // no voice yet: the sentences roll
drawing.signed = set.now.signs;
drawing.free = () => { const o = $('cubebox').getBoundingClientRect(); return ['pace', 'movesBtn', 'after'].map($).filter(e => e && e.offsetWidth).map(e => e.getBoundingClientRect()).map(r => [r.left - o.left, r.top - o.top, r.right - o.left, r.bottom - o.top]); };
// The steps are made from parts (way.js).
let parts = [], from = 'bank', steps = [], visits = [], at = 0, busy = false, moving = false, turned = 0, waits = null;      // visits: how often the guiding came to another step until this page: it can go back to one; turned: turns of this screen that the drawing has made; moving: it makes one now; waits: after a reload in the middle of a page: go on after so many turns
const wayNow = () => parts[parts.length - 1].way;
const build = () => { steps = made(parts, rules, from); visits = []; steps.forEach((s, i) => { const was = steps[i - 1], key = x => (x.done ? 'done' : x.stage === 'start' ? 'start' : part(x.stage)); visits.push(i ? visits[i - 1] + (key(s) !== key(was)) : 0); }); bar.jumped = linkedAt = -1; };
let linkedAt = -1;                                                  // the page that a link opened: there the line says that it is an example (#219)
const lookOf = s => `${s.title} ${packed(s.after)}`;
const SPEED = KEEP + '-pace';
let mine = null;                                                    // the id of the cube that is being solved
const start = k => packed(new Cube(k.parts[0].colours)), own = store({ key: KEEP, start }), { read, write, way: lastWay } = own;
let pace = read(SPEED)?.pace; if (!PACE.reader[pace]) pace = 'normal';
/** Where the reader is, for a reload: also how many turns of the page are made (#223). turn: only one turn more: quick, the lists follow with the next page. */
const keep = (turn = false) => { const k = { parts, from, at, turned, look: lookOf(steps[at]), id: mine }; if (turn) write(KEEP, { ...k, time: Date.now() }); else own.save(k); address('cube=' + short(k)); };
const short = k => [k.from, k.id || '', `${k.at}.${k.turned}`, sum(k.look), ...k.parts.map(p => [packed(new Cube(p.colours)), p.way, p.open ? p.open.stage + (p.open.intro ? '.' : '') : '', p.cut].join())].join(';');
const colours = t => { if (!/^[WYBRGO]{96}$/.test(t)) throw new Error('no cube'); return ready({ colours: t }).colours; };
function long(t) {
  try {
    const [source, id, at, look, ...l] = t.split(';'), parts = l.map(p => { const [c, way, stage, cut] = p.split(','), name = stage.replace('.', ''); if (!rules[way] || stage && !STAGES[name]) throw new Error('no part'); return { colours: colours(c), way, open: stage ? { stage: name, intro: stage.endsWith('.') } : null, cut: +cut || 0 }; });
    const [page, turned] = at.split('.');
    return parts.length && made(parts, rules, source).pop().done ? { parts, from: source, at: +page, turned: +turned || 0, sum: look, id: id || null } : null;
  } catch { return null; }
}
/** The step where a kept cube goes on. The app may have changed since: then the step that looks the same. A solved one begins again. */
const stepOf = (steps, k) => { const all = steps.map(lookOf), same = t => (k.look ? t === k.look : sum(t) === k.sum), i = all[k.at] && same(all[k.at]) ? k.at : Math.max(0, all.findIndex(same)); return steps[i].end ? 0 : i; };
/** So many turns of page i are made; null: an older version kept no number, or it is another page now. */
const doneOf = (i, k) => (Number.isInteger(k.turned) && k.turned >= 0 && i === k.at ? Math.min(k.turned, steps[i].turn.length) : null);

// ---- my cubes: the last five without a name, and those with a name, each where the reader left it
const nameOf = (k, last) => T(last ? 'Last cube' : k.from === 'scramble' ? 'The scrambled cube' : 'The cube you chose');
const { library } = myCubes({ T, show: () => screen('library'), lasts: () => own.lasts, ready: async () => { await page; return !!rules; },
  list: () => own.list(nameOf).map(c => { const { k } = c, steps = made(k.parts, rules, k.from), i = stepOf(steps, k); return { ...c, cube: steps[i].cube, line: STAGES[steps[i].stage] ? heading(steps[i].stage) : steps[k.at]?.end ? 'Solved. Tap to start again.' : 'From the start' }; }),
  draw: (l, cubes) => l.forEach((e, i) => new Drawing(e, true).show(cubes[i])), open: c => begin(null, c.k.from, c.k), call: (c, name) => own.call(c.k, name), remove: c => own.remove(c.k) });
/** "Step 2 of 3: Edge pairs", "3x3 step 4 of 6: Yellow cross" */
const heading = stage => { const [n, n3, name] = STAGES[stage]; return `${n3 ? `3x3 step ${n3} of 6` : `Step ${n} of 3`}: ${name}`; };

/** last: a kept cube, to go on with. still: after a reload. */
async function begin(cube, source, last = null, still = false) {
  await page;
  if (!rules) return;
  from = source; parts = last ? last.parts : [first(cube.colours, lastWay())]; mine = last?.id || own.idFor({ parts }); build();      // the same cube again is not a second row
  at = last ? stepOf(steps, last) : 0;
  if (!still) opener.opened(); screen('guide');
  const done = last && doneOf(at, last);
  if (still) resume(done); else go(at, done || 0);
}
/** The page waits for Next. done: after so many of its turns, and Next makes the others; null: at its end. */
function resume(done, open) { halt(done, open); keep(); line('Press Next to go on.'); }
/** A link (link.js, #219). The reader's own cube stays in "My cubes". No such cube: the list; no such step: its first page. Here again with another link: that one. */
async function linked(hash = location.hash) {
  const a = linkOf(hash); if (!a) return; if (!$('guide').hidden) halt(); if (!await loaded()) return;
  const c = bank.find(c => c.id === a.ready); if (!c) return $('choose').click();
  from = 'bank'; parts = [first(ready(c).colours, a.way)]; mine = own.idFor({ parts }); own.linked(mine, a.way); build(); at = Math.max(0, pageOf(steps, a.step)); linkedAt = at; if (at) bar.jumped = at;
  opener.opened(); say(''); screen('guide'); go(at);
}
addEventListener('hashchange', () => linked());
/** The two ways, and the small line under the heading. */
function ways() {
  const s = steps[at], then = pending(parts, steps, at); document.querySelectorAll('[data-way]').forEach(b => b.setAttribute('aria-pressed', b.dataset.way === wayNow()));
  $('part').textContent = then ? T(`${then === 'advanced' ? 'Advanced' : 'Beginner'} starts after ${['cross', 'corners', 'middle'].includes(s.stage) ? 'this piece' : 'these moves'}.`) : at === linkedAt ? T('This is an example.') : at === bar.jumped ? T('Your cube must look like this now.') : [s.name, s.sum].filter(Boolean).map(T).join(' · ');
}
/** A row of the yellow cross: beside the cube stands a small one, as it is after these moves. Its room is kept in all of 4a, so the cube doesn't jump. */
const result = new Drawing($('afterCube'), true);
function after(s) {
  const box = $('after'), row = s.stage === 'up' && s.sequence?.length > 1 && s.rule?.case === 'cross-up'; if (box.hidden !== (s.stage !== 'up')) { box.hidden = !box.hidden; drawing.sat = null; }
  box.style.visibility = row ? '' : 'hidden'; if (!row) return;
  result.matters = matters(s) || null; result.show(s.after);
}
function paint(s) {
  after(s); $('guide').dataset.stage = s.stage;
  const known = STAGES[s.stage], all = { centres: 6, pairs: 12 }[s.stage] || 4;
  $('where').textContent = known && !s.done ? T(`${heading(s.stage)}${s.count === null ? '' : ` · ${s.count} of ${all} done`}`) : '';
  // the bar of steps: centres, pairs, the six of the 3x3. After a special case the guiding goes back to an earlier one, and the bar with it
  const here = s.done ? PARTS : known ? part(s.stage) : -1; [...$('steps').children].forEach((e, i) => { e.className = i < here ? 'over' : i === here ? 'here' : ''; });
  ways();
  const to = bar.ahead(); $('skip').disabled = !to;
  $('skip').title = T(to && !to.s.done ? `Skip to: ${STAGES[to.s.stage][2]}` : 'Skip to the solved cube'); $('skip').setAttribute('aria-label', $('skip').title);
  title(s);
  const m = $('more'); m.replaceChildren();
  if (known && !s.done) { const [n, n3, , guide, place] = known, a = document.createElement('a'); a.href = `../../guides/${guide}/#${s.name === TEXT.caseA[0] || s.title === TEXT.caseA[0] ? 'flipped-pair' : s.name === TEXT.caseB[0] || s.title === TEXT.caseB[0] ? 'corner-swap' : place}`; if (/flipped|swap/.test(a.hash)) a.pathname = a.pathname.replace('beginner-3x3', '4x4'); a.target = '_blank'; a.textContent = T(`${n3 ? `3x3 step ${n3}` : `Step ${n}`} in the guide`); m.append(a); }
  $('back').disabled = $('first').disabled = !at; $('back').title = T('Back'); $('first').title = T('Back to the start of the step. Twice: the previous step'); for (const b of ['back', 'first']) $(b).setAttribute('aria-label', $(b).title);
}
/** The heading; for moves the whole row, with the one that is played now in colour. */
function title(s, now = s.at) {
  const h = $('title'); h.className = s.big ? 'big' : ''; h.replaceChildren();
  h.style.fontSize = s.big ? `${Math.max(1.4, Math.min(2.2, 35 / s.sequence.join(' ').length))}rem` : '';      // the moves stay in one row
  h.dir = s.sequence ? 'ltr' : '';                                    // moves go from left to right, also in Hebrew
  if (!s.sequence) h.textContent = T(s.title);
  else s.sequence.forEach((m, i) => { const e = document.createElement('span'); e.textContent = m; e.className = i === now ? 'now' : 'seq'; h.append(e, ' '); });
  for (let n = 0, size; n < 3 && h.scrollWidth > h.clientWidth && h.clientWidth; n++) { size = parseFloat(getComputedStyle(h).fontSize); h.style.fontSize = `${Math.floor(size * h.clientWidth / h.scrollWidth * 10) / 10}px`; }      // beside the pencil (#279) a long one gets smaller letters
}
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
// The text. With the voice: one sentence, the subtitle. Without it the sentences roll like the credits of a film: the newest comes in at the bottom, dark, and pushes the older ones up, pale (Boaz, issue 95).
// The box keeps its place and height, so the page and the cube don't move. The reader can scroll back; then the text waits until they let go.
let newText = true, inHand = false, letGo = 0;                             // newText: the next sentence begins a new text; inHand: the reader has the text in hand
function line(t) {
  const now = $('subtitle'), text = T(t), was = now.textContent;
  if (newText) { $('rolled').querySelectorAll('.old').forEach(e => e.remove()); newText = false; }
  else if (was === text) return;
  else if (was) { const o = document.createElement('p'); o.className = 'old'; o.textContent = was; now.before(o); const all = $('rolled').querySelectorAll('.old'); if (all.length > PACE.oldLines) all[0].remove(); }
  now.textContent = text; roll();
}
function roll() {
  const box = $('rolled'), mine = ++roll.run; if (voice.on || inHand) return;
  const from = box.scrollTop, now = $('subtitle'), to = now.offsetHeight > box.clientHeight + 2 ? now.offsetTop - box.offsetTop : box.scrollHeight - box.clientHeight + 1, over = drawing.clock(PACE.roll);      // a sentence longer than the box: its beginning
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { box.scrollTop = to; return; }
  const move = () => { if (mine !== roll.run) return; const f = over(); box.scrollTop = from + (to - from) * f * (2 - f); if (f < 1) requestAnimationFrame(move); }; move();
}
roll.run = 0; stays($('rolled'), $('subtitle'), () => !voice.on);      // also after the phone is turned (#312)
const hand = on => { if (voice.on) return; clearTimeout(letGo); inHand = true; roll.run++; if (!on) letGo = setTimeout(() => { inHand = false; if (busy && !bar.paused) roll(); }, PACE.letGo); };
for (const [event, on] of [['touchstart', true], ['touchend', false], ['touchcancel', false], ['wheel', false]]) $('rolled').addEventListener(event, () => hand(on), { passive: true });
// How fast it goes (#212): the reader's choice, one button for the text, the pauses and the turns. It is kept for the next visit.
const tempo = () => PACE.reader[pace];
voice.speed = tempo; voice.held = () => inHand; voice.time = t => timeFor(T(t));
function quiet() { drawing.rate = bar.rush ? PACE.fast : tempo(); $('rolled').classList.toggle('off', !voice.on); speed.show(pace); }
// The buttons under the drawing, Pause and >> too: ../../shared/bar.js
const bar = new Bar({ T, voice, now: () => ({ steps, at, busy, turned }), number: i => number(i), go: i => (waits !== null && i !== bar.jumped && [at, at + 1].includes(i) ? go(at, waits) : go(i)), next, runOn: () => runOn(), hurried: () => { leaving = false; quiet(); }, auto: { box: $('pace'), PACE } }), { auto } = bar;
movesList({ moves: MOVES, note: NOTE, small: movePicture, bar, cube: () => steps[at].cube, keep: () => keep() });      // the button "Moves" (#257)
// Next while the page still runs: the turns that are still to come are played, without the sentences, then the next page begins (issue 157). Next once more meanwhile: the next page at once, also in the middle of a turn (Boaz, issue 182).
let leaving = false;
// Fast forward: a tap on >>, at any moment, stops the voice and runs at three times the speed, over as many pages as it takes, to the start of the next sub-step (way.js).
// There the page begins as always. Next and >> are two buttons, each always in its own place (Boaz, issue 83).
const runOn = () => waits !== null ? go(at, waits, true) : at + 1 >= steps.length ? go(at + 1) : go(at + 1, 0, !starts(parts, steps, at + 1));
const speed = new Speed({ box: $('pace'), PACE, turned: to => { pace = to; write(SPEED, { time: Date.now(), pace }); quiet(); } });      // below Auto

/** The cube on page i, and its outlines, when so many of its turns are made. */
const inside = (s, done) => s.cube.copy().turn(s.turn.slice(0, done).join(' ')), marksAt = (i, done) => (!done && i && steps[i].acts.some(a => a.marks) ? steps[i - 1].marks : steps[i].turn.slice(0, done).reduce(carried, steps[i].before));
/** Shows step i. One thing after the other: a sentence, then the turn it speaks of, then the next sentence. */
async function go(i, done = 0, fast = false) {
  // done: turns of this step that the reader has made already; fast: it runs to the next sub-step
  if (i !== at + 1 || done || fast) newText = true;                       // another place: the old sentences don't belong to it
  inHand = false; bar.free(); at = i; busy = true; moving = false; turned = done; waits = null; bar.hurry(fast); keep();
  const s = steps[i], mine = ++go.run, on = () => mine === go.run;
  const speak = async t => { while (true) { await bar.gate; if (!on()) return false; if (leaving) return true; if (bar.rush) { $('subtitle').textContent = ''; newText = true; $('rolled').querySelectorAll('.old').forEach(e => e.remove()); return true; } const h = bar.holds, ok = await voice.say([t]); if (!on()) return false; if (ok) return true; if (h === bar.holds && !bar.rush && !leaving) return false; } };
  const wait = async ms => { for (let t = 0; t < ms && !bar.rush && !leaving; t += 50 * tempo()) { await bar.gate; if (!on()) return false; await pause(50); } await bar.gate; return on(); };
  /** The outline that a sentence speaks of flashes until the sentence is over: the piece is pink, its place cyan. */
  const flashing = async (text, marks, said) => {
    const colour = { pink: 'orange', cyan: 'cyan' }[/highlighted in (pink|cyan)/.exec(text)?.[1]]; let over = false;
    if (!colour || bar.rush || leaving || matchMedia('(prefers-reduced-motion: reduce)').matches) return true;      // on the run nothing is said
    said.then(() => { over = true; }); return drawing.flash(cube, marks, colour, () => over, () => bar.paused);
  };
  let cube = inside(s, done), acts = s.acts;
  if (done) { let n = 0; acts = acts.slice(acts.findIndex(a => a.move && ++n === done) + 1); }
  drawing.stop(); paint(s); bar.says('Pause'); bar.show(false);
  drawing.matters = matters(s) || null; drawing.arrows = []; drawing.signs = standing(steps, i, done);
  let drawn = marksAt(i, done);       // the outlines that are on the cube now
  const placed = drawing.look(needed(steps)[i], cube, drawn, bar.rush || $('guide').hidden || matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : PACE.zoom).then(ok => { if (!ok || !on()) return false; drawing.show(cube, drawn); return true; });      // other hidden faces: only where a new piece begins (#258). The words don't wait for it, all else that is drawn does
  const look = bar.looks(i);
  if (look) { $('subtitle').textContent = ''; if (!(await wait(PACE.autoLook))) return; }
  for (const a of acts) {
    if (a.signs && !set.now.signs) continue;                          // nothing to explain
    if (a.move && s.together) title(s, done);
    if (a.marks) {
      const saying = speak(a.say);
      const [said, there] = await Promise.all([saying, wait(PACE.firstWords).then(async ok => ok && await placed && (a.arrows && same(drawn, a.marks) || await drawing.fade(cube, drawn, a.marks, /highlighted in/.test(a.say) ? PACE.outlineNamed : PACE.outline)) && (!a.arrows || await drawing.grow(cube, a.marks, a.arrows, PACE.arrow)) && flashing(a.say, a.marks, saying))]);
      if (!said || !there || !on()) return;
      drawn = a.marks;
    } else if (typeof a === 'string' || a.say) {
      if (a.arrows) placed.then(ok => ok && drawing.grow(cube, drawn, a.arrows, a.move ? PACE.arrow / 2 : PACE.arrow));      // nobody waits for them; they stay until the first turn
      const saying = speak(a.say || a), there = a.arrows || placed.then(ok => ok && flashing(a, drawn, saying));
      if (!(await saying) || !(await there) || !on()) return;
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
  drawing.signs = standing(steps, i, s.turn.length); drawing.show(cube, s.marks);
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
/** It stops, and shows the end of the page. done: after so many of its turns, to go on from there. open: also when no turn is left, because something is still to be said. */
function halt(done = null, open = false) {
  if (!$('guide').hidden && steps.length) keep();                     // the lists too: "My cubes" goes on at the same turn
  go.run++; auto.end(); busy = moving = false; bar.hurry(false); bar.free(); voice.stop(); drawing.stop(); const s = steps[at], part = done !== null && (open || done < s.turn.length); turned = part ? done : s.turn.length; waits = part ? done : null;
  paint(s); if (part && s.together) title(s, done); drawing.matters = matters(s) || null; drawing.arrows = []; drawing.faces = needed(steps)[at]; stands(); bar.says(part ? 'Go on' : 'Repeat'); bar.show(true);
}
/** The page while nothing moves: its end, or where it waits. */
function stands() { const s = steps[at]; drawing.signs = standing(steps, at, waits ?? s.turn.length); if (waits === null) drawing.show(s.after, s.marks); else drawing.show(inside(s, waits), marksAt(at, waits)); }
function next() {
  if (waits !== null) return go(at, waits);
  if (at >= steps.length - 1) return;
  if (!busy || leaving || turned >= steps[at].turn.length) return go(at + 1);
  bar.hurry(false); leaving = true; inHand = false; voice.stop(); bar.goOn(); bar.show(false);
}
/** Where the reader is among the steps, for "to the start of the step" and "to the next step". */
const number = i => visits[i];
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
  $('lostHold').textContent = hold(cube);
  $('lostWhen').textContent = T(`${k ? `${k} turn${k > 1 ? 's' : ''} back` : 'Now'}${last ? `, just after ${last}` : k === past.length - 1 ? ', the cube you started with' : ''}.`);
  $('lostNo').disabled = k === past.length - 1;
  new Drawing($('lostCube')).show(cube);
}
let left = null, talked = false;                                     // so many turns of the page were made when the reader was lost; null: all; talked: it was in the middle of it
$('lostBtn').onclick = () => { left = busy || waits !== null ? turned : null; talked = left !== null; halt(); past = history(steps, at); compare(0); };
$('lostBack').onclick = () => { screen('guide'); resume(left, talked); };      // the same place, and it waits, also on a page that only talks (#223)
$('lostNo').onclick = () => compare(back + 1);
$('lostYes').onclick = () => {
  const { step, done } = past[back];
  screen('guide');
  if (done < steps[step].turn.length) go(step, done);                 // the rest of its turns
  else { at = step; resume(null); }
};
$('again').onclick = () => { halt(); parts = [first(parts[0].colours, wayNow())]; build(); go(0); $('where').textContent = T('Your cube must look like this, or press Home.'); };
$('restart').onclick = () => { halt(); screen('home'); };
const opener = wayBack({ key: KEEP, screens: SCREENS, screen, halt, opens: { bank: () => $('choose').click(), library, mix: () => (mixed ? screen('mix') : false) } });      // "Back", beside it
document.onkeydown = e => { if ($('guide').hidden || e.target.closest('button,a')) return; const [on, off] = words.lang === 'he' ? ['ArrowLeft', 'ArrowRight'] : ['ArrowRight', 'ArrowLeft']; if (e.key === on) $('next').click(); if (e.key === off) $('back').click(); if (e.key === ' ') { e.preventDefault(); $('pause').click(); } };
addEventListener('resize', () => { if (!$('guide').hidden && !busy) stands(); });

// the language: a button on the first screen, and one at the top while guiding (the step is said again)
const LANG = KEEP + '-lang';
function language(lang) { turnPage(lang); const other = lang === 'he' ? ['en', 'English', 'EN'] : ['he', 'עברית', 'עב']; for (const b of [$('lang'), $('lang2')]) [b.lang, b.title, b.textContent] = [other[0], other[1], b === $('lang') ? other[1] : other[2]]; $('lang2').setAttribute('aria-label', other[1]); say(noticed); kinds(); quiet(); }
$('lang').onclick = $('lang2').onclick = () => { const lang = words.lang === 'he' ? 'en' : 'he'; try { localStorage.setItem(LANG, lang); } catch { /* not allowed here */ } language(lang); if (!$('guide').hidden) go(at, waits || 0); };
let spoken = 'en'; try { spoken = localStorage.getItem(LANG) || spoken; } catch { /* not allowed here */ }
language(spoken);

// Opened again: the first screen, with "My cubes". A reload, or an address with a cube: that cube, where it was.
const opened = location.hash, [what, given] = [opened.slice(1).split('=')[0], decodeURIComponent(opened).split('=')[1]];
screen('home');
if (what === 'ready') linked(opened);
if (what === 'cube') page.then(() => { const k = rules && long(given); if (k) begin(null, k.from, k, true); });
