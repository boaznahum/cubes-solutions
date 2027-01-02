// The page: photos, a scrambled or a ready cube -> check -> guiding. Everything runs in the browser.
import { onto, findFace, readFace } from './photos.js';
import { assemble } from './assemble.js';
import { NAMES, legal } from './legal.js';
import { Drawing, carried, placeOf } from './draw.js';
import { CELLS, Cube, SOLVED, quarters, spec } from './cube.js';
import { scene, solid } from './render.js';
import { freePlay } from './play.js';
import { readPage } from './page.js';
import { simple } from './simple.js';
import { changed } from './recipe.js';
import { SAY, STAGES, held, history, holding, matters } from './guide.js';
import { anew, change, first, made, pending, starts } from './way.js';
import { back as inColour, startOf } from './colours.js';
import { LOADING, Voice } from '../../shared/voice.js';
import { stays } from '../../shared/rolled.js';
import { PACE, timeFor } from './pace.js';
import { Speed } from '../../shared/auto.js';
import { needed } from './view.js';
import { wayBack } from '../../shared/back.js';
import { list as movesList } from '../../shared/moves.js';
import { MOVES, small as movePicture } from './moves.js';
import { Bar } from '../../shared/bar.js';
import { LESSONS, alone, course, pageAt } from './lesson.js';
import { tutorial } from '../../shared/tutorial.js';
import { settings } from '../../shared/settings.js';
import { clicks } from '../../shared/click.js';
import { top } from '../../shared/top.js';
import { signs } from './signs.js';
import { about, packed, ready } from './bank.js';
import { asked as linkOf, pageOf } from './link.js';
import { keepLasting, openLasting } from './lasting.js';
import { T, page as words, turnPage } from './words.js';
import { VERSION } from './version.js';
import { ABOUT, NOTES } from './notes.js';
import { menu } from '../../shared/menu.js';
import { none } from '../../shared/none.js';
import { byHand } from '../../shared/byhand.js';
import { address, myCubes, row, store, sum, trash } from '../../shared/cubes.js';
import { CENTRES, SIDES, TURNS, asNamed, check as sound, cubes as canBe, upTo } from './hand.js';

const $ = id => document.getElementById(id), KEEP = 'beginner-3x3', SCREENS = ['photos', 'library', 'tutorial', 'bank', 'mix', 'hand', 'corners', 'which', 'none', 'check', 'lost', 'played', 'guide'], reopened = window.history.state?.play ? window.history.state : null;      // reopened: the page was loaded again while the reader played with the cube (#279); before the address is written, which wipes it
$('version').textContent = VERSION; const click = clicks(), set = settings(KEEP, { signs: true, sound: click }, name => { if (name !== 'signs') return; drawing.signed = set.now.signs; if (!$('guide').hidden) drawing.again(); });      // the gear in the menu (#272)
menu({ version: VERSION, notes: NOTES, ...ABOUT, settings: set, hold: (on, left) => bar.menu(on, left) });
top({ lost: $('lostBtn'), again: $('again'), back: $('out'), home: $('restart'), settings: set });      // icons at the top of the guiding, and the gear (#275)
const screen = name => { if (['photos', 'library', 'tutorial'].includes(name)) address(''); SCREENS.forEach(s => { $(s).hidden = s !== name; }); $('tools').hidden = name !== 'guide'; $('lang').hidden = name !== 'photos'; $('name').hidden = !['photos', 'corners'].includes(name); document.querySelector('main').classList.toggle('guiding', ['guide', 'lost', 'played'].includes(name)); scrollTo(0, 0); };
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
let photos = [], open = null;                                      // photo: {n, img, small, q, sure}. n: its number on the page; it keeps it, and a new photo takes the lowest one that is free (Boaz, issue 209)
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
  Object.assign(p, findFace(p.img)); p.n = 1; while (photos.some(o => o.n === p.n)) p.n++;
  photos = [...photos, p].sort((a, b) => a.n - b.n);
}
function thumbs() {
  $('thumbs').replaceChildren(...photos.map(p => {
    const tile = document.createElement('div'), foot = document.createElement('div'), n = document.createElement('b'), b = document.createElement('button'), c = document.createElement('canvas'), s = document.createElement('span');
    c.width = 240; c.height = Math.round(240 * p.img.h / p.img.w);
    net(c, p); const state = !p.sure ? 'Tap: show the corners' : p.again || 'Found'; s.textContent = T(state);
    tile.className = p.sure && !p.again ? '' : 'bad'; b.setAttribute('aria-label', T(`Photo ${p.n}: ${state}`)); b.append(c, s); b.onclick = () => corners(p);
    n.textContent = p.n; foot.append(n, trash(T(`Remove photo ${p.n}`), () => away(p))); tile.append(b, foot);
    return tile;
  }), ...Array.from({ length: coming }, () => { const e = document.createElement('i'); e.setAttribute('aria-hidden', 'true'); return e; }));
}
/** The photos that the text speaks of are brought on the screen, above the text that stays at its bottom. They keep their order: the text names them by number. */
function toRed() {
  const red = [...$('thumbs').querySelectorAll('.bad')].map(e => e.getBoundingClientRect()); if (!red.length) return;
  const top = red[0].top - 8, hidden = red[red.length - 1].bottom + 8 - (innerHeight - $('problem').offsetHeight); scrollBy(0, top < 0 ? top : Math.max(0, Math.min(top, hidden)));
}
const listed = l => (l.length === 1 ? `${l[0]}` : `${l.slice(0, -1).join(', ')} and ${l[l.length - 1]}`);
/** "photo 3", "photos 2 and 5", "photos 1, 2 and 5" */
const called = l => `photo${l.length > 1 ? 's' : ''} ${listed(l.map(p => p.n))}`;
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
  for (let i = 0; i < 4; i++) for (const [a, b] of [[[i / 3, 0], [i / 3, 1]], [[0, i / 3], [1, i / 3]]]) { g.beginPath(); g.moveTo(...onto(p.q, ...a).map(v => v * k)); g.lineTo(...onto(p.q, ...b).map(v => v * k)); g.stroke(); }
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
  const tell = t => { told = t; $('problem').textContent = T(t); toRed(); };
  const lost = photos.filter(p => !p.sure); if (lost.length) return tell(`Tap ${called(lost)} and show me the corners.`);
  if (photos.length < 6) return tell(photos.length ? `${6 - photos.length} more to go.` : '');
  if (photos.length > 6) return tell('There are more than six photos. Remove the extra ones with the trash icon.');
  busyWith('Analyzing your cube…', 1, true); const since = performance.now(); await new Promise(r => requestAnimationFrame(() => setTimeout(r)));      // on the screen before the work begins, and long enough to read
  const r = assemble(photos.map(p => readFace(p.img, p.q))); await pause(Math.max(0, 600 - (performance.now() - since)));
  if (run !== look.run) return; busyWith(''); if ($('photos').hidden) return;
  if (r.error === 'twice') {
    r.photos.forEach(i => { photos[i].again = 'The same face?'; }); thumbs(); const list = a => `${listed(a.map(c => NAMES[c]))} face${a.length > 1 ? 's' : ''}`, one = r.missing.length === 1;
    return tell(`P${called(photos.filter(p => p.again)).slice(1)} show the ${list(r.twice)}, and the ${list(r.missing)} ${one ? 'is' : 'are'} missing. The middle square tells which face it is. ${one ? `Remove one and add the other.` : `Remove the extra ones and add the missing ones.`}`);
  }
  if (r.error === 'moved') return tell("Some stickers seem to be in wrong places. Then this cube can't be solved until they are put right. Or was a layer turned between the photos, or was the light very different? Then take all six again, in the same light.");
  if (r.error) {
    photos.forEach((p, i) => { p.again = r.photos.includes(i) && 'Take it again'; }); thumbs(); const least = photos.filter(p => p.again);
    return tell(`The six photos don't fit together.${least.length ? ` P${called(least).slice(1)} ${least.length > 1 ? 'fit least: remove them and take them again' : 'fits least: remove it and take it again'}.` : ''} Look that no lamp or window shines on the face, and that no layer was turned between the photos.`);
  }
  tell('');
  const only = {}; forth(r.cubes.length === 1 ? () => check(r.cubes[0], r.unsure, r.moved, null, only) : which(r.cubes, r.unsures)); onward();
}
/** The photos fit more than one cube: the reader chooses, the app never does (Boaz, issue 58). Up to four cubes: all of them, whole. More: one picture for each look of the yellow and the blue face
 *  together, then of the next two faces, until one cube is left. A face is named by its middle square. */
const ASK = [['Y', 'B', ''], ['W', 'R', 'x2 y'], ['O', 'G', 'x2 z']];      // the middle squares on top and in front, and the turn from yellow on top, blue in front
let asked = ['yellow', 'blue'];                                   // the middle squares on top and in front in the question that is asked now
/** The same question for a cube that was entered by hand (issue 203). */
const handWords = () => (byHandNow ? { read: T('All squares are there.'), fresh: T('Back to the squares'), say: hold => [[T('Hold it as in the pictures'), ` ${T('and look once more')}: ${hold}.`], [T('Is a square wrong?'), ` ${T('Go back and compare all six sides.')}`], [T('Still none?'), ` ${T("Then a sticker or a piece is in a wrong place. The cube can't be solved until that is put right.")}`]] } : {});
let byHandNow = false;
const fitting = none({ screen: name => screen(name), hold: () => T(`the ${asked[0]} middle square on top, the ${asked[1]} one in front`), fresh: () => (byHandNow ? enter() : newPhotos()), words: { get en() { return handWords(); }, get he() { return handWords(); } } });
/** byHandAgain: the cube was entered by hand, its sides held any way round (issue 203): the way back to there. */
function which(cubes, hard, byHandAgain = null) {
  byHandNow = !!byHandAgain; document.documentElement.lang += '';      // the words of the question are written anew when the language is set (shared/none.js)
  const few = cubes.length < 5, all = cubes.map((c, i) => ({ c, hard: hard[i], note: {} })), photosAgain = byHandAgain || (() => screen('photos'));
  const ask = (left, n, back) => {
    if (left.length === 1) return check(left[0].c, left[0].hard, [], back, left[0].note, !!byHandAgain);
    const [top, front, turn] = ASK[n], looks = new Map();
    for (const o of left) { const c = turn ? o.c.copy().turn(turn) : o.c, k = CELLS.filter(id => few || 'UF'.includes(id[0])).map(id => c.colours[id]).join(''); looks.has(k) ? looks.get(k).of.push(o) : looks.set(k, { c, of: [o] }); }
    if (looks.size === 1) return ask(left, n + 1, back);
    asked = [NAMES[top], NAMES[front]]; screen('which'); $('whichHold').textContent = T(`${n ? 'Now hold' : 'Hold'} the cube with the ${NAMES[top]} middle square on top and the ${NAMES[front]} middle square in front. Which one is yours?`);
    const box = $('cubes'), across = looks.size < 5 ? 2 : looks.size > 9 ? 4 : 3; box.style.setProperty('--n', across); box.style.setProperty('--rows', Math.ceil(looks.size / across)); box.style.setProperty('--high', few ? 1.02 : 1.12);
    box.replaceChildren(...[...looks.values()].map(({ of }, i) => { const b = document.createElement('button'), e = document.createElement('canvas'); e.className = few ? 'cube' : ''; b.setAttribute('aria-label', T(`Cube ${i + 1}`)); b.append(e); b.onclick = () => ask(of, n + 1, () => ask(left, n, back)); return b; })); $('whichBack').onclick = back;
    const draw = () => [...looks.values()].forEach(({ c }, i) => { const d = new Drawing(box.children[i].firstChild, !few); if (!few) d.matters = (_, __, id) => 'UF'.includes(id[0]); d.show(c); }); draw(); if (fitting()) draw();
  };
  return () => ask(all, 0, photosAgain);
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
  const c = $('big'); c.width = p.img.w; c.height = p.img.h; net(c, p, true);
  let held = -1;
  const at = e => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) * c.width / r.width, (e.clientY - r.top) * c.height / r.height]; };
  c.onpointerdown = e => { const [x, y] = at(e), d = p.q.map(q => Math.hypot(q[0] - x, q[1] - y)); held = d.indexOf(Math.min(...d)); c.setPointerCapture(e.pointerId); };
  c.onpointermove = e => { if (held < 0) return; p.q[held] = at(e); p.moved = true; net(c, p, true); };
  c.onpointerup = c.onpointercancel = () => { held = -1; };
}
$('cornersOk').onclick = () => { if (open.moved) { const f = findFace(open.img, open.q); if (f.sure) open.q = f.q; } const same = open.sure && !open.moved; open.sure = true; open.moved = false; screen('photos'); same && onward ? onward() : look(); };
$('cornersBack').onclick = () => { Object.assign(open, open.was); screen('photos'); thumbs(); };      // the dots as they were (#231)
$('remove').onclick = () => { screen('photos'); away(open); };
$('no').onclick = () => { if (note) note.was = { cube, unsure, moved, fresh, saved }; again ? again() : screen('photos'); };

// ---- 2. Is this your cube? The reader can put a square right
const view = new Drawing($('checkCube'));
let entered = false, cube = null, picked = null, unsure = [], moved = [], fresh = false, saved = null;      // fresh: as the photos were read, no square changed yet; saved: the id of this cube in "My cubes", if it has a name there
let again = null, note = null;                                                   // the question before "Is this your cube?", when the photos fit more than one; what the reader put right, for "Go on" after "Back"
function check(c, hard = [], wrong = [], back = null, mine = null, hand = false) {                                       // held as at the start of the guiding; the squares that were hard to read go with it
  entered = hand; const moves = holding(c, startOf(c, lastWay())), now = new Cube(Object.fromEntries(CELLS.map(id => [id, id]))).turn(moves).colours;
  cube = c.copy().turn(moves); unsure = CELLS.filter(id => hard.includes(now[id])); moved = CELLS.filter(id => wrong.includes(now[id])); picked = null; fresh = true; nameHere(null); saved = named().find(k => start(k) === packed(held(cube)))?.id || null;
  again = back; note = mine; if (note?.was) { ({ cube, unsure, moved, fresh, saved } = note.was); if (!named().some(k => k.id === saved)) saved = null; }
  document.querySelector('#check .hold').textContent = hands(cube);
  screen('check'); address(checkAt()); checked();
}
const checkAt = () => 'check=' + packed(cube) + (entered ? '.hand' : '');
function checked() {
  const r = legal(cube.colours), marks = r.ok ? unsure : moved.length ? moved : r.squares, stickers = !r.ok && !r.unsolvable && !r.count;
  $('warn').textContent = T(stickers ? "The stickers with a pink frame seem to be in wrong places. Like this, the cube can't be solved. Is one of them different on your cube? Tap it." : r.ok ? (unsure.length ? 'The squares with a pink frame were hard to read. Compare them well.' : '') : `${r.why}${r.unsolvable ? '' : ' Compare, and tap the wrong squares.'}`) + (fresh && !r.ok ? ' ' + T('Are several squares different? The light may be the reason: take the photos again, all in the same light.') : '');
  $('yes').disabled = $('save').disabled = !r.ok;
  $('save').querySelector('svg').toggleAttribute('hidden', !saved); $('save').setAttribute('aria-label', T(saved ? 'Saved' : 'Save')); $('save').title = saved ? T('Change the name') : '';
  $('palette').hidden = !picked;
  $('palette').replaceChildren(...Object.keys(NAMES).map(k => { const b = document.createElement('button'); b.style.background = { Y: '#ffd800', W: '#fff', B: '#1f55d0', G: '#1d9b4e', R: '#c8202e', O: '#ff7f1f' }[k]; b.setAttribute('aria-label', T(NAMES[k])); b.setAttribute('aria-pressed', !!picked && cube.colours[picked] === k); b.onclick = () => { cube.colours[picked] = k; unsure = unsure.filter(id => id !== picked); moved = []; picked = null; fresh = false; address(checkAt()); if (entered) follow(); mended(); checked(); }; return b; }));
  if (!picked) fitCheck();      // while the colours are open the cube stays as it is, under the finger
  view.show(cube, picked ? [{ ids: [picked], colour: 'cyan' }] : marks.length ? [{ ids: marks, colour: 'orange' }] : []);
}
/** The whole page on a small phone too, with the buttons (issue 210): first a smaller cube, but never too small to compare; a long text gets smaller letters. */
function fitCheck() {
  const box = $('check'), over = () => document.documentElement.scrollHeight - innerHeight, wide = () => $('checkCube').clientWidth, room = w => { box.style.setProperty('--room', `${w}px`); view.size(); };
  box.classList.remove('long'); box.style.removeProperty('--room'); view.size(); const full = wide(), small = Math.min(full, 230);
  if (over() > 0) room(Math.max(small, Math.floor(full - over() / 1.02)));
  if (over() > 0) { box.classList.add('long'); room(full); if (over() > 0) room(Math.max(Math.min(full, 200), Math.floor(full - over() / 1.02))); }
}
$('checkCube').onclick = e => { const id = view.squareAt(e.offsetX, e.offsetY); picked = id && placeOf(id) ? id : null; checked(); };      // (a centre is never wrong: it names the face)
$('yes').onclick = () => { if (entered) write(HAND, {}); begin(held(cube), entered ? 'hand' : 'photos', null, false, saved); };
// "Save": in "My cubes" with a name, also when it is never started (Boaz, issue 51)
const asKept = () => ({ parts: [first(held(cube).colours, lastWay())], from: entered ? 'hand' : 'photos', at: 0, sound: voice.on, time: Date.now() });
/** A colour was put right after it was saved: the same cube, the same name. (One that was solved already on this phone stays as it is.) */
function mended() { const k = saved && named().find(x => x.id === saved); if (!k) return; if (k.at) saved = null; else if (legal(cube.colours).ok) setNamed(named().map(x => (x.id === saved ? { ...asKept(), id: saved, name: x.name } : x))); }
function nameHere(form) { const row = $('no').parentNode; if (row.nextElementSibling) row.nextElementSibling.remove(); row.hidden = !!form; if (form) { row.after(form); form.ready(); } }
$('save').onclick = () => {
  const old = named().find(k => k.id === saved), n = 1 + Math.max(0, ...named().map(k => +(/^(?:Cube|קובייה) (\d+)$/.exec(k.name) || [])[1] || 0)), back = () => { nameHere(null); checked(); $('save').focus(); };
  nameHere(nameForm(old ? old.name : T(`Cube ${n}`), name => {
    const k = old || recent().find(k => start(k) === packed(held(cube))) || { ...asKept(), id: Date.now().toString(36) }; saved = k.id; own.call(k, name);
    back();
  }, back));
};

// ---- or entered by hand, colour by colour (#190). What is there is kept until the guiding starts with it; it is in the address too, for a browser that keeps nothing.
const HAND = KEEP + '-hand', COLOURS = Object.fromEntries(Object.entries({ W: '#fff', Y: '#ffd800', B: '#1f55d0', G: '#1d9b4e', R: '#c8202e', O: '#ff7f1f' }).map(([k, v]) => [k, [v, NAMES[k]]]));
const heldAs = (c, side) => new Cube(c).turn(upTo(side)), handView = new Map();
const byhand = byHand({ section: $('hand'), colours: COLOURS, many: 9, sides: SIDES, given: CENTRES, check: sound, T, leave: () => screen('photos'),
  draw(el, c, side, wrong, turn) {      // small, without the hidden faces: each side is on the page anyway
    if (!handView.has(el)) handView.set(el, new Drawing(el, true)); const d = handView.get(el), on = Object.fromEntries(CELLS.map(id => [id, c[id] || 'grey'])), at = heldAs(on, side), marks = heldAs(Object.fromEntries(CELLS.map(id => [id, wrong.includes(id)])), side).colours, ids = CELLS.filter(id => marks[id] && 'UFR'.includes(id[0])), m = ids.length ? [{ ids, colour: 'orange' }] : [];
    d.stop(); if (turn) d.play(heldAs(on, side - 1), TURNS[side][0], []).then(done => done && d.show(at, m)); else d.show(at, m);
  },
  keep: k => { write(HAND, { ...k, time: Date.now() }); address('hand=' + CELLS.map(id => k.c[id] || '-').join('') + k.side); },
  done: c => { const all = canBe(c); if (all.length === 1) check(all[0], [], [], reenter, null, true); else which(all, all.map(() => []), enter)(); } });
const enter = () => { screen('hand'); byhand.open(read(HAND)); };
/** A square was put right at "Is this your cube?": the page by hand has it too, and one tap back takes it back. */
const follow = () => { const k = read(HAND) || {}, c = asNamed(cube).colours, was = Object.fromEntries(CELLS.filter(id => k.c && k.c[id] !== c[id]).map(id => [id, k.c[id] || null])), side = k.side ?? SIDES.length - 1; write(HAND, { c, side, turned: false, past: [...(k.past || []), ...(Object.keys(was).length ? [{ side, was }] : [])], time: Date.now() }); };
const reenter = () => { follow(); enter(); };
$('byHand').onclick = enter;

// ---- a scrambled cube, or a ready one, instead of photos
let mixed = null;
function scrambled(many) {
  const moves = [], axis = f => 'UDFBRL'.indexOf(f) >> 1;
  while (moves.length < many) { const f = 'UDFBRL'[Math.floor(Math.random() * 6)], n = moves.length; if (n && moves[n - 1][0] === f || n > 1 && axis(moves[n - 1][0]) === axis(f) && axis(moves[n - 2][0]) === axis(f)) continue; moves.push(f + ['', "'", '2'][Math.floor(Math.random() * 3)]); }
  return moves;
}
function mix() {
  const moves = scrambled(20); mixed = new Cube(SOLVED).turn('z2 ' + moves.join(' '));
  $('mixMoves').replaceChildren(...[0, 5, 10, 15].map(i => { const e = document.createElement('span'); e.textContent = moves.slice(i, i + 5).join(' '); return e; }));
  new Drawing($('mixCube')).show(mixed);
}
$('scramble').onclick = () => { screen('mix'); mix(); };
$('mixNew').onclick = mix;
$('mixGo').onclick = () => begin(held(mixed), 'scramble');
$('mixBack').onclick = $('bankBack').onclick = $('mineBack').onclick = () => screen('photos');
const pictures = (list, cubes) => [...list.querySelectorAll('canvas')].forEach((e, i) => new Drawing(e, true).show(cubes[i]));
let bank = null;
const loaded = async () => { await page; if (!rules) return false; try { bank = bank || await (await fetch('cubes.json')).json(); return true; } catch { say('The cubes could not be loaded. Check your connection and try again.'); return false; } };
$('choose').onclick = async () => {
  if (!await loaded()) return;
  screen('bank');
  const cubes = bank.map(ready);
  $('list').replaceChildren(...bank.map((c, i) => row(T(c.name), T(about(cubes[i], rules.beginner)), () => begin(cubes[i], 'bank'))));
  pictures($('list'), cubes);
};

// ---- 3. guiding
const drawing = new Drawing($('cube')), signsOf = (s, cube) => (s.done ? [] : signs(s.stage, cube)), voice = new Voice(line);
// The click of a turn (#274) is heard only while the voice is on (Boaz, 2027-01-01)
drawing.sound = { slide: ms => voice.on && click.slide(ms), click: quiet => voice.on && click.click(quiet), stop: () => click.stop() };
/** In a tap: the browser lets the voice and the click of a turn (#274) be heard from now on. */
const wake = () => { voice.unlock(); click.unlock(); };
drawing.signed = set.now.signs;
drawing.free = () => { const o = $('cubebox').getBoundingClientRect(); return [...['pace', 'movesBtn', 'after'].map($), lessons.box].filter(e => e && e.offsetWidth).map(e => e.getBoundingClientRect()).map(r => [r.left - o.left, r.top - o.top, r.right - o.left, r.bottom - o.top]); };
// The steps are made from parts (way.js).
let parts = [], from = 'photos', steps = [], at = 0, busy = false, moving = false, turned = 0, waits = null;      // turned: turns of this screen that the drawing has made; moving: it makes one now; waits: after a reload in the middle of a page: go on after so many turns
const wayNow = () => parts[parts.length - 1].way;
const build = () => { steps = made(parts, rules, from); bar.jumped = linkedAt = -1; };
let linkedAt = -1;                                                  // the page that a link opened: there the line says that it is an example (#219)
const lookOf = s => `${s.title} ${packed(s.after)}`;
/** A cube that was kept before 2026-12-25 has all squares by name. */
const lookNow = t => { try { const [title, c] = JSON.parse(t); return `${title} ${packed(new Cube(c))}`; } catch { return t; } };
// What is kept: the last cube, the last five without a name (another cube must not wipe one out: Boaz, issue 46), and the ones with a name: {time, list: [{id, name, parts, at, ...}]}.
// Some browsers keep nothing for a page: then at least until it is closed.
const SOUND = KEEP + '-sound', SPEED = KEEP + '-pace';
let mine = null;                                                    // the id of the cube that is being solved
const start = k => packed(new Cube(k.parts[0].colours)), own = store({ key: KEEP, start, old: [KEEP + '-photos'], copy: keepLasting }), { read, write, last: kept, named, setNamed, recent, way: lastWay } = own;      // -photos: before issue 46, the last cube from photos
let pace = read(SPEED)?.pace; if (!PACE.reader[pace]) pace = 'normal';
voice.on = (read(SOUND) || { on: kept()?.sound !== false }).on;      // (before 2026-12-25 it was kept with each cube)
/** A page of the Tutorial (lesson.js), not of a solve: nothing of it is kept. */
const inLesson = () => !!steps[at]?.lesson;
/** Where the reader is, for a reload: also how many turns of the page are made (#223). turn: only one turn more: quick, the lists follow with the next page. */
const keep = (turn = false) => { if (inLesson()) { if (!lessons.helping) address('learn=' + steps[at].id); return; } const k = { parts, from, at, turned, look: lookOf(steps[at]), sound: voice.on, id: mine }; if (turn) write(KEEP, { ...k, time: Date.now() }); else own.save(k); address('cube=' + short(k)); };
const short = k => [k.from, k.id || '', `${k.at}.${k.turned}`, sum(k.look), ...k.parts.map(p => [packed(new Cube(p.colours)), p.way, p.base || 'W', p.open ? p.open.stage + (p.open.intro ? '.' : '') : '', p.cut].join())].join(';');
const colours = t => { if (!/^[WYBRGO]{54}$/.test(t)) throw new Error('no cube'); return ready({ colours: t }).colours; };
function long(t) {
  try {
    const [source, id, at, look, ...l] = t.split(';'), parts = l.map(p => { const [c, way, base, stage, cut] = p.split(','), name = stage.replace('.', ''); if (!rules[way] || !/^[WYBRGO]$/.test(base) || stage && !STAGES[name]) throw new Error('no part'); return { colours: colours(c), way, base, open: stage ? { stage: name, intro: stage.endsWith('.') } : null, cut: +cut || 0 }; });
    const [page, turned] = at.split('.');
    return parts.length && legal(parts[0].colours).ok ? { parts, from: source, at: +page, turned: turned === undefined ? undefined : +turned, sum: look, sound: (kept() || { sound: true }).sound, id: id || null } : null;
  } catch { return null; }
}
/** The step where a kept cube goes on. The app may have changed since: then the step that looks the same. A solved one begins again. */
const stepOf = (steps, k) => { const all = steps.map(lookOf), look = k.look && lookNow(k.look), same = t => (look ? t === look : sum(t) === k.sum), i = all[k.at] && same(all[k.at]) ? k.at : Math.max(0, all.findIndex(same)); return steps[i].end ? 0 : i; };
/** So many turns of page i are made; null: an older version kept no number, or it is another page now. */
const doneOf = (i, k) => (Number.isInteger(k.turned) && k.turned >= 0 && i === k.at ? Math.min(k.turned, steps[i].turn.length) : null);

// ---- my cubes: the last five without a name, and those with a name, each where the reader left it
const nameOf = (k, last) => T(last ? 'Last cube' : { photos: 'The cube from your photos', hand: 'The cube you entered', scramble: 'The scrambled cube' }[k.from] || 'The cube you chose');
const { library, nameForm } = myCubes({ T, show: () => screen('library'), lasts: () => own.lasts || !!window.claude, ready: async () => { await page; return !!rules; },
  list: () => own.list(nameOf).map(c => { const { k } = c, steps = made(k.parts, rules, k.from), i = stepOf(steps, k), n = STAGES[steps[i].stage]; return { ...c, cube: steps[i].cube, line: n ? `Step ${n[0]} of 6: ${inColour(n[1], steps[i].base)}` : steps[k.at]?.end ? 'Solved. Tap to start again.' : 'From the start' }; }),
  draw: (l, cubes) => l.forEach((e, i) => new Drawing(e, true).show(cubes[i])), open: c => begin(null, c.k.from, c.k), call: (c, name) => own.call(c.k, name), remove: c => own.remove(c.k) });

/** last: a kept cube, to go on with. still: after a reload; the page may not play a sound before a tap. id: the cube has a name already. */
async function begin(cube, source, last = null, still = false, id = null) {
  if (still) addEventListener('click', () => wake(), { once: true, capture: true }); else wake();
  await page;
  if (!rules) return;
  from = source; parts = last ? last.parts : [first(cube.colours, lastWay())]; mine = last?.id || id || own.idFor({ parts }); build();      // the same cube again is not a second row
  at = last ? stepOf(steps, last) : 0;
  const p = last && wayNow() === 'advanced' && !steps[at].turn.length && steps[at].round !== steps[at - 1]?.round && anew(parts, steps, at); if (p) { parts = p; build(); }      // never in the middle of a case
  if (!still) opener.opened(); screen('guide');
  const done = last && doneOf(at, last);
  if (still) resume(done); else go(at, done || 0);
}
/** The page waits for Next. done: after so many of its turns, and Next makes the others; null: at its end. */
function resume(done, open) { halt(done, open); keep(); line('Press Next to go on.'); }
/** A link (link.js, #219). The reader's own cube stays in "My cubes". No such cube: the list; no such step: its first page. Here again with another link: that one. */
async function linked(hash = location.hash) {
  const taught = /^#learn=([\w.]+)$/.exec(hash); if (taught) { free.drop(); addEventListener('click', () => wake(), { once: true, capture: true }); return learn(taught[1]); }
  const a = linkOf(hash); if (!a) return; free.drop(); if (!$('guide').hidden) halt(); lessons.drop(); if (!await loaded()) return;
  const c = bank.find(c => c.id === a.ready); if (!c) return $('choose').click();
  addEventListener('click', () => wake(), { once: true, capture: true });
  from = 'bank'; parts = [first(ready(c).colours, a.way)]; mine = own.idFor({ parts }); own.linked(mine, a.way); build(); at = Math.max(0, pageOf(steps, a.step)); linkedAt = at; if (at) bar.jumped = at;
  opener.opened(); say(''); screen('guide'); go(at);
}
addEventListener('hashchange', () => linked());
// The Tutorial (#230): lesson.js says what is in it, ../../shared/tutorial.js is its page and the way out of a step and back (#267).
const LINES = { puzzle: 'The pieces and the colours', moves: "What R, U and R' mean", broken: 'Why that is normal in Step 6' }, TRIED = 'c06'; let pages = null;
/** A lesson, or one page of it. help: only this lesson, over the step that is there. */
async function learn(id, help = false) {
  if (!help && !$('guide').hidden) halt(); if (!await loaded()) return; pages ||= course(ready(bank.find(c => c.id === TRIED)).colours, rules.beginner); if (pageAt(pages, id) < 0) return screen('tutorial');
  if (!help) { lessons.drop(); opener.opened(); say(''); wake(); }
  parts = [{ way: lastWay(), cut: 0 }]; mine = null; steps = help ? alone(pages, id) : pages; at = pageAt(steps, id); bar.jumped = linkedAt = -1; screen('guide'); go(at);
}
const lessons = tutorial({ T, screen, home: () => screen('photos'), ready: () => loaded(), play: learn, follow: link => { wake(); linked(link); }, keep: () => { if (!$('guide').hidden) keep(); },
  rows: Object.entries(LESSONS).flatMap(([id, name]) => (id === 'steps' ? Object.values(STAGES).map(([n, title]) => ({ n, title })).filter((s, i, l) => !i || l[i - 1].n !== s.n).map(({ n, title }) => ({ id: n === 4 ? 'steps.4a' : 'steps.' + n, name: `Step ${n}`, line: title, tries: `#ready=${TRIED}&step=${n}` })) : [{ id, name, line: LINES[id] }])),
  hold: () => { const was = { parts, from, mine, steps, at, linkedAt, jumped: bar.jumped }, done = busy || waits !== null ? turned : null; halt(); return () => { halt(); ({ parts, from, mine, steps, at, linkedAt } = was); bar.jumped = was.jumped; screen('guide'); resume(done, done !== null); }; } });
$('learn').onclick = () => screen('tutorial');
/** The two ways, and the small line under the heading. */
function ways() {
  const s = steps[at], then = pending(parts, steps, at); document.querySelectorAll('[data-way]').forEach(b => b.setAttribute('aria-pressed', b.dataset.way === wayNow()));
  $('part').textContent = then ? T(`${then === 'advanced' ? 'Advanced' : 'Beginner'} starts after ${['cross', 'corners', 'middle'].includes(s.stage) ? 'this piece' : 'these moves'}.`) : at === linkedAt ? T('This is an example.') : at === bar.jumped ? T('Your cube must look like this now.') : [s.name, s.sum].filter(Boolean).map(T).join(' · ');
}
/** A row of the yellow cross: beside the cube stands a small one, as it is after these moves. Its room is kept in all of 4a, so the cube doesn't jump. */
const result = new Drawing($('afterCube'), true);
function after(s) {
  const box = $('after'), row = s.stage === 'up' && s.sequence?.length > 1; if (box.hidden !== (s.stage !== 'up')) { box.hidden = !box.hidden; drawing.sat = null; }
  box.style.visibility = row ? '' : 'hidden'; if (!row) return;
  result.matters = matters(s) || null; result.show(s.after);
}
function paint(s) {
  after(s);
  const taught = inLesson(); $('playBtn').hidden = taught; $('playBtn').title = T('Play with the cube'); $('guide').classList.toggle('taught', taught); $('lostBtn').hidden = $('again').hidden = taught; $('lesson').textContent = taught ? T(LESSONS[s.lesson]) : '';
  if (lessons.beside(lessons.helping ? [{ text: 'To your step', tap: lessons.leave }] : taught ? (s.lesson === 'puzzle' ? [{ text: 'Skip intro', tap: () => go(pageAt(steps, 'moves')) }] : []) : s.done ? [] : [s.stage === 'twist' ? { text: 'Looks broken?', tap: () => lessons.help('broken') } : { text: 'Read the moves', tap: () => lessons.help('moves') }])) drawing.sat = null;      // other buttons: another room for the cube. One at a time: with two the cube gets too small on a small phone
  const [n, title1, anchor] = STAGES[s.stage] || [], name = inColour(title1, s.base);
  $('where').textContent = taught ? T(`Page ${s.nr} of ${s.of}`) : n && !s.done ? T(`Step ${n} of 6: ${name}${s.count === null ? '' : ` · ${s.count} of 4 done`}`) : '';
  ways();
  const to = bar.ahead(), k = to && !taught && !to.s.done && STAGES[to.s.stage][0]; $('skip').disabled = !to;
  $('skip').title = T(taught ? 'Skip to the next lesson' : k ? `Skip to step ${k}` : 'Skip to the solved cube'); $('skip').setAttribute('aria-label', $('skip').title);
  title(s);
  const m = $('more'); m.replaceChildren();
  if (n && !s.done) { const a = document.createElement('a'); a.href = `../../guides/beginner-3x3/#${anchor}`; a.target = '_blank'; a.textContent = T(`Step ${n} in the guide`); m.append(a); }
  $('back').disabled = $('first').disabled = !at; $('back').title = T('Back'); $('first').title = T('Back to the start of the step. Twice: the previous step'); for (const b of ['back', 'first']) $(b).setAttribute('aria-label', $(b).title);
  speaker();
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
  if (!$('played').hidden) return;                                    // what is said there is no sentence of the page below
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
// The buttons under the drawing, Pause and >> too: ../../shared/bar.js
const bar = new Bar({ T, voice, now: () => ({ steps, at, busy, turned }), number: i => number(i), go: i => (waits !== null && i !== bar.jumped && [at, at + 1].includes(i) ? go(at, waits) : go(i)), next, runOn: () => runOn(), hurried: () => { leaving = false; quiet(); }, auto: { box: $('pace'), PACE } }), { auto } = bar;
movesList({ moves: MOVES, small: movePicture, bar, cube: () => steps[at].cube, keep: () => keep() });      // the button "Moves" (#257)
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
  if (i >= steps.length) return lessons.leave();                       // after the last page of a lesson: back to the step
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
  drawing.matters = matters(s) || null; drawing.arrows = []; drawing.signs = done ? [] : signsOf(s, s.cube);      // in the middle of a row there are none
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
    if (!(await placed)) return; drawing.arrows = []; drawing.signs = [];
    await bar.gate; if (!on()) return;
    moving = true; const played = await drawing.play(cube, [a.move], drawn); if (!on()) return; moving = false; if (!played) return;
    cube = cube.copy().turn(a.move); drawn = carried(drawn, a.move); turned = ++done; keep(true);
  }
  if (s.together) title(s);
  if (!(await placed)) return; drawing.arrows = [];
  drawing.signs = signsOf(s, cube); drawing.show(cube, s.marks);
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
function stands() { const s = steps[at]; drawing.signs = waits === null ? signsOf(s, s.after) : waits ? [] : signsOf(s, s.cube); if (waits === null) drawing.show(s.after, s.marks); else drawing.show(inside(s, waits), marksAt(at, waits)); }
function next() {
  if (waits !== null) return go(at, waits);
  if (at >= steps.length - 1 && !lessons.helping) return;
  if (!busy || leaving || turned >= steps[at].turn.length) return go(at + 1);
  bar.hurry(false); leaving = true; inHand = false; voice.stop(); bar.goOn(); bar.show(false);
}
/** The start of the next of the six steps, or the solved cube (Boaz, issue 29): {i, s}. Step 4 has two parts; it goes past both. */
const number = i => (steps[i].lesson ? Object.keys(LESSONS).indexOf(steps[i].lesson) + 1 : steps[i].done ? 7 : (STAGES[steps[i].stage] || [0])[0]);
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
  const { step, done, cube } = past[k], last = done ? steps[step].turn[done - 1] : null;
  screen('lost');
  $('lostHold').textContent = `${T('Hold it with')}${words.lang === 'en' ? ' ' : ''}${hands(cube)}.`;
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
$('lostPhotos').onclick = () => $('restart').click();
$('again').onclick = () => { halt(); parts = [first(parts[0].colours, wayNow())]; build(); go(0); $('where').textContent = T('Your cube must look like this, or press Home.'); };
$('restart').onclick = () => { halt(); lessons.drop(); newPhotos(); };

// ---- play with the cube (#279): play.js is the page. The pencil opens it on every page of the guiding, "Turn it" on the first screen. Back in the guiding the solution goes on from the played cube, at the first step that isn't solved
const PLAY = KEEP + '-play', same54 = (a, b) => packed(held(a)) === packed(held(b));      // in one and the same hold: the whole cube turned is no change
const free = freePlay({ n: 3, sets: [[...'UFRDBL'], [...'MESxyz']], names: [[...'LMR'], [...'DEU'], [...'BSF']], spec, quarters, PACE, sound: drawing.sound, turn: (c, moves) => c.copy().turn(moves), solved: c => c.solved(), pack: packed, unpack: t => ready({ colours: t }), scramble: () => scrambled(25).join(' '),
  keep: t => own.put(PLAY, t), kept: () => JSON.stringify(read(PLAY)), settled: () => { if (!$('guide').hidden) keep(); else if (!$('played').hidden) window.history.replaceState({ play: 'guide', own: false }, ''); },
  elsewhere: () => !!linkOf(location.hash) || location.hash.startsWith('#learn='),
  draw(el, cube, turning, view, unit) { const S = scene(); if (!S) return false; const { width: w, height: h } = el, g = el.getContext('2d'); S.start(w, h, unit / Math.sqrt(1.5), w / 2, h / 2); solid(S, id => cube.colours[id], [], turning, view); g.clearRect(0, 0, w, h); g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h); return true; } });
/** From the guiding. The page stops, and waits below as after "I'm lost"; a turn that is on its way is made. was: what was played before the page was loaded again. */
function pencil(was = null) {
  if (inLesson()) return; if (moving) { turned++; moving = false; }
  if (busy) resume(turned, true); else { go.run++; auto.end(); bar.show(true); }
  const s = steps[at], cube = waits === null ? s.after.copy() : inside(s, waits); if (was && packed(was.start) !== packed(cube)) return;      // the app has changed since: another page
  free.open({ kind: 'guide', from: was || { start: cube }, reload: !!was && reopened.own, back: playedBack });
}
$('playBtn').onclick = () => { wake(); pencil(); };
/** Back from it. Not changed: the same page. Changed: where does the solution go on, and is it the cube in the hand? The old solution stays until the reader says yes. */
let then = null;
function playedBack({ cube, start, done }) {
  if (same54(cube, start)) { if (!busy) stands(); return; }
  const parts1 = [first(held(cube).colours, wayNow())], next = made(parts1, rules, from), turn = next.findIndex(s => s.turn.some(m => !'xyz'.includes(m[0]))), to = turn < 0 ? -1 : next.findIndex(s => s.stage === next[turn].stage), n = to < 0 ? 'solved' : STAGES[next[to].stage][0], look = (to < 0 ? steps[steps.length - 1] : next[to]).cube;
  then = { parts: parts1, to, from: { start, done } }; screen('played'); $('playedWhat').textContent = T(SAY.played[n]); $('playedHold').textContent = `${T('Hold it with')}${words.lang === 'en' ? ' ' : ''}${hands(look)}.`;
  new Drawing($('playedCube')).show(look); if (voice.on) voice.say([SAY.played[n], SAY.alike]);
}
const leavePlayed = () => { voice.stop(); screen('guide'); };
$('playedYes').onclick = () => { wake(); leavePlayed(); if (then.to < 0) return go(steps.length - 1); parts = then.parts; build(); go(then.to); };
$('playedNo').onclick = () => { leavePlayed(); stands(); keep(); };
$('playedOn').onclick = () => { wake(); leavePlayed(); stands(); free.open({ kind: 'guide', from: then.from, back: playedBack }); };
/** From the first screen: the cube that was played last, with its Undo; Reset gives the solved one. */
function turnIt(reload = false) {
  const k = free.kept(), home = new Cube(SOLVED), c = k && k.done.reduce((c, m) => c.turn(m), k.start.copy());
  free.open({ kind: 'home', solve: true, reload, from: !k ? { start: home } : k.kind === 'home' ? { ...k, home } : { start: c, home }, back: ({ cube, how }) => { if (how === 'solve') page.then(() => begin(held(cube), 'bank')); } });
}
$('turnIt').hidden = !window.WebGL2RenderingContext; $('turnIt').onclick = () => { wake(); turnIt(); };
const opener = wayBack({ key: KEEP, screens: SCREENS, screen, halt, opens: { tutorial: () => screen('tutorial'), bank: () => $('choose').click(), library, mix: () => (mixed ? screen('mix') : false), check: () => { if (!cube) return false; screen('check'); address(checkAt()); if (entered) follow(); checked(); } } });      // "Back", beside it
const out = $('out').onclick; $('out').onclick = () => { if (lessons.helping) lessons.leave(); else if (inLesson()) { halt(); screen('tutorial'); } else out(); };      // from a lesson over a step: to the step; from another one: to the Tutorial
function newPhotos() { photos = []; look(); screen('photos'); }
document.onkeydown = e => { if ($('guide').hidden || free.on || e.target.closest('button,a')) return; const [on, off] = words.lang === 'he' ? ['ArrowLeft', 'ArrowRight'] : ['ArrowRight', 'ArrowLeft']; if (e.key === on) $('next').click(); if (e.key === off) $('back').click(); if (e.key === ' ') { e.preventDefault(); $('pause').click(); } };
addEventListener('resize', () => { if (!$('check').hidden) checked(); if (!$('guide').hidden && !busy) stands(); });

// the language: a button on the first screen, and one beside the speaker while guiding (the step is said again), for the page and its voice. For everyone since 2026-12-25 (Boaz)
const LANG = KEEP + '-lang';
function language(lang) { turnPage(lang); voice.load(lang === 'he' ? 'voice/he/index.json' : 'voice/index.json'); const other = lang === 'he' ? ['en', 'English', 'EN'] : ['he', 'עברית', 'עב']; for (const b of [$('lang'), $('lang2')]) [b.lang, b.title, b.textContent] = [other[0], other[1], b === $('lang') ? other[1] : other[2]]; $('lang2').setAttribute('aria-label', other[1]); say(noticed); thumbs(); $('problem').textContent = T(told); }
$('lang').onclick = $('lang2').onclick = () => { const lang = words.lang === 'he' ? 'en' : 'he'; try { localStorage.setItem(LANG, lang); } catch { /* not allowed here */ } language(lang); if (!$('guide').hidden) go(at, waits || 0); };
let spoken = 'en'; try { spoken = localStorage.getItem(LANG) || spoken; } catch { /* not allowed here */ }
language(spoken);

// Opened again: the first screen, with "My cubes". A reload, or an address with a cube: that cube, where it was.
const opened = location.hash, [what, given] = [location.hash.slice(1).split('=')[0], decodeURIComponent(location.hash).split('=')[1]];
screen('photos');
openLasting([...own.keys, SOUND, SPEED], (key, t) => { const old = read(key); let k = null; try { k = JSON.parse(t); } catch { return; } if (!k || old && (old.time || 0) >= (k.time || 0)) return; own.put(key, t); if (key === SOUND) { voice.turn(k.on); speaker(); } if (key === SPEED && PACE.reader[k.pace]) { pace = k.pace; quiet(); } if (!$('library').hidden && !document.querySelector('.naming')) library(); });
if (what === 'ready' || what === 'learn') linked(opened);
if (what === 'cube') page.then(() => { const k = rules && long(given); if (k) begin(null, k.from, k, true).then(() => { const was = reopened?.play === 'guide' && free.kept(); if (was?.kind === 'guide') pencil(was); }); });
if (!what && reopened?.play === 'home') turnIt(true);
if (what === 'check') try { const hand = given.endsWith('.hand'); check(new Cube(colours(given.slice(0, 54))), [], [], hand ? reenter : null, null, hand); } catch { /* not a cube */ }
if (what === 'hand') { const m = /^([WYBRGO-]{54})([0-5])$/.exec(given || ''); if (m && !read(HAND)?.c) write(HAND, { c: Object.fromEntries(CELLS.map((id, i) => [id, m[1][i]]).filter(([, k]) => k !== '-')), side: +m[2], turned: false }); enter(); }
