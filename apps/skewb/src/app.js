// The page: photos, a scrambled or a ready Skewb -> check -> guiding. Everything runs in the browser.
import { standing } from './signs.js';
import { needed } from './view.js';
import { LINES, findFace, onto, readFace } from './photos.js';
import { assemble } from './assemble.js';
import { NAMES, legal } from './legal.js';
import { Drawing, carried } from './draw.js';
import { CELLS, Cube, SOLVED, whole } from './cube.js';
import { readPage } from './page.js';
import { changed } from './recipe.js';
import { STAGES, held, history, holding, matters as greyOf } from './guide.js';
import { LESSONS, TRIED, alone, course, pageAt } from './lesson.js';
import { asked as linkOf } from '../../shared/link.js';
import { stays } from '../../shared/rolled.js';
import { pageOf } from './link.js';
import { change, first, made, pending, starts } from './way.js';
import { LOADING, Voice } from '../../shared/voice.js';
import { PACE, timeFor } from './pace.js';
import { Speed } from '../../shared/auto.js';
import { wayBack } from '../../shared/back.js';
import { about, packed, ready } from './bank.js';
import { keepLasting, openLasting } from './lasting.js';
import { FIELD, NONE, T, page as words, turnPage } from './words.js';
import { menu } from '../../shared/menu.js';
import { settings } from '../../shared/settings.js';
import { clicks } from '../../shared/click.js';
import { top } from '../../shared/top.js';
import { tutorial } from '../../shared/tutorial.js';
import { none } from '../../shared/none.js';
import { byHand } from '../../shared/byhand.js';
import { address, myCubes, row, store, sum } from '../../shared/cubes.js';
import { added, called, tiles, toNamed } from '../../shared/photos.js';
import { Bar } from '../../shared/bar.js';
import { list } from '../../shared/moves.js';
import { MOVES, small } from './moves.js';
import { SIDES, TURNS, check as sound, skewbs, upTo } from './hand.js';
import { ABOUT, NOTES } from './notes.js';
import { VERSION } from './version.js';

const $ = id => document.getElementById(id), KEEP = 'skewb', SCREENS = ['photos', 'library', 'bank', 'mix', 'hand', 'corners', 'which', 'none', 'check', 'lost', 'tutorial', 'guide'];      // photos: the first screen
$('version').textContent = VERSION; const click = clicks(), set = settings(KEEP, { signs: true, sound: click }, name => { if (name !== 'signs') return; drawing.signed = set.now.signs; if (!$('guide').hidden) drawing.again(); });      // the gear in the menu (#272)
menu({ version: VERSION, notes: NOTES, ...ABOUT, settings: set, hold: (on, left) => bar.menu(on, left) });
top({ lost: $('lostBtn'), again: $('again'), back: $('out'), home: $('restart'), settings: set });      // icons at the top of the guiding, and the gear (#275)
const screen = name => { if (['photos', 'library'].includes(name)) address(''); SCREENS.forEach(s => { $(s).hidden = s !== name; }); $('tools').hidden = name !== 'guide'; $('lang').hidden = name !== 'photos'; $('name').hidden = name !== 'photos'; document.querySelector('main').classList.toggle('guiding', ['guide', 'lost'].includes(name)); scrollTo(0, 0); };
let noticed = '', told = '';
const say = t => { noticed = t; $('notice').textContent = T(t); $('notice').hidden = !t; }, hands = c => T(`the ${NAMES[c.see('D', 'D')]} centre at the bottom and the ${NAMES[c.see('F', 'F')]} centre in front`);
const pause = ms => new Promise(r => setTimeout(r, ms));

// ---- the guide's page: the only place the cases come from.
let rules = null;
const page = fetch('../../guides/skewb/index.html', { cache: 'no-cache' }).then(r => { if (!r.ok) throw new Error(r.status); return r.text(); }).then(html => {
  const p = readPage(html);
  rules = { beginner: p.cases, advanced: p.cases };
  if (changed(p.words).length) say('The guide has changed. This page may not follow it yet.');
}).catch(() => say('The guide could not be read. Check your connection and open the page again.'));

// ---- 1. photos
let photos = [], open = null;                                      // photo: {n: its number, img, small, q, sure, again: what is wrong with it} (#209)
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
  photos = added(photos, Object.assign(p, findFace(p.img)));
}
function thumbs() { tiles($('thumbs'), photos, coming, { T: T, net, open: corners, away, state: p => (!p.sure ? ['Tap: show the corners'] : p.again ? [p.again] : ['Found', true]) }); }
/** Takes a photo away. While others are still being read the page only shows it; it looks at them all when they are there. */
function away(p) { photos = photos.filter(o => o !== p); if (coming) thumbs(); else look(); }
/** While the app works on the photos a line stays at the bottom of the screen: how far it is, an empty place for each photo that is still to come, and at the end a sand clock (Boaz, issues 62 and 66). */
let coming = 0;
function busyWith(text, part = 0, sand = false) { const e = $('problem'); told = text; e.textContent = T(text); e.classList.toggle('busy', !!text); e.classList.toggle('sand', sand); e.style.setProperty('--part', `${Math.round(part * 100)}%`); }
for (const id of ['files', 'shot']) if ('oncancel' in $(id)) {      // the phone may need some seconds before it gives the photos to the page
  let before = ''; $(id).addEventListener('click', () => { before = told; busyWith('Waiting for your photos…'); }); $(id).addEventListener('cancel', () => { busyWith(''); told = before; $('problem').textContent = T(told); });
}
function net(c, p, dots) {
  const g = c.getContext('2d'), k = c.width / p.img.w;
  g.drawImage(p.small, 0, 0, c.width, c.height);
  g.strokeStyle = p.sure || dots ? '#00e08a' : '#ff4d4d'; g.lineWidth = Math.max(2, c.width / 160);
  for (const [a, b] of LINES) { g.beginPath(); g.moveTo(...onto(p.q, ...a).map(v => v * k)); g.lineTo(...onto(p.q, ...b).map(v => v * k)); g.stroke(); }
  if (dots) for (const [x, y] of p.q) { g.beginPath(); g.arc(x * k, y * k, c.width / 28, 0, 7); g.fillStyle = 'rgba(0,224,138,.45)'; g.fill(); g.stroke(); }
}
/** The phone may empty every canvas while the page is in the background, and the camera sends it there: back in the page the photos are put back from what was read (issue 196). */
function photosBack() {
  if (document.hidden) return;
  photos.forEach((p, i) => { p.small.getContext('2d').putImageData(new ImageData(p.img.data, p.img.w, p.img.h), 0, 0); const c = $('thumbs').children[i]?.querySelector('canvas'); if (c) net(c, p); });
  if (open && photos.includes(open)) net($('big'), open, true);
}
document.addEventListener('visibilitychange', photosBack); addEventListener('pageshow', photosBack);
/** "Go on": forward again from the photos to where they led, at once, while nothing was changed (Boaz, issue 70). */
let onward = null;
function forth(f) { onward = f; $('onward').hidden = !f; }
$('onward').onclick = () => onward();
async function look() {
  const run = look.run = (look.run || 0) + 1; busyWith(''); forth(null);
  photos.forEach(p => { p.again = false; });
  thumbs();
  const tell = t => { told = t; $('problem').textContent = T(t); toNamed($('thumbs'), $('problem')); };
  const lost = photos.filter(p => !p.sure); if (lost.length) return tell(`Tap ${called(lost)} and show me the corners.`);
  if (photos.length < 6) return tell(photos.length ? `${6 - photos.length} more to go.` : '');
  if (photos.length > 6) return tell('There are more than six photos. Remove the extra ones with the trash icon.');
  busyWith('Analyzing your Skewb…', 1, true); const since = performance.now(); await new Promise(r => requestAnimationFrame(() => setTimeout(r)));      // on the screen before the work begins, and long enough to read
  const r = assemble(photos.map(p => readFace(p.img, p.q))); await pause(Math.max(0, 600 - (performance.now() - since)));
  if (run !== look.run) return; busyWith(''); if ($('photos').hidden) return;
  if (r.error === 'twice') { r.photos.forEach(i => { photos[i].again = 'The same face'; }); thumbs(); return tell(`${called(photos.filter(p => p.again), true)} show the same face. Remove one of them and add the face that is missing.`); }
  if (r.error) {
    photos.forEach((p, i) => { p.again = r.photos.includes(i) && 'Take it again'; }); thumbs(); const least = photos.filter(p => p.again);
    return tell(`The six photos don't fit together.${least.length ? ` ${called(least, true)} ${least.length > 1 ? 'fit least: remove them and take them again' : 'fits least: remove it and take it again'}.` : ''} Look that no lamp or window shines on the face, and that nothing was turned between the photos.`);
  }
  tell('');
  const only = {}; forth(r.cubes.length === 1 ? () => check(r.cubes[0], r.unsures[0], null, only) : which(r.cubes, r.unsures)); onward();
}
/** The photos fit more than one Skewb: the reader chooses, the app never does (issue 58). Each is shown whole, the likeliest first. */
let byHandNow = false;
const MOST = 8, fitting = none({ screen: name => screen(name), hold: () => T('the white centre at the bottom'), fresh: () => (byHandNow ? enter() : newPhotos()), words: { get en() { return NONE[byHandNow ? 'enHand' : 'en']; }, get he() { return NONE[byHandNow ? 'heHand' : 'he']; } } });
/** hand: the Skewb was entered by hand, its sides held any way round (#203): other words, and back to its page. */
function which(cubes, hard, hand = false) {
  const all = cubes.slice(0, MOST).map((c, i) => ({ c: held(c), hard: hard[i], note: {}, own: c }));
  return function ask() {
    byHandNow = hand; document.documentElement.lang += ''; screen('which');      // the words of the question are written anew when the language is set (shared/none.js)
    $('whichHold').textContent = T('Hold your Skewb with the white centre at the bottom. Which one is yours?');
    const box = $('cubes'), across = 2; box.style.setProperty('--n', across); box.style.setProperty('--rows', Math.ceil(all.length / across)); box.style.setProperty('--high', 1.02);
    box.replaceChildren(...all.map((o, i) => { const b = document.createElement('button'), e = document.createElement('canvas'); e.className = 'cube'; b.setAttribute('aria-label', T(`Skewb ${i + 1}`)); b.append(e); b.onclick = () => check(o.own, o.hard, ask, o.note, hand ? '' : null); return b; })); $('whichBack').onclick = () => (hand ? enter() : screen('photos'));
    const draw = () => all.forEach((o, i) => new Drawing(box.children[i].firstChild).show(o.c)); draw(); if (fitting()) draw();
  };
}
$('files').onchange = $('shot').onchange = async e => {
  if (e.target.files.length) forth(null);
  const files = [...e.target.files], bad = [];
  e.target.value = '';
  for (const [i, f] of files.entries()) { coming = files.length - i; busyWith(`Reading photo ${i + 1} of ${files.length}…`, i / files.length); thumbs(); await pause(20); try { await add(f); } catch (x) { bad.push(T(x.message)); } }
  coming = 0; await look();
  if (bad.length) $('problem').textContent = bad.join(' ');
};
function corners(p) {
  open = p; p.was = { q: p.q.map(q => [...q]), moved: p.moved }; screen('corners'); $('corners').querySelector('h2').textContent = T(`Photo ${p.n}: Put the four dots on the corners of the face`);
  const c = $('big'), lens = $('lens'); c.width = p.img.w; c.height = p.img.h; net(c, p, true); lens.hidden = true;
  let held = -1, off = [0, 0];
  const at = e => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) * c.width / r.width, (e.clientY - r.top) * c.height / r.height]; }, put = ([x, y]) => [Math.max(0, Math.min(c.width, x + off[0])), Math.max(0, Math.min(c.height, y + off[1]))];
  const look = () => {      // under a finger nothing is seen: the place of the dot, larger, in the corner of the picture that is farther away
    const [x, y] = p.q[held], g = lens.getContext('2d'), w = c.width / 5; lens.hidden = false; lens.style[x > c.width / 2 ? 'left' : 'right'] = '8px'; lens.style[x > c.width / 2 ? 'right' : 'left'] = 'auto';
    g.fillStyle = '#000'; g.fillRect(0, 0, 240, 240); g.drawImage(p.small, x - w / 2, y - w / 2, w, w, 0, 0, 240, 240); g.lineWidth = 3; g.strokeStyle = '#00e08a'; g.beginPath(); for (const n of [1, 3]) { const [a, b] = p.q[(held + n) % 4], d = Math.hypot(a - x, b - y) || 1; g.moveTo(120, 120); g.lineTo(120 + (a - x) / d * 200, 120 + (b - y) / d * 200); } g.stroke();
  };
  c.onpointerdown = e => { const [x, y] = at(e), d = p.q.map(q => Math.hypot(q[0] - x, q[1] - y)); held = d.indexOf(Math.min(...d)); off = d[held] < c.width / 9 ? [p.q[held][0] - x, p.q[held][1] - y] : [0, 0]; p.q[held] = put([x, y]); p.moved ||= !off[0] && !off[1]; c.setPointerCapture(e.pointerId); net(c, p, true); look(); };      // near a dot: it is moved from where it is, without a jump
  c.onpointermove = e => { if (held < 0) return; p.q[held] = put(at(e)); p.moved = true; net(c, p, true); look(); };
  c.onpointerup = c.onpointercancel = () => { held = -1; lens.hidden = true; };
}
$('cornersOk').onclick = () => {
  if (open.moved) { const f = findFace(open.img, open.q); if (f.sure) open.q = f.q; }
  const same = open.sure && !open.moved, first = !open.sure; open.sure = true; open.moved = false; const more = first && photos.find(p => !p.sure); if (more) { corners(more); return; }      // the next red one at once
  screen('photos'); same && onward ? onward() : look();
};
$('cornersBack').onclick = () => { Object.assign(open, open.was); screen('photos'); thumbs(); };      // the dots as they were (#231)
$('remove').onclick = () => { screen('photos'); away(open); };
$('no').onclick = () => { if (note) note.was = { cube, unsure, fresh, saved }; again ? again() : screen('photos'); };

// ---- 2. Is this your Skewb? The reader can put a square right
const view = new Drawing($('checkCube'));
let cube = null, picked = null, unsure = [], fresh = false, saved = null;      // fresh: as the photos were read, no square changed yet; saved: the id of this cube in "My Skewbs", if it has a name there
let entered = null;                                                              // entered by hand: the turns of the whole Skewb from there to here; null: from photos
let again = null, note = null;                                                   // the question before "Is this your Skewb?", when the photos fit more than one; what the reader put right, for "Go on" after "Back"
function check(c, hard = [], back = null, mine = null, hand = null) {                                       // held as at the start of the guiding; the squares that were hard to read go with it
  const now = held2(c); entered = hand === null ? null : `${hand} ${now.way}`.trim(); cube = now.cube; unsure = CELLS.filter(id => hard.includes(now.from[id])); picked = null; fresh = true; nameHere(null); saved = named().find(k => start(k) === packed(cube))?.id || null;
  again = back; note = mine; if (note?.was) { ({ cube, unsure, fresh, saved } = note.was); if (!named().some(k => k.id === saved)) saved = null; }
  document.querySelector('#check .hold').textContent = hands(cube);
  screen('check'); address(checkAt()); checked(); if (entered !== null) follow();
}
const checkAt = () => 'check=' + packed(cube) + (entered === null ? '' : '.hand');
/** The Skewb as the guiding holds it, the turns to there, and where each square of it was before. One that can't be stays as it is: a square was changed, perhaps the white centre itself. */
function held2(c) { const way = legal(c.colours).ok ? holding(c) : '', from = new Cube(Object.fromEntries(CELLS.map(id => [id, id]))).turn(way).colours; return { cube: c.copy().turn(way), way, from }; }
function checked() {
  const r = legal(cube.colours), marks = r.ok ? unsure : r.squares;
  view.show(cube, picked ? [{ ids: [picked], colour: 'cyan' }] : marks.length ? [{ ids: marks, colour: 'orange' }] : []);
  $('warn').textContent = [r.ok ? unsure.length && 'The fields with a pink frame were hard to read. Compare them well.' : r.why, fresh && !r.ok && entered === null && 'Are several fields different? The light may be the reason: take the photos again, all in the same light.'].filter(Boolean).map(T).join(' ');
  $('yes').disabled = $('save').disabled = !r.ok;
  $('save').querySelector('svg').toggleAttribute('hidden', !saved); $('save').setAttribute('aria-label', T(saved ? 'Saved' : 'Save')); $('save').title = saved ? T('Change the name') : '';
  $('palette').hidden = !picked;
  $('palette').replaceChildren(...Object.keys(NAMES).map(k => { const b = document.createElement('button'); b.style.background = COLOURS[k][0]; b.setAttribute('aria-label', T(NAMES[k])); b.setAttribute('aria-pressed', !!picked && cube.colours[picked] === k); b.onclick = () => { cube.colours[picked] = k; unsure = unsure.filter(id => id !== picked); picked = null; fresh = false; address(checkAt()); if (entered !== null) follow(); mended(); checked(); }; return b; }));
}
$('checkCube').onclick = e => { const id = view.squareAt(e.offsetX, e.offsetY); picked = id; checked(); document.querySelector('#check .hold').textContent = hands(cube); };      // a centre too: a lamp that shines on it can give it another name
$('yes').onclick = () => { const hand = entered !== null; if (hand) write(HAND, {}); begin(cube, hand ? 'hand' : 'photos', null, false, saved); };
// "Save": in "My Skewbs" with a name, also when it is never started (Boaz, issue 51)
const asKept = () => ({ parts: [first(cube.colours, lastWay())], from: entered === null ? 'photos' : 'hand', at: 0, sound: voice.on, time: Date.now() });
/** A colour was put right after it was saved: the same cube, the same name. (One that was solved already on this phone stays as it is.) */
function mended() { const k = saved && named().find(x => x.id === saved); if (!k) return; if (k.at) saved = null; else if (legal(cube.colours).ok) setNamed(named().map(x => (x.id === saved ? { ...asKept(), id: saved, name: x.name } : x))); }
function nameHere(form) { const row = $('no').parentNode; if (row.nextElementSibling) row.nextElementSibling.remove(); row.hidden = !!form; if (form) { row.after(form); form.ready(); } }
$('save').onclick = () => {
  const old = named().find(k => k.id === saved), n = 1 + Math.max(0, ...named().map(k => +(/^(?:Skewb|סקיוב) (\d+)$/.exec(k.name) || [])[1] || 0)), back = () => { nameHere(null); checked(); $('save').focus(); };
  nameHere(nameForm(old ? old.name : T(`Skewb ${n}`), name => {
    const k = old || recent().find(k => start(k) === packed(cube)) || { ...asKept(), id: Date.now().toString(36) }; saved = k.id; own.call(k, name);
    back();
  }, back));
};

// ---- or entered by hand, colour by colour (#188). What is there is kept until the guiding starts with it; it is in the address too, for a browser that keeps nothing.
const HAND = KEEP + '-hand', COLOURS = Object.fromEntries(Object.entries({ W: '#f0eee7', Y: '#f1e806', B: '#4fa3d2', G: '#74cc1c', R: '#cb1c34', O: '#f56c08' }).map(([k, v]) => [k, [v, NAMES[k]]]));
const heldAs = (c, side) => new Cube(c).turn(upTo(side)), handView = new Map();
const byhand = byHand({ section: $('hand'), colours: COLOURS, many: 5, sides: SIDES, check: sound, T, words: FIELD, leave: () => screen('photos'),
  draw(el, c, side, wrong, turn) {      // small, without the hidden faces: each side is on the page anyway
    if (!handView.has(el)) handView.set(el, new Drawing(el, true)); const d = handView.get(el), on = Object.fromEntries(CELLS.map(id => [id, c[id] || 'grey'])), at = heldAs(on, side), marks = heldAs(Object.fromEntries(CELLS.map(id => [id, wrong.includes(id)])), side).colours, ids = CELLS.filter(id => marks[id] && 'UFR'.includes(id[0])), m = ids.length ? [{ ids, colour: 'orange' }] : [];
    d.stop(); if (turn) d.play(heldAs(on, side - 1), TURNS[side][0], []).then(done => done && d.show(at, m)); else d.show(at, m);
  },
  keep: k => { write(HAND, { ...k, time: Date.now() }); address('hand=' + CELLS.map(id => k.c[id] || '-').join('') + k.side); },
  done: c => { const all = skewbs(c); if (all.length === 1) check(all[0], [], enter, null, ''); else which(all, all.map(() => []), true)(); } });
const enter = () => { screen('hand'); byhand.open(read(HAND)); };
/** The page by hand gets what stands at "Is this your Skewb?", held as the reader entered it, and how it was turned from there (way); a square that was put right goes back with one tap. */
function follow() {
  const k = read(HAND) || {}, from = new Cube(Object.fromEntries(CELLS.map(id => [id, id]))).turn(entered).colours, c = Object.fromEntries(CELLS.map(id => [from[id], cube.colours[id]])), was = Object.fromEntries(CELLS.filter(id => k.c && k.c[id] !== c[id]).map(id => [id, k.c[id] || null])), side = k.side ?? SIDES.length - 1;
  write(HAND, { c, side, turned: false, way: entered, past: [...(k.past || []), ...(Object.keys(was).length ? [{ side, was }] : [])], time: Date.now() });
}
/** After a reload at "Is this your Skewb?": how it was turned since it was entered. Nothing kept that fits: then it was entered as it is held now. */
function wayTo(c) { const k = read(HAND); if (k?.c && typeof k.way === 'string' && packed(new Cube(k.c).turn(k.way)) === packed(c)) return k.way; write(HAND, {}); return ''; }
$('byHand').onclick = enter;

// ---- a scrambled Skewb, or a ready one, instead of photos
let mixed = null;
/** Five rows of three turns, Left and Right in turn, and between them the whole Skewb is turned: so every corner gets its turn. */
function mix() {
  const rnd = n => Math.floor(Math.random() * n), rows = Array.from({ length: 5 }, (_, k) => { const from = rnd(2); return [...[0, 1, 2].map(i => 'RL'[(i + from) % 2] + ['', "'"][rnd(2)]), ...(k < 4 ? [k % 2 ? 'y' : 'side'] : [])]; });
  mixed = new Cube(SOLVED).turn(rows.flat().join(' '));
  $('mixMoves').replaceChildren(...rows.map(l => { const e = document.createElement('li'), b = document.createElement('b'), t = document.createElement('span'); b.dir = 'ltr'; b.textContent = l.filter(m => !whole(m)).join(' '); t.textContent = l[3] ? T({ y: 'then turn left', side: 'then lay it on its side' }[l[3]]) : ''; e.append(b, t); return e; }));
  new Drawing($('mixCube')).show(mixed);
}
$('scramble').onclick = () => { screen('mix'); mix(); };
$('mixNew').onclick = mix;
$('mixGo').onclick = () => begin(mixed, 'scramble');
$('mixBack').onclick = $('bankBack').onclick = $('mineBack').onclick = () => screen('photos');
const pictures = (list, cubes) => [...list.querySelectorAll('canvas')].forEach((e, i) => new Drawing(e, true).show(cubes[i]));
let bank = null;
const loaded = async () => { await page; if (!rules) return false; try { bank = bank || await (await fetch('cubes.json')).json(); return true; } catch { say('The Skewbs could not be loaded. Check your connection and try again.'); return false; } };
$('choose').onclick = async () => {
  if (!await loaded()) return;
  screen('bank');
  const cubes = bank.map(ready);
  $('list').replaceChildren(...bank.map((c, i) => row(T(c.name), T(about(cubes[i], rules.advanced)), () => begin(cubes[i], 'bank'))));
  pictures($('list'), cubes);
};

// ---- 3. guiding
const drawing = new Drawing($('cube')), voice = new Voice(line);
// The steps are made from parts (way.js).
let parts = [], from = 'photos', steps = [], at = 0, busy = false, moving = false, turned = 0, waits = null;      // turned: turns of this screen that the drawing has made; moving: it makes one now; waits: after a reload in the middle of a page: go on after so many turns (#223)
const wayNow = () => parts[parts.length - 1].way;
const build = () => { steps = made(parts, rules, from); bar.jumped = linkedAt = -1; };
let linkedAt = -1;                                                  // the page that a link opened: there the line says that it is an example (#219)
const lookOf = s => `${s.title} ${packed(s.after)}`;
// What is kept: the last cube, the last five without a name (another cube must not wipe one out: Boaz, issue 46), and the ones with a name: {time, list: [{id, name, parts, at, ...}]}.
// Some browsers keep nothing for a page: then at least until it is closed.
const SOUND = KEEP + '-sound', SPEED = KEEP + '-pace';
let mine = null;                                                    // the id of the cube that is being solved
const start = k => packed(new Cube(k.parts[0].colours)), own = store({ key: KEEP, start, copy: keepLasting }), { read, write, last: kept, named, setNamed, recent, way: lastWay } = own;
let pace = read(SPEED)?.pace; if (!PACE.reader[pace]) pace = 'normal';
voice.on = (read(SOUND) || { on: true }).on;
/** turn: only one more turn is made, so the lists stay as they are */
/** A page of the Tutorial (lesson.js), not of a solve: nothing of it is kept. */
const inLesson = () => !!steps[at]?.lesson, matters = s => (s.lesson ? s.grey : greyOf(s));
const keep = (turn = false) => { if (inLesson()) { if (!lessons.helping) address('learn=' + steps[at].id); return; } const k = { parts, from, at, turned, look: lookOf(steps[at]), sound: voice.on, id: mine }; if (turn) write(KEEP, { ...k, time: Date.now() }); else own.save(k); address('cube=' + short(k)); };
const short = k => [k.from, k.id || '', `${k.at}.${k.turned}`, sum(k.look), ...k.parts.map(p => [packed(new Cube(p.colours)), p.way, p.open ? p.open.stage + (p.open.intro ? '.' : '') : '', p.cut].join())].join(';');
const colours = t => { if (!/^[WYBRGO]{30}$/.test(t)) throw new Error('no cube'); return ready({ colours: t }).colours; };
function long(t) {
  try {
    const [source, id, at, look, ...l] = t.split(';'), parts = l.map(p => { const [c, way, stage, cut] = p.split(','), name = stage.replace('.', ''); if (!rules[way] || stage && !STAGES[name]) throw new Error('no part'); return { colours: colours(c), way, open: stage ? { stage: name, intro: stage.endsWith('.') } : null, cut: +cut || 0 }; });
    const [page, turned] = at.split('.');
    return parts.length ? { parts, from: source, at: +page, turned: turned === undefined ? undefined : +turned, sum: look, sound: voice.on, id: id || null } : null;
  } catch { return null; }
}
/** The step where a kept cube goes on. The app may have changed since: then the step that looks the same. A solved one begins again. */
const stepOf = (steps, k) => { const all = steps.map(lookOf), same = looksLike(k), i = all[k.at] && same(all[k.at]) ? k.at : all.findIndex(same); return i < 0 ? within(steps, k)?.i ?? 0 : steps[i].end ? 0 : i; };
const looksLike = k => t => (k.look ? t === k.look : sum(t) === k.sum);
/** Until 1.36 each turn of a new row was a page of its own: {i, done}, the page that has this turn now, and the turns of it that were made (#259). */
const within = (steps, k) => { const same = looksLike(k); for (const [i, s] of steps.entries()) if (s.together) for (let d = 1; d < s.turn.length; d++) if (same(`${s.title} ${packed(inside(s, d))}`)) return { i, done: d - (k.turned === 0 ? 1 : 0) }; return null; };
/** How many turns of page i a kept cube has made; null: all, or an older version kept it. */
const doneOf = (i, k) => (!looksLike(k)(lookOf(steps[i])) ? within(steps, k)?.done ?? null : Number.isInteger(k.turned) && k.turned >= 0 && i === k.at ? Math.min(k.turned, steps[i].turn.length) : null);

// ---- my cubes: the last five without a name, and those with a name, each where the reader left it
const nameOf = (k, last) => T(last ? 'Last Skewb' : { photos: 'The Skewb from your photos', hand: 'The Skewb you entered', scramble: 'The scrambled Skewb' }[k.from] || 'The Skewb you chose');
const { library, nameForm } = myCubes({ T, words: { ask: 'Delete this Skewb?', field: 'A name for this Skewb' }, show: () => screen('library'), lasts: () => own.lasts || !!window.claude, ready: async () => { await page; return !!rules; },
  list: () => own.list(nameOf).map(c => { const { k } = c, steps = made(k.parts, rules, k.from), i = stepOf(steps, k), n = STAGES[steps[i].stage]; return { ...c, cube: steps[i].cube, line: n ? `Step ${n[0]} of 4: ${n[1]}` : steps[k.at]?.end ? 'Solved. Tap to start again.' : 'From the start' }; }),
  draw: (l, cubes) => l.forEach((e, i) => new Drawing(e, true).show(cubes[i])), open: c => begin(null, c.k.from, c.k), call: (c, name) => own.call(c.k, name), remove: c => own.remove(c.k) });

/** last: a kept cube, to go on with. still: after a reload; the page may not play a sound before a tap. id: the cube has a name already. */
async function begin(cube, source, last = null, still = false, id = null) {
  if (still) addEventListener('click', wake, { once: true, capture: true }); else wake();
  await page;
  if (!rules) return;
  const anew = !last && source !== 'bank' && lastWay() === 'beginner' && !cube.solved();      // a new Skewb begins with the introduction (#230); Advanced, a ready Skewb and a kept one don't
  from = source; parts = last ? last.parts : [first(cube.colours, lastWay())]; mine = last?.id || id || own.idFor({ parts }); build();      // the same cube again is not a second row
  at = last ? stepOf(steps, last) : 0;
  if (!still) opener.opened(); screen('guide'); if (anew) { halt(0, true); introduced = true; return lessons.help('puzzle'); }
  const done = last && doneOf(at, last);
  if (still) resume(done); else go(at, done || 0);
}
/** The page waits for Next. done: after so many of its turns, and Next makes the others; null: at its end. */
function resume(done, open) { halt(done, open); keep(); line('Press Next to go on.'); }
/** A link (link.js, #219). The reader's own Skewb stays in "My Skewbs". No such Skewb: the list; no such step: its first page. Here again with another link: that one. */
async function linked(hash = location.hash) {
  const lesson = /^#learn=([\w.]+)$/.exec(hash); if (lesson) { addEventListener('click', wake, { once: true, capture: true }); return learn(lesson[1]); }
  const a = linkOf(hash); if (!a) return; if (!$('guide').hidden) halt(); introduced = false; lessons.drop(); if (!await loaded()) return;
  const c = bank.find(c => c.id === a.ready); if (!c) return $('choose').click();
  addEventListener('click', wake, { once: true, capture: true });
  from = 'bank'; parts = [first(ready(c).colours, a.way)]; mine = own.idFor({ parts }); own.linked(mine, a.way); build(); at = Math.max(0, pageOf(steps, a.step)); linkedAt = at; if (at) bar.jumped = at;
  opener.opened(); say(''); screen('guide'); go(at);
}
addEventListener('hashchange', () => linked());
// The Tutorial (#230): lesson.js says what is in it, ../../shared/tutorial.js is its page and the way out of a step and back (#267).
const LINES_OF = { puzzle: 'The pieces and the turns', moves: "What R and R' mean", hold: 'Before the sledgehammer, in Step 2', star: 'For Steps 3 and 4' }, taught = async () => { await page; return !!rules; }; let pages = null, introduced = false;      // introduced: the lesson over the step is the introduction of a new Skewb
/** A lesson, or one page of it. help: only this lesson, over the step that is there. */
async function learn(id, help = false) {
  if (!help && !$('guide').hidden) halt(); if (!await taught()) return; pages ||= course(rules.beginner); if (pageAt(pages, id) < 0) return screen('tutorial');
  if (!help) { introduced = false; lessons.drop(); opener.opened(); say(''); wake(); }
  parts = [{ way: lastWay(), cut: 0 }]; mine = null; steps = help ? alone(pages, id) : pages; at = pageAt(steps, id); bar.jumped = linkedAt = -1; screen('guide'); go(at);
}
const lessons = tutorial({ T, screen, home: () => screen('photos'), ready: taught, play: learn, follow: link => { wake(); linked(link); }, keep: () => { if (!$('guide').hidden) keep(); },
  rows: Object.entries(LESSONS).flatMap(([id, name]) => (id === 'steps' ? Object.values(STAGES).map(([n, title]) => ({ id: 'steps.' + n, name: `Step ${n}`, line: title, tries: `#ready=${TRIED.id}&step=${n}` })) : [{ id, name, line: LINES_OF[id] }])),
  hold: () => { const was = { parts, from, mine, steps, at, linkedAt, jumped: bar.jumped }, done = busy || waits !== null ? turned : null; halt(done); return () => { const begins = introduced; introduced = false; halt(); ({ parts, from, mine, steps, at, linkedAt } = was); bar.jumped = was.jumped; screen('guide'); if (begins) go(at); else resume(done, done !== null); }; } });
$('learn').onclick = () => screen('tutorial');
/** The button beside the Skewb: one at a time. */
function helps(s) {
  const to = lesson => [{ text: LESSONS[lesson], tap: () => lessons.help(lesson) }];
  if (lessons.helping) return [{ text: introduced ? 'Skip intro' : 'To your step', tap: lessons.leave }];
  if (s.lesson) return s.lesson === 'puzzle' ? [{ text: 'Skip intro', tap: () => go(pageAt(steps, 'moves')) }] : [];
  return s.done ? [] : to(s.stage === 'yellow' ? 'hold' : ['top', 'sides'].includes(s.stage) ? 'star' : 'moves');
}
/** The two ways, and the small line under the heading. */
function ways() {
  const s = steps[at], then = pending(parts, steps, at); document.querySelectorAll('[data-way]').forEach(b => b.setAttribute('aria-pressed', b.dataset.way === wayNow()));
  $('part').textContent = then ? T(`${then === 'advanced' ? 'Advanced' : 'Beginner'} starts after ${s.stage === 'white' ? 'this corner' : 'these moves'}.`) : at === linkedAt ? T('This is an example.') : at === bar.jumped ? T('Your Skewb must look like this now.') : [s.name, s.sum].filter(Boolean).map(T).join(' · ');
}
function paint(s) {
  const [n, name, anchor] = STAGES[s.stage] || [], inside = inLesson();
  $('guide').classList.toggle('taught', inside); $('lostBtn').hidden = $('again').hidden = inside; $('lesson').textContent = inside ? T(LESSONS[s.lesson]) : ''; if (lessons.beside(helps(s))) drawing.sat = null;      // other buttons: another room for the Skewb
  $('where').textContent = inside ? T(`Page ${s.nr} of ${s.of}`) : n && !s.done ? T(`Step ${n} of 4: ${name}${s.count === null ? '' : ` · ${s.count} of 4 done`}`) : '';
  ways();
  const to = bar.ahead(), k = to && !inside && !to.s.done && STAGES[to.s.stage][0]; $('skip').disabled = !to;
  $('skip').title = T(inside ? 'Skip to the next lesson' : k ? `Skip to step ${k}` : 'Skip to the solved Skewb'); $('skip').setAttribute('aria-label', $('skip').title);
  title(s);
  const m = $('more'); m.replaceChildren();
  if (n && !s.done) { const a = document.createElement('a'); a.href = `../../guides/skewb/#${anchor}`; a.target = '_blank'; a.textContent = T(`Step ${n} in the guide`); m.append(a); }
  $('back').disabled = $('first').disabled = !at; $('back').title = T('Back'); $('first').title = T('Back to the start of the step. Twice: the previous step'); for (const b of ['back', 'first']) $(b).setAttribute('aria-label', $(b).title);
  speaker();
}
/** The heading; for moves the whole row, with the one that is played now in colour. */
function title(s, now = null) {
  const h = $('title'); h.className = s.big ? 'big' : ''; h.replaceChildren();
  h.style.fontSize = s.big ? `${Math.max(1.4, Math.min(2.2, 35 / s.sequence.join(' ').length))}rem` : '';      // the moves stay in one row
  h.dir = s.sequence ? 'ltr' : '';                                    // moves go from left to right, also in Hebrew
  if (!s.sequence) { h.textContent = T(s.title); return; }
  s.sequence.forEach((m, i) => { const e = document.createElement('span'); e.textContent = m; e.className = i === now ? 'now' : 'seq'; h.append(e, ' '); });
}
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
// The text. With the voice: one sentence, the subtitle. Without it the sentences roll like the credits of a film: the newest comes in at the bottom, dark, and pushes the older ones up, pale (issue 95).
// The box keeps its place and height, so the page and the cube don't move. The reader can scroll back; then the text waits until they let go.
let newText = true, inHand = false, letGo = 0;                             // newText: the next sentence begins a new text; inHand: the reader has the text in hand
function line(t) {
  const now = $('subtitle'), text = T(t), was = now.textContent;
  if (newText) { $('rolled').querySelectorAll('.old').forEach(e => e.remove()); newText = false; }
  else if (was === text) return;
  else if (was && was !== T(LOADING)) { const o = document.createElement('p'); o.className = 'old'; o.textContent = was; now.before(o); const all = $('rolled').querySelectorAll('.old'); if (all.length > PACE.oldLines) all[0].remove(); }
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
// How fast it goes, with the voice and without it (#212): the reader's choice, one button for the voice, the text, the pauses and the turns. It is kept for the next visit.
const tempo = () => PACE.reader[pace];
voice.speed = tempo; voice.held = () => inHand; voice.time = t => timeFor(T(t));
/** What the page looks like with and without the voice. */
function quiet() { drawing.rate = bar.rush ? PACE.fast : tempo(); $('rolled').classList.toggle('off', !voice.on); speed.show(pace); Speed.spoken(voice.audio, PACE.spoken[pace]); if (voice.on) { inHand = false; $('rolled').scrollTop = 0; } }
drawing.signed = set.now.signs;
// The click of a turn (#274) is heard only while the voice is on
drawing.sound = { slide: ms => voice.on && click.slide(ms), click: quiet => voice.on && click.click(quiet), stop: () => click.stop() };
/** In a tap: the browser lets the voice and the click of a turn be heard from now on. */
const wake = () => { voice.unlock(); click.unlock(); };
drawing.free = () => { const o = $('cubebox').getBoundingClientRect(); return [...['pace', 'movesBtn'].map($), lessons.box].filter(e => e && e.offsetWidth).map(e => e.getBoundingClientRect()).map(r => [r.left - o.left, r.top - o.top, r.right - o.left, r.bottom - o.top]); };      // the buttons on the picture (#258)
// The buttons under the drawing, Pause and >> too: ../../shared/bar.js
const bar = new Bar({ T, voice, now: () => ({ steps, at, busy, turned }), number: i => number(i), go: i => (waits !== null && i !== bar.jumped && [at, at + 1].includes(i) ? go(at, waits) : go(i)), next, runOn: () => runOn(), hurried: quiet, rushes: () => { through = false; }, held: () => drawing.rest(), auto: { box: $('pace'), PACE } }), { auto } = bar;
list({ moves: MOVES, small, bar, name: m => ({ y: T('Turn left'), side: T('Lay it on its side') }[m] || m), note: ["R and L: this corner goes clockwise, as you look at it. With ' the other way.", "R ו-L: הפינה הזו מסתובבת עם כיוון השעון, כשמסתכלים עליה. עם ' בכיוון ההפוך."], cube: () => steps[at].cube, keep: () => keep() });      // the button "Moves" (#257)
const speed = new Speed({ box: $('pace'), PACE, turned: to => { pace = to; write(SPEED, { time: Date.now(), pace }); quiet(); if (through && !bar.rush) drawing.rate = PACE.fast; } });      // below Auto
// Fast forward: a tap on >>, at any moment, stops the voice and runs at three times the speed, over as many pages as it takes, to the start of the next sub-step (way.js).
// There the page begins as always. Next and >> are two buttons, each always in its own place (issue 83).
const runOn = () => waits !== null ? go(at, waits, true) : go(at + 1, 0, !starts(parts, steps, at + 1));

/** The outline that a sentence names flashes until the sentence is over: pink for a piece, cyan for its place (#202), in both languages (Boaz, 2026-12-28). `t` is the English sentence, also when the page speaks Hebrew: T() translates it later. */
const namedIn = t => ({ pink: 'orange', cyan: 'cyan' })[/highlighted in (pink|cyan)/.exec(t)?.[1]] || null;

/** The cube on page i, and its outlines, when so many of its turns are made. */
const inside = (s, done) => s.cube.copy().turn(s.turn.slice(0, done).join(' ')), marksAt = (i, done) => (!done && steps[i].acts.some(a => a.marks) && (i || steps[i].lesson) ? (steps[i].lesson ? [] : steps[i - 1].marks) : steps[i].turn.slice(0, done).reduce(carried, steps[i].before));
/** Shows step i. One thing after the other: a sentence, then the turn it speaks of, then the next sentence. */
async function go(i, done = 0, fast = false) {               // done: turns of this step that the reader has made already; fast: it runs to the next sub-step
  if (i >= steps.length) return lessons.leave();                       // after the last page of a lesson: back to the step
  if (i !== at + 1 || done || fast) newText = true;                       // another place: the old sentences don't belong to it
  inHand = through = showing = false; bar.free(); at = i; busy = true; moving = false; turned = done; waits = null; bar.hurry(fast); keep();
  const s = steps[i], mine = ++go.run, on = () => mine === go.run;
  const speak = async t => { while (true) { await bar.gate; if (!on()) return false; if (bar.rush) { $('subtitle').textContent = ''; newText = true; $('rolled').querySelectorAll('.old').forEach(e => e.remove()); return true; } if (through) { if ($('subtitle').textContent !== T(t)) voice.onSentence(t); return true; } const h = bar.holds, ok = await voice.say([t]); if (!on()) return false; if (ok) return true; if (h === bar.holds && !bar.rush && !through) return false; } };
  const wait = async ms => { for (let t = 0; t < ms && !bar.rush && !through; t += 50 * tempo()) { await bar.gate; if (!on()) return false; await pause(50); } await bar.gate; return on(); };
  const flashing = async (text, marks, saying) => { const colour = namedIn(text); if (!colour || matchMedia('(prefers-reduced-motion: reduce)').matches) return true; let over = false; saying.then(() => { over = true; }); return drawing.flash(cube, marks, colour, () => over || through || bar.rush, () => bar.paused); };
  let cube = inside(s, done), acts = s.acts;
  if (done) { let n = 0; acts = acts.slice(acts.findIndex(a => a.move && ++n === done) + 1); }
  drawing.stop(); paint(s); bar.says('Pause'); bar.show(false);
  drawing.matters = matters(s) || null; drawing.arrows = []; drawing.signs = standing(steps, i, done);
  let drawn = marksAt(i, done);       // the outlines that are on the cube now
  const faces = needed(steps)[i], film = faces !== drawing.faces && !bar.rush && !$('guide').hidden && !matchMedia('(prefers-reduced-motion: reduce)').matches;      // other hidden faces: only where a new piece begins (#258, #271)
  if (!film) { drawing.faces = faces; drawing.show(cube, drawn); }      // at once: nobody may see the Skewb of the page before
  const placed = film ? drawing.look(faces, cube, drawn, PACE.zoom, () => through || bar.rush).then(ok => { if (!ok || !on()) return false; drawing.show(cube, drawn); return true; }) : Promise.resolve(true);      // the words don't wait for it, all else that is drawn does
  if (bar.looks(i)) { $('subtitle').textContent = ''; if (!(await wait(PACE.autoLook))) return; }
  for (const [k, a] of acts.entries()) {
    const follows = () => !bar.paused && !!acts[k + 1]?.move;      // the next turn comes at once: the hidden faces wait for the last one
    if (a.signs && !drawing.signed) continue;                         // nothing to explain
    if (a.move && s.together) title(s, done);
    if (a.marks) {
      const saying = speak(a.say), [said, there] = await Promise.all([saying, wait(PACE.firstWords).then(async ok => ok && await placed && (a.arrows && same(drawn, a.marks) || await drawing.fade(cube, drawn, a.marks, namedIn(a.say) ? PACE.outlineNamed : PACE.outline)) && (!a.arrows || drawing.grow(cube, a.marks, a.arrows, PACE.arrow)) && flashing(a.say, a.marks, saying))]);
      if (!said || !there || !on()) return;
      drawn = a.marks;
    } else if (a.show) {
      showing = true; quiet(); if (through) drawing.rate = PACE.fast;
      const show = async () => { if (!(await placed)) return false; for (const [n, m] of a.show.entries()) { if (bar.rush && !n) return true; await bar.gate; if (!on() || !(await drawing.play(cube, [m], drawn, () => !bar.paused && n < a.show.length - 1))) return false; cube = cube.copy().turn(m); } return true; };      // it ends as it began
      const [said, shown] = await Promise.all([speak(a.say), show()]); if (!said || !shown || !on()) return;
      showing = false; if (through) { await bar.gate; if (!on()) return; } if (through && !s.turn.length) { go(at + 1); return; }
    } else if (typeof a === 'string' || a.say) {
      if (a.arrows) { const at = cube, now = drawn; placed.then(ok => ok && drawing.grow(at, now, a.arrows, a.move ? PACE.arrow / 2 : PACE.arrow)); }      // nobody waits for them; they stay until the first turn
      if (!(await speak(a.say || a))) return;
    }
    if (a.rest && !(await wait(PACE.beforeMoves))) return;
    if (!a.move) continue;
    if (!(await placed)) return; drawing.arrows = [];
    await bar.gate; if (!on()) return;
    quiet(); moving = true; const played = await drawing.play(cube, [a.move], drawn, follows); if (!on()) return; moving = false; if (!played) return;
    cube = cube.copy().turn(a.move); drawn = carried(drawn, a.move); turned = ++done; keep(true);
    if (through) { await bar.gate; if (!on()) return; if (done === s.turn.length) { go(at + 1); return; } drawing.rate = PACE.fast; }
  }
  if (s.together) title(s);
  if (!(await placed)) return; drawing.arrows = []; drawing.signs = standing(steps, i, s.turn.length);
  drawing.show(cube, s.marks);
  if (bar.rush && !s.end) { await bar.gate; if (on()) runOn(); return; }
  if (s.done && !matchMedia('(prefers-reduced-motion: reduce)').matches && !(await drawing.play(cube, ['y2', 'y2']))) return;      // the solved cube shows itself all round
  if (s.end) auto.end();
  if (auto.on) {
    await auto.rest(s.wait ? auto.after(s.turn.length) : PACE.nextPage, tempo, () => bar.gate, () => !on() || bar.rush); if (!on()) return;
    if (bar.rush) return runOn();
    if (auto.on) return go(at + 1);
  }
  busy = false; bar.says('Repeat'); bar.show(s.wait);
  if (!s.wait && !s.end) { await pause(PACE.nextPage / tempo()); if (await bar.left()) { if (on() && !busy) bar.show(true); return; } if (on() && !busy) go(i + 1); }
}
go.run = 0;
/** It stops, and shows the end of the page. done: after so many of its turns, to go on from there. */
function halt(done = null, open = false) {
  if (!$('guide').hidden && steps.length) keep();                     // the lists too: "My Skewbs" goes on at the same turn
  go.run++; auto.end(); busy = moving = through = showing = false; bar.hurry(false); bar.free(); voice.stop(); drawing.stop(); const s = steps[at], part = done !== null && (open || done < s.turn.length); turned = part ? done : s.turn.length; waits = part ? done : null;
  paint(s); if (part && s.together) title(s, done); drawing.matters = matters(s) || null; drawing.arrows = []; drawing.faces = needed(steps)[at]; stands(); bar.says(part ? 'Go on' : 'Repeat'); bar.show(true);
}
/** The page while nothing moves: its end, or where it waits. */
function stands() { const s = steps[at]; drawing.signs = standing(steps, at, waits ?? s.turn.length); if (waits === null) drawing.show(s.after, s.marks); else drawing.show(inside(s, waits), marksAt(at, waits)); }
/** Next, before the turns of this page are over: the talk ends at once, they are all played, and then the next page comes. A second tap, also while the Skewb turns, goes straight to the next page (Boaz, #183). So with one tap for each page every turn is seen. */
let through = false, showing = false;                                 // showing: the turns of the first page, which only show something
function next() {
  if (waits !== null) return go(at, waits);
  if (at >= steps.length - 1 && !lessons.helping) return;
  if (!busy || !showing && turned >= steps[at].turn.length) { go(at + 1); return; }
  if (through) { go(at + 1); return; }
  through = true; bar.hurry(false); if (!moving) drawing.rate = PACE.fast; voice.stop(); bar.goOn();
}
/** The start of the next of the four steps, or the solved Skewb (issue 29): {i, s} */
const number = i => steps[i].lesson ? Object.keys(LESSONS).indexOf(steps[i].lesson) + 1 : (steps[i].done ? 5 : (STAGES[steps[i].stage] || [0])[0]);
/** The speaker at the top. Off or on in the middle: it goes on from the sentence that is there. On when the step is over: the step is said again. The choice holds for every cube, also the next time. */
function speaker() { const b = $('sound'); b.className = voice.on ? '' : 'muted'; b.setAttribute('aria-label', T(voice.on ? 'Turn the voice off' : 'Turn the voice on')); b.title = b.getAttribute('aria-label'); quiet(); }
$('sound').onclick = () => { voice.turn(!voice.on); write(SOUND, { time: Date.now(), on: voice.on }); speaker(); keep(); bar.show(bar.waits); if (voice.on && !busy) go(at, waits || 0); else roll(); };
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
  const { step, done, cube } = past[k], m = done ? steps[step].turn[done - 1] : null, last = { y: 'the turn to the left', "y'": 'the turn to the right', y2: 'half round', side: 'it was laid on its side' }[m] || m;
  screen('lost');
  $('lostHold').textContent = `${T('Hold it with')} ${hands(cube)}.`;
  $('lostWhen').textContent = T(`${k ? `${k} turn${k > 1 ? 's' : ''} back` : 'Now'}${last ? `, just after ${last}` : k === past.length - 1 ? ', the Skewb you started with' : ''}.`);
  $('lostNo').disabled = k === past.length - 1;
  new Drawing($('lostCube')).show(cube);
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
$('lostPhotos').onclick = () => $('restart').click();
$('again').onclick = () => { halt(); parts = [first(parts[0].colours, wayNow())]; build(); go(0); $('where').textContent = T('Your Skewb must look like this, or press Home.'); };
$('restart').onclick = () => { halt(); introduced = false; lessons.drop(); newPhotos(); };
const opener = wayBack({ key: KEEP, screens: SCREENS, screen, halt, opens: { tutorial: () => screen('tutorial'), bank: () => $('choose').click(), library, mix: () => (mixed ? screen('mix') : false), check: () => { if (!cube) return false; screen('check'); address(checkAt()); if (entered !== null) follow(); checked(); } } });      // "Back", beside it
const out = $('out').onclick; $('out').onclick = () => {      // from a lesson over a step: to the step; from another one: to the Tutorial; from the introduction of a new Skewb: to where it was opened, when the lesson's own place in the history is gone
  if (!lessons.helping) { if (!inLesson()) return out(); halt(); return screen('tutorial'); }
  const begins = introduced; introduced = false; lessons.leave(); if (!begins) return;
  let gone = false; const on = () => { if (!gone) { gone = true; out(); } }; addEventListener('popstate', on, { once: true }); setTimeout(on, 400);
};
function newPhotos() { photos = []; look(); screen('photos'); }
document.onkeydown = e => { if ($('guide').hidden || e.target.closest('button,a')) return; const [on, off] = words.lang === 'he' ? ['ArrowLeft', 'ArrowRight'] : ['ArrowRight', 'ArrowLeft']; if (e.key === on) $('next').click(); if (e.key === off) $('back').click(); if (e.key === ' ') { e.preventDefault(); $('pause').click(); } };
addEventListener('resize', () => { if (!$('guide').hidden && !busy) stands(); });

// the language: a button on the first screen, and one beside the speaker while guiding (the step is said again), for the page and its voice. For everyone since 2026-12-25
const LANG = KEEP + '-lang';
function language(lang) { turnPage(lang); voice.load(lang === 'he' ? 'voice/he/index.json' : 'voice/index.json'); const other = lang === 'he' ? ['en', 'English', 'EN'] : ['he', 'עברית', 'עב']; for (const b of [$('lang'), $('lang2')]) [b.lang, b.title, b.textContent] = [other[0], other[1], b === $('lang') ? other[1] : other[2]]; $('lang2').setAttribute('aria-label', other[1]); say(noticed); $('problem').textContent = T(told); thumbs(); }
$('lang').onclick = $('lang2').onclick = () => { const lang = words.lang === 'he' ? 'en' : 'he'; try { localStorage.setItem(LANG, lang); } catch { /* not allowed here */ } language(lang); if (!$('guide').hidden) go(at, waits || 0); };
let spoken = 'en'; try { spoken = localStorage.getItem(LANG) || spoken; } catch { /* not allowed here */ }
language(spoken);

// Opened again: the first screen, with "My Skewbs". A reload, or an address with a Skewb: that one, where it was.
const opened = location.hash, [what, given] = [location.hash.slice(1).split('=')[0], decodeURIComponent(location.hash).split('=')[1]];
screen('photos');
if (what === 'ready' || what === 'learn') linked(opened);
openLasting([...own.keys, SOUND, SPEED], (key, t) => { const old = read(key); let k = null; try { k = JSON.parse(t); } catch { return; } if (!k || old && (old.time || 0) >= (k.time || 0)) return; own.put(key, t); if (key === SOUND) { voice.turn(k.on); speaker(); } if (key === SPEED && PACE.reader[k.pace]) { pace = k.pace; quiet(); } if (!$('library').hidden && !document.querySelector('.naming')) library(); });
if (what === 'check') try { const c = new Cube(colours(given.slice(0, 30))), hand = given.endsWith('.hand'); check(c, [], hand ? enter : null, null, hand ? wayTo(c) : null); } catch { /* not a Skewb */ }
if (what === 'hand') { const m = /^([WYBRGO-]{30})([0-5])$/.exec(given || ''); if (m && !read(HAND)?.c) write(HAND, { c: Object.fromEntries(CELLS.map((id, i) => [id, m[1][i]]).filter(([, k]) => k !== '-')), side: +m[2], turned: false }); enter(); }
if (what === 'cube') page.then(() => { const k = rules && long(given); if (k) begin(null, k.from, k, true); });
