"""How apps/4x4/src/app.js came from the 3x3 app's app.js, by its line numbers of that day.
A record of 2 January 2027 (#351), and a help when the 3x3 app changes: it says what is other here. It stops if a place in the 3x3 app's file isn't found.
The app's own file was changed by hand afterwards, so this never writes into the app, only into FOLDER.
    python3 tools/4x4/from3x3_app.py FOLDER"""
import os, sys  # noqa: E401
if len(sys.argv) < 2 or "apps" in os.path.abspath(sys.argv[1]).split(os.sep):
    sys.exit("give a folder outside of apps/")
APPS, OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "apps"), sys.argv[1]
L=open(os.path.join(APPS, 'beginner-3x3/src/app.js')).read().split('\n')
def r(a,b): return '\n'.join(L[a-1:b])
head='''// The page: a scrambled or a ready cube -> guiding. Everything runs in the browser. From the 3x3 app's app.js; photos, colours by hand, free play and the voice are still to come (#351, #352).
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
  $('mixMoves').replaceChildren(...Array.from({ length: Math.ceil(moves.length / 5) }, (_, i) => { const e = document.createElement('span'); e.textContent = moves.slice(5 * i, 5 * i + 5).join(' '); return e; }));
  new Drawing($('mixCube')).show(mixed);
}
/** The names of the five kinds, in the language of the page. */
const kinds = () => { const now = $('mixKind').value || 'any'; $('mixKind').replaceChildren(...Object.keys(KINDS).map(k => { const o = document.createElement('option'); o.value = k; o.textContent = T(TEXT[k][0]); return o; })); $('mixKind').value = now; };
$('scramble').onclick = () => { screen('mix'); mix(); };
$('mixNew').onclick = $('mixKind').onchange = mix;
$('mixGo').onclick = () => mixed && begin(mixed, 'scramble');
$('mixBack').onclick = $('bankBack').onclick = $('mineBack').onclick = () => screen('home');
'''+r(263,265)+'''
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
const wake = () => {};
drawing.signed = set.now.signs;
drawing.free = () => { const o = $('cubebox').getBoundingClientRect(); return ['pace', 'movesBtn', 'after'].map($).filter(e => e && e.offsetWidth).map(e => e.getBoundingClientRect()).map(r => [r.left - o.left, r.top - o.top, r.right - o.left, r.bottom - o.top]); };
// The steps are made from parts (way.js).
let parts = [], from = 'bank', steps = [], visits = [], at = 0, busy = false, moving = false, turned = 0, waits = null;      // visits: how often the guiding came to another step until this page: it can go back to one; turned: turns of this screen that the drawing has made; moving: it makes one now; waits: after a reload in the middle of a page: go on after so many turns
const wayNow = () => parts[parts.length - 1].way;
const build = () => { steps = made(parts, rules, from); visits = []; steps.forEach((s, i) => { const was = steps[i - 1], key = x => (x.done ? 'done' : x.stage === 'start' ? 'start' : part(x.stage)); visits.push(i ? visits[i - 1] + (key(s) !== key(was)) : 0); }); bar.jumped = linkedAt = -1; };
let linkedAt = -1;                                                  // the page that a link opened: there the line says that it is an example (#219)
const lookOf = s => `${s.title} ${packed(s.after)}`;
'''
def R(t,*p):
    for a,b in p:
        assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
    return t
keep='''const SPEED = KEEP + '-pace';
let mine = null;                                                    // the id of the cube that is being solved
const start = k => packed(new Cube(k.parts[0].colours)), own = store({ key: KEEP, start }), { read, write, last: kept, named, recent, way: lastWay } = own;
'''+r(295,295)+'''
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
'''+r(312,313)+'''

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
'''+r(333,334)+'''
/** A link (link.js, #219). The reader's own cube stays in "My cubes". No such cube: the list; no such step: its first page. Here again with another link: that one. */
async function linked(hash = location.hash) {
  const a = linkOf(hash); if (!a) return; if (!$('guide').hidden) halt(); if (!await loaded()) return;
  const c = bank.find(c => c.id === a.ready); if (!c) return $('choose').click();
  from = 'bank'; parts = [first(ready(c).colours, a.way)]; mine = own.idFor({ parts }); own.linked(mine, a.way); build(); at = Math.max(0, pageOf(steps, a.step)); linkedAt = at; if (at) bar.jumped = at;
  opener.opened(); say(''); screen('guide'); go(at);
}
addEventListener('hashchange', () => linked());
'''
mid=r(357,372).split('\n')
mid='\n'.join(mid)
a=mid.index("function paint(s) {"); mid=mid[:a]
mid=R(mid,("row = s.stage === 'up' && s.sequence?.length > 1;","row = s.stage === 'up' && s.sequence?.length > 1 && s.rule?.case === 'cross-up';"))
paint='''function paint(s) {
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
'''+r(381,381)+'''
}
'''+r(384,413)
paint=R(paint,("  if (!$('played').hidden) return;                                    // what is said there is no sentence of the page below\n",""),
 ("else if (was && was !== T(LOADING))","else if (was)"))
rest='\n'.join(x for x in r(414,433).split('\n') if 'lessons.leave()' not in x)
rest=R(rest,(" speed.show(pace); Speed.spoken(voice.audio, PACE.spoken[pace]); if (voice.on) { inHand = false; $('rolled').scrollTop = 0; } }"," speed.show(pace); }"),
 ("// How fast it goes, with the voice and without it (#212): the reader's choice, one button for the voice, the text, the pauses and the turns.","// How fast it goes (#212): the reader's choice, one button for the text, the pauses and the turns."),
 ("/** What the page looks like with and without the voice. */\n",""),
 ("voice, now:","voice, now:"),
 ("movesList({ moves: MOVES, small: movePicture,","movesList({ moves: MOVES, note: NOTE, small: movePicture,"),
)
mid2=r(434,503)
mid2=R(mid2,("if (at >= steps.length - 1 && !lessons.helping) return;","if (at >= steps.length - 1) return;"),("PACE.zoom).then","PACE.zoom).then"))
end='''/** Where the reader is among the steps, for "to the start of the step" and "to the next step". */
const number = i => visits[i];
'''+r(509,519)+'\n'+R(r(520,526),("$('lostHold').textContent = `${T('Hold it with')}${words.lang === 'en' ? ' ' : ''}${hands(cube)}.`;","$('lostHold').textContent = hold(cube);"))+'\n'+r(527,535)+'''
$('again').onclick = () => { halt(); parts = [first(parts[0].colours, wayNow())]; build(); go(0); $('where').textContent = T('Your cube must look like this, or press Home.'); };
$('restart').onclick = () => { halt(); screen('home'); };
const opener = wayBack({ key: KEEP, screens: SCREENS, screen, halt, opens: { bank: () => $('choose').click(), library, mix: () => (mixed ? screen('mix') : false) } });      // "Back", beside it
'''+R(r(575,575),("|| free.on ","") )+'''
addEventListener('resize', () => { if (!$('guide').hidden && !busy) stands(); });

// the language: a button on the first screen, and one at the top while guiding (the step is said again)
const LANG = KEEP + '-lang';
function language(lang) { turnPage(lang); const other = lang === 'he' ? ['en', 'English', 'EN'] : ['he', 'עברית', 'עב']; for (const b of [$('lang'), $('lang2')]) [b.lang, b.title, b.textContent] = [other[0], other[1], b === $('lang') ? other[1] : other[2]]; $('lang2').setAttribute('aria-label', other[1]); say(noticed); kinds(); quiet(); }
'''+r(581,583)+'''

// Opened again: the first screen, with "My cubes". A reload, or an address with a cube: that cube, where it was.
const opened = location.hash, [what, given] = [opened.slice(1).split('=')[0], decodeURIComponent(opened).split('=')[1]];
screen('home');
if (what === 'ready') linked(opened);
if (what === 'cube') page.then(() => { const k = rules && long(given); if (k) begin(null, k.from, k, true); });
'''
t=head+keep+mid+paint+'\n'+rest+'\n'+mid2+'\n'+end
open(os.path.join(OUT, 'app.js'), 'w').write(t)
import re
print([m for m in ['lessons','free.','inLesson','speaker','SOUND','click','LOADING','hands(','opener','anew','lasting','photos','played','wake('] if m in t])
