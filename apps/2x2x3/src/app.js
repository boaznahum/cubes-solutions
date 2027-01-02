// The page: photos, a scrambled or a ready cube -> check -> guiding. Everything runs in the browser.
import { KINDS, findFace, onto, readFace } from './photos.js';
import { assemble } from './assemble.js';
import { MANY, NAMES, legal } from './legal.js';
import { Drawing, carried } from './draw.js';
import { CELLS, Cube, SOLVED } from './cube.js';
import { readPage } from './page.js';
import { changed } from './recipe.js';
import { SAY, STAGES, history, matters as greyOf } from './guide.js';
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
import { MOVES, small } from './moves.js';
import { about, packed, ready } from './bank.js';
import { keepLasting, openLasting } from './lasting.js';
import { T, page as words, turnPage } from './words.js';
import { VERSION } from './version.js';
import { ABOUT, NOTES } from './notes.js';
import { menu } from '../../shared/menu.js';
import { none } from '../../shared/none.js';
import { byHand } from '../../shared/byhand.js';
import { address, myCubes, row, store, sum } from '../../shared/cubes.js';
import { added, called, tiles, toNamed } from '../../shared/photos.js';
import { SIDES, TURNS, check as sound, cubes as canBe, heldNow, WORDS as HAND_WORDS, upTo } from './hand.js';

const $ = id => document.getElementById(id), KEEP = '2x2x3', SCREENS = ['photos', 'library', 'bank', 'mix', 'hand', 'corners', 'which', 'none', 'check', 'lost', 'tutorial', 'guide'];
$('version').textContent = VERSION; const click = clicks(), set = settings(KEEP, { signs: true, sound: click }, name => { if (name !== 'signs') return; drawing.signed = set.now.signs; if (!$('guide').hidden) drawing.again(); });      // the gear in the menu (#272)
menu({ version: VERSION, notes: NOTES, ...ABOUT, settings: set, hold: (on, left) => bar.menu(on, left) });
top({ lost: $('lostBtn'), again: $('again'), back: $('out'), home: $('restart'), settings: set });      // icons at the top of the guiding, and the gear (#275)
const screen = name => { if (['photos', 'library'].includes(name)) address(''); SCREENS.forEach(s => { $(s).hidden = s !== name; }); $('tools').hidden = name !== 'guide'; $('lang').hidden = name !== 'photos'; $('name').hidden = !['photos', 'corners'].includes(name); document.querySelector('main').classList.toggle('guiding', ['guide', 'lost'].includes(name)); scrollTo(0, 0); };
let noticed = '', told = '';
const say = t => { noticed = t; $('notice').textContent = T(t); $('notice').hidden = !t; };
const pause = ms => new Promise(r => setTimeout(r, ms));

// ---- the guide's page: the only place the cases come from.
let rules = null;
const page = fetch('../../guides/2x2x3/index.html', { cache: 'no-cache' }).then(r => { if (!r.ok) throw new Error(r.status); return r.text(); }).then(html => {
  const p = readPage(html);
  rules = p.cases;
  if (changed(p.words).length) say('The guide has changed. This page may not follow it yet.');
}).catch(() => say('The guide could not be read. Check your connection and open the page again.'));

// ---- 1. photos
let photos = [], open = null;                                      // photo: {n, img, small, q, sure}. n: its number on the page; it keeps it, and a new photo takes the lowest one that is free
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
function thumbs() { tiles($('thumbs'), photos, coming, { T, net, open: corners, away, state: p => (!p.sure ? ['Tap: show the corners'] : p.again ? [p.again] : ['Found', true]) }); }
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
  const [w, h] = KINDS[p.kind], lines = [...Array.from({ length: w + 1 }, (_, i) => [[i / w, 0], [i / w, 1]]), ...Array.from({ length: h + 1 }, (_, i) => [[0, i / h], [1, i / h]])];
  for (const [a, b] of lines) { g.beginPath(); g.moveTo(...onto(p.q, ...a).map(v => v * k)); g.lineTo(...onto(p.q, ...b).map(v => v * k)); g.stroke(); }
  if (dots) for (const [x, y] of p.q) { g.beginPath(); g.arc(x * k, y * k, c.width / 28, 0, 7); g.fillStyle = 'rgba(0,224,138,.45)'; g.fill(); g.stroke(); }
}
/** A phone may empty every canvas while the page is in the background, and the camera sends it there at each photo (#196): the photos are put back from their points in the memory, and all that shows one is drawn again. */
function photosBack() {
  if (document.hidden) return;
  for (const p of new Set([...photos, open, cut])) if (p) p.small.getContext('2d').putImageData(new ImageData(p.img.data, p.img.w, p.img.h), 0, 0);
  [...$('thumbs').querySelectorAll('canvas')].forEach((c, i) => net(c, photos[i]));
  if (open && !$('corners').hidden) net($('big'), open, true);
  if (cut) for (const c of [$('whichPhoto'), ...document.querySelectorAll('.facePhoto')]) cutOut(cut, c);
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
  const lost = photos.filter(p => !p.sure); if (lost.length) { thumbs(); return tell(`Tap ${called(lost)} and show me the corners.`); }
  if (photos.length < 6) return tell(photos.length ? `${6 - photos.length} more to go.` : '');
  if (photos.length > 6) return tell('There are more than six photos. Remove the extra ones with the trash icon.');
  busyWith('Analyzing your cube…', 1, true); const since = performance.now(); await new Promise(r => requestAnimationFrame(() => setTimeout(r)));      // on the screen before the work begins, and long enough to read
  const r = assemble(photos.map(p => readFace(p.img, p))); await pause(Math.max(0, 600 - (performance.now() - since)));
  if (run !== look.run) return; busyWith(''); if ($('photos').hidden) return;
  if (r.error === 'twice') { r.photos.forEach(i => { photos[i].again = 'The same face?'; }); thumbs(); return tell(`${called(photos.filter(p => p.again), true)} seem to show the same face. Is it so? Then remove one and add the face that is missing. If not, take both again.`); }
  if (r.error === 'kinds') return tell(`Your photos show ${r.small} small face${r.small === 1 ? '' : 's'} and ${6 - r.small} side${r.small === 5 ? '' : 's'}. Your cube has 2 small faces and 4 sides. Look at the green lines: does a photo have the wrong number of squares? Tap it and put the dots on the corners of the whole face.`);
  if (r.error === 'moved') return tell("Some stickers seem to be in wrong places. Then this cube can't be solved until they are put right. Or was a layer turned between the photos, or was the light very different? Then take all six again, in the same light.");
  if (r.error) {
    photos.forEach((p, i) => { p.again = r.photos.includes(i) && 'Take it again'; }); thumbs(); const least = photos.filter(p => p.again);
    return tell(`The six photos don't fit together.${least.length ? ` ${called(least, true)} ${least.length > 1 ? 'fit least: remove them and take them again' : 'fits least: remove it and take it again'}.` : ''} Look that no lamp or window shines on the face, and that no layer was turned between the photos.`);
  }
  tell('');
  const only = {}; forth(r.cubes.length === 1 ? () => check(r.cubes[0], r.unsure, r.moved, null, only) : which(r.cubes, r.unsures, r.front)); onward();
}
/** The photos fit more than one cube: the reader chooses, the app never does (Boaz, issue 58). No face has a name here, so one of the reader's own photos says how to hold it: every cube here has that face in front, as it was taken.
 *  Up to four cubes: all of them, whole. More: first what the top can be, then the right side too, held the same all the time, until so few are left. */
const LOOKS = ['UF', 'UFR'];      // what is seen of a cube in the first and the second question
let byHandNow = false;
const fitting = none({ screen: name => screen(name), hold: () => T(byHandNow ? 'the side beside the question in front, just as you entered it' : 'the face of your photo in front, just as in the picture'), fresh: () => (byHandNow ? enter() : newPhotos()), words: { get en() { return byHandNow ? HAND_WORDS.en : {}; }, get he() { return byHandNow ? HAND_WORDS.he : {}; } } });
/** The face in a photo, cut out as it was taken. */
let cut = null;                                                    // the photo it is from
function cutOut(p, c = $('whichPhoto')) {
  cut = p; const g = c.getContext('2d'), small = p.side ? p.side.length === 4 : p.kind === 'small', wide = 200, high = small ? 200 : 300; c.width = wide; c.height = high; c.style.aspectRatio = `${wide} / ${high}`; if (p.side) {      // a side that was entered by hand: its squares, as they were entered
    g.fillStyle = '#15171a'; g.beginPath(); g.roundRect(0, 0, wide, high, 22); g.fill();
    p.side.forEach((k, i) => { g.fillStyle = COLOURS[k][0]; g.beginPath(); g.roundRect(8 + i % 2 * 95, 8 + (i >> 1) * 96, 88, 90, 12); g.fill(); }); return;
  }
  // a side that lies in the photo is turned upright here, as the cubes beside it stand
  const turned = p.kind === 'lies', q = p.q, mid = [0, 1].map(k => q.reduce((s, x) => s + x[k], 0) / 4), box = [0, 1].map(k => Math.max(...q.map(x => Math.abs(x[k] - mid[k])))), [w, h] = turned ? [box[1], box[0]] : box, k = Math.min(wide / w, high / h) / 2 / 1.08;
  g.fillStyle = '#15171a'; g.fillRect(0, 0, wide, high); g.translate(wide / 2, high / 2); if (turned) g.rotate(Math.PI / 2); g.scale(k, k); g.drawImage(p.small, -mid[0], -mid[1]);
}
// "None of these" speaks of the photo: so it is there too
$('whichNone').addEventListener('click', () => { const c = document.createElement('canvas'); c.className = 'facePhoto'; cutOut(cut, c); c.setAttribute('role', 'img'); c.setAttribute('aria-label', T(byHandNow ? 'The side as you entered it' : 'The face in your photo')); $('none').querySelector('h2').after(c); });
/** sides: the cube was entered by hand, its sides held any way round (#203): the way back is to there, and the side stands in place of the photo. */
function which(cubes, hard, front, sides = null) {
  byHandNow = !!sides; document.documentElement.lang += '';      // the words of the question are written anew when the language is set (shared/none.js)
  const all = cubes.map((c, i) => ({ c, hard: hard[i], note: {} })), photosAgain = sides ? enter : () => screen('photos');
  const ask = (left, n, back) => {
    if (left.length === 1) return check(left[0].c, left[0].hard, [], back, left[0].note, !!sides);
    const few = left.length < 5 || n >= LOOKS.length, seen = few ? 'UFRLBD' : LOOKS[n], looks = new Map();
    for (const o of left) { const k = CELLS.filter(id => seen.includes(id[0])).map(id => o.c.colours[id]).join(''); looks.has(k) ? looks.get(k).of.push(o) : looks.set(k, { c: o.c, of: [o] }); }
    if (looks.size === 1) return ask(left, n + 1, back);
    screen('which'); cutOut(sides ? { side: sides[front.photo] } : photos[front.photo]); $('whichPhoto').setAttribute('aria-label', T(sides ? 'The side as you entered it' : 'The face in your photo')); $('whichHold').textContent = T(n ? 'Hold it as before, with this face in front. Which one is yours?' : sides ? 'Hold the cube with this side in front, just as you entered it. Which one is yours?' : 'Hold the cube with this face in front, just as in this picture. Which one is yours?') + (front.clear === 'yes' ? '' : ' ' + T(front.clear === 'half' ? 'This face looks the same when you turn it. If none fits, turn the cube half round.' : sides ? 'You can hold this side in more than one way. If none fits, turn the cube until it looks like this again.' : 'You can hold this face in more than one way. If none fits, turn the cube until it looks like the picture again.'));
    const box = $('cubes'), across = looks.size < 5 ? 2 : looks.size > 9 ? 4 : 3; box.style.setProperty('--n', across); box.style.setProperty('--rows', Math.ceil(looks.size / across)); box.style.setProperty('--high', few ? 1.13 : 1.34);
    box.replaceChildren(...[...looks.values()].map(({ of }, i) => { const b = document.createElement('button'), e = document.createElement('canvas'); e.className = few ? 'cube' : ''; b.setAttribute('aria-label', T(`Cube ${i + 1}`)); b.append(e); b.onclick = () => ask(of, n + 1, () => ask(left, n, back)); return b; })); $('whichBack').onclick = back;
    const draw = () => [...looks.values()].forEach(({ c }, i) => { const d = new Drawing(box.children[i].firstChild, !few); if (!few) d.matters = (_, __, id) => seen.includes(id[0]); d.show(c); }); draw(); if (fitting()) draw();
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
  open = p; p.was = { q: p.q.map(q => [...q]), kind: p.kind, moved: p.moved }; screen('corners'); $('corners').querySelector('h2').textContent = T(`Photo ${p.n}: Put the four dots on the corners of the face`);
  const c = $('big'); c.width = p.img.w; c.height = p.img.h; net(c, p, true);
  let held = -1;
  const at = e => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) * c.width / r.width, (e.clientY - r.top) * c.height / r.height]; };
  c.onpointerdown = e => { const [x, y] = at(e), d = p.q.map(q => Math.hypot(q[0] - x, q[1] - y)); held = d.indexOf(Math.min(...d)); c.setPointerCapture(e.pointerId); };
  c.onpointermove = e => { if (held < 0) return; p.q[held] = at(e); p.moved = true; net(c, p, true); };
  c.onpointerup = c.onpointercancel = () => { if (held >= 0) { p.kind = findFace(p.img, p.q).kind; net(c, p, true); } held = -1; };      // two by two, or two by three: the lines show what the app takes it for
}
$('cornersOk').onclick = () => { if (open.moved) { const f = findFace(open.img, open.q); open.kind = f.kind; if (f.sure) open.q = f.q; } const same = open.sure && !open.moved; open.sure = true; open.moved = false; screen('photos'); same && onward ? onward() : look(); };
$('cornersBack').onclick = () => { Object.assign(open, open.was); screen('photos'); thumbs(); };      // the dots as they were (#231)
$('remove').onclick = () => { screen('photos'); away(open); };
$('no').onclick = () => { if (note) note.was = { cube, unsure, moved, fresh, saved }; again ? again() : screen('photos'); };

// ---- 2. Is this your cube? The reader can put a square right
const view = new Drawing($('checkCube'));
let entered = false, cube = null, picked = null, unsure = [], moved = [], fresh = false, saved = null;      // fresh: as the photos were read, no square changed yet; saved: the id of this cube in "My cubes", if it has a name there
let again = null, note = null;                                                   // the question before "Is this your cube?", when the photos fit more than one; what the reader put right, for "Go on" after "Back"
function check(c, hard = [], wrong = [], back = null, mine = null, hand = false) {                                       // held as at the start of the guiding; the squares that were hard to read go with it
  entered = hand; cube = c.copy(); unsure = [...hard]; moved = [...wrong]; picked = null; fresh = true; nameHere(null); saved = named().find(k => start(k) === packed(cube))?.id || null;
  again = back; note = mine; if (note?.was) { ({ cube, unsure, moved, fresh, saved } = note.was); if (!named().some(k => k.id === saved)) saved = null; }
  $('check').style.removeProperty('--pic'); screen('check'); address(checkAt()); if (entered) follow(); checked();
}
const checkAt = () => 'check=' + packed(cube) + (entered ? '.hand' + heldFor : '');
function checked() {
  const r = legal(cube.colours), marks = r.ok ? unsure : moved.length ? moved : r.squares, stickers = !r.ok && !r.unsolvable && !r.count;
  $('warn').textContent = T(stickers ? "The stickers with a pink frame seem to be in wrong places. Like this, the cube can't be solved. Is one of them different on your cube? Tap it." : r.ok ? (unsure.length ? 'The squares with a pink frame were hard to read. Compare them well.' : '') : `${r.why}${r.unsolvable ? '' : ' Compare, and tap the wrong squares.'}`) + (fresh && !r.ok ? ' ' + T('Are several squares different? The light may be the reason: take the photos again, all in the same light.') : '');
  $('check').classList.toggle('long', !!r.unsolvable);      // much to read
  $('yes').disabled = $('save').disabled = !r.ok;
  $('save').querySelector('svg').toggleAttribute('hidden', !saved); $('save').setAttribute('aria-label', T(saved ? 'Saved' : 'Save')); $('save').title = saved ? T('Change the name') : '';
  $('palette').hidden = !picked;
  $('palette').replaceChildren(...Object.keys(NAMES).map(k => { const b = document.createElement('button'); b.style.background = { Y: '#ffd800', W: '#fff', B: '#1f55d0', G: '#1d9b4e', R: '#c8202e', O: '#ff7f1f' }[k]; b.setAttribute('aria-label', T(NAMES[k])); b.setAttribute('aria-pressed', !!picked && cube.colours[picked] === k); b.onclick = () => { cube.colours[picked] = k; unsure = unsure.filter(id => id !== picked); moved = []; picked = null; fresh = false; address(checkAt()); if (entered) follow(); mended(); checked(); }; return b; }));
  if (!picked) room();
  view.show(cube, picked ? [{ ids: [picked], colour: 'cyan' }] : marks.length ? [{ ids: marks, colour: 'orange' }] : []);
}
/** The page is longer than a small phone: the cube gets smaller until all is on one screen (#210). Not while a colour is chosen, and never larger again on this page: the cube must not move under the finger. */
function room() {
  const el = $('checkCube'), over = () => document.documentElement.scrollHeight - innerHeight;
  for (let k = 0; k < 4 && over() > 0; k++) { const { width, height } = el.getBoundingClientRect(); if (width <= 170) return; $('check').style.setProperty('--pic', Math.max(170, Math.floor(width - over() * width / height)) + 'px'); }
}
$('checkCube').onclick = e => { const id = view.squareAt(e.offsetX, e.offsetY); picked = id || null; checked(); };
$('yes').onclick = () => { if (entered) write(HAND, {}); begin(cube, entered ? 'hand' : 'photos', null, false, saved); };
// "Save": in "My cubes" with a name, also when it is never started (Boaz, issue 51)
const asKept = () => ({ parts: [first(cube.colours, lastWay())], from: entered ? 'hand' : 'photos', at: 0, sound: heard, time: Date.now() });
/** A colour was put right after it was saved: the same cube, the same name. (One that was solved already on this phone stays as it is.) */
function mended() { const k = saved && named().find(x => x.id === saved); if (!k) return; if (k.at) saved = null; else if (legal(cube.colours).ok) setNamed(named().map(x => (x.id === saved ? { ...asKept(), id: saved, name: x.name } : x))); }
function nameHere(form) { const row = $('no').parentNode; if (row.nextElementSibling) row.nextElementSibling.remove(); row.hidden = !!form; if (form) { row.after(form); form.ready(); } }
$('save').onclick = () => {
  const old = named().find(k => k.id === saved), n = 1 + Math.max(0, ...named().map(k => +(/^(?:Cube|קובייה) (\d+)$/.exec(k.name) || [])[1] || 0)), back = () => { nameHere(null); checked(); $('save').focus(); };
  nameHere(nameForm(old ? old.name : T(`Cube ${n}`), name => {
    const k = old || recent().find(k => start(k) === packed(cube)) || { ...asKept(), id: Date.now().toString(36) }; saved = k.id; own.call(k, name);
    back();
  }, back));
};

// ---- or entered by hand, colour by colour (#189). What is there is kept until the guiding starts with it; it is in the address too, for a browser that keeps nothing.
const HAND = KEEP + '-hand', COLOURS = Object.fromEntries(Object.entries({ W: '#fff', Y: '#ffd800', B: '#1f55d0', G: '#1d9b4e', R: '#c8202e', O: '#ff7f1f' }).map(([k, v]) => [k, [v, NAMES[k]]]));
const heldAs = (c, side) => new Cube(c).turn(upTo(side)), handView = new Map();
const byhand = byHand({ section: $('hand'), colours: COLOURS, many: MANY, sides: SIDES, check: sound, T, leave: () => screen('photos'),
  draw(el, c, side, wrong, turn) {      // small, without the hidden faces: each side is on the page anyway
    if (!handView.has(el)) handView.set(el, new Drawing(el, true)); const d = handView.get(el), on = Object.fromEntries(CELLS.map(id => [id, c[id] || 'grey'])), at = heldAs(on, side), marks = heldAs(Object.fromEntries(CELLS.map(id => [id, wrong.includes(id)])), side).colours, ids = CELLS.filter(id => marks[id] && 'UFR'.includes(id[0])), m = ids.length ? [{ ids, colour: 'orange' }] : [];
    d.stop(); if (turn) d.play(heldAs(on, side - 1), TURNS[side][0], []).then(done => done && d.show(at, m)); else d.show(at, m);
  },
  keep: k => { write(HAND, { ...k, time: Date.now() }); address('hand=' + CELLS.map(id => k.c[id] || '-').join('') + k.side); },
  done: (c, side) => {
    const { cubes: all, front } = canBe(c); if (all.length === 1) { heldFor = side; return check(heldNow(c, side), [], [], enter, null, true); }
    heldFor = front.photo; which(all, all.map(() => []), front, SIDES.map(s => s.cells.map(([id]) => c[id])))();
  } });
/** A colour put right on "Is this your cube?" is put right in what was entered too, and sides that were held some other way round are turned there: "Back" shows it, and "Undo" there takes it back. heldFor: the side for which the cube is held on that page. */
let heldFor = 0;
function follow() {
  const from = heldAs(Object.fromEntries(CELLS.map(id => [id, id])), heldFor).colours, c = Object.fromEntries(CELLS.map(id => [from[id], cube.colours[id]])), old = read(HAND), other = CELLS.filter(id => old?.c?.[id] !== c[id]); if (!other.length) return;
  const past = old?.c ? [...(Array.isArray(old.past) ? old.past : []), { side: SIDES.findIndex(s => s.cells.some(([id]) => id === other[0])), was: Object.fromEntries(other.map(id => [id, old.c[id] || null])) }] : [];
  write(HAND, { c, side: heldFor, turned: false, past, time: Date.now() });
}
const enter = () => { screen('hand'); byhand.open(read(HAND)); };
$('byHand').onclick = enter;

// ---- a scrambled cube, or a ready one, instead of photos
let mixed = null;
function mix() {
  const moves = [], one = l => l[Math.floor(Math.random() * l.length)], layer = f => 'UDE'.includes(f);      // layers and sides by turns, so that no turn takes another one back; never three layers in a row
  while (moves.length < 12) { const k = moves.length, was = moves.slice(-2).map(m => m[0]), f = one(k && was.every(layer) && k > 1 ? ['R', 'F'] : ['U', 'D', 'E', 'R', 'F']); if (was[was.length - 1] === f || was.length > 1 && !layer(f) && !layer(was[1]) && was[0] === f) continue; moves.push(f + (layer(f) ? one(['', "'", '2']) : '2')); }
  mixed = new Cube(SOLVED).turn('z2 ' + moves.join(' '));
  $('mixMoves').replaceChildren(...[0, 4, 8].map(i => { const e = document.createElement('span'); e.textContent = moves.slice(i, i + 4).join(' '); return e; }));
  new Drawing($('mixCube')).show(mixed);
}
$('scramble').onclick = () => { screen('mix'); mix(); };
$('mixNew').onclick = mix;
$('mixGo').onclick = () => begin(mixed, 'scramble');
$('mixBack').onclick = $('bankBack').onclick = $('mineBack').onclick = () => screen('photos');
const pictures = (list, cubes) => [...list.querySelectorAll('canvas')].forEach((e, i) => new Drawing(e, true).show(cubes[i]));
let bank = null;
const loaded = async () => { await page; if (!rules) return false; try { bank = bank || await (await fetch('cubes.json')).json(); return true; } catch { say('The cubes could not be loaded. Check your connection and try again.'); return false; } };
$('choose').onclick = async () => {
  if (!await loaded()) return;
  screen('bank');
  const cubes = bank.map(ready);
  $('list').replaceChildren(...bank.map((c, i) => row(T(c.name), T(about(cubes[i], rules, lastWay())), () => begin(cubes[i], 'bank'))));
  pictures($('list'), cubes);
};

// ---- 3. guiding
const drawing = new Drawing($('cube')), voice = new Voice(line);
/** There are no recorded clips yet (#308): the sentences are to read, and the speaker is for the click of a turn. With the clips: true, and the button is for both. */
const SPEAKS = false; let heard = true;
// The click of a turn (#274) is heard only while the voice is on (Boaz, 2027-01-01)
drawing.sound = { slide: ms => heard && click.slide(ms), click: quiet => heard && click.click(quiet), stop: () => click.stop() };
/** In a tap: the browser lets the voice and the click of a turn be heard from now on. */
const wake = () => { voice.unlock(); click.unlock(); };
drawing.signed = set.now.signs;
/** The boxes of the buttons on the picture: the cube leaves them free (view.js, #258). */
drawing.free = () => { const o = $('cubebox').getBoundingClientRect(); return [...['pace', 'movesBtn'].map($), lessons.box].filter(e => e && e.offsetWidth).map(e => e.getBoundingClientRect()).map(r => [r.left - o.left, r.top - o.top, r.right - o.left, r.bottom - o.top]); };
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
/** The speaker: the click of a turn, and the voice, if there is one. */
function sounds(on, now = false) { heard = on; if (now) voice.turn(SPEAKS && on); else voice.on = SPEAKS && on; }
sounds((read(SOUND) || { on: true }).on);
/** A page of the Tutorial (lesson.js), not of a solve: nothing of it is kept. */
const inLesson = () => !!steps[at]?.lesson, matters = s => (s.lesson ? s.grey : greyOf(s));
/** turn: only one more turn is made, so the lists stay as they are */
const keep = (turn = false) => { if (inLesson()) { if (!lessons.helping) address('learn=' + steps[at].id); return; } const k = { parts, from, at, turned, look: lookOf(steps[at]), sound: heard, id: mine }; if (turn) write(KEEP, { ...k, time: Date.now() }); else own.save(k); address('cube=' + short(k)); };
const short = k => [k.from, k.id || '', `${k.at}.${k.turned}`, sum(k.look), ...k.parts.map(p => [packed(new Cube(p.colours)), p.way, p.open ? p.open.stage + (p.open.intro ? '.' : '') : '', p.cut].join())].join(';');
const colours = t => { if (!/^[WYBRGO]{32}$/.test(t)) throw new Error('no cube'); return ready({ colours: t }).colours; };
function long(t) {
  try {
    const [source, id, at, look, ...l] = t.split(';'), parts = l.map(p => { const [c, way, stage, cut] = p.split(','), [, name, intro] = /^([a-z]*)(\.?)$/.exec(stage) || []; if (!['beginner', 'advanced'].includes(way) || name === undefined || name && !STAGES[name]) throw new Error('no part'); return { colours: colours(c), way, open: name ? { stage: name, intro: !!intro } : null, cut: +cut || 0 }; });
    const [page, turned] = at.split('.');
    return parts.length && legal(parts[0].colours).ok ? { parts, from: source, at: +page, turned: turned === undefined ? undefined : +turned, sum: look, sound: (kept() || { sound: true }).sound, id: id || null } : null;
  } catch { return null; }
}
/** The step where a kept cube goes on. The app may have changed since: then the step that looks the same. A solved one begins again. */
const stepOf = (steps, k) => { const all = steps.map(lookOf), look = k.look, same = t => (look ? t === look : sum(t) === k.sum), i = all[k.at] && same(all[k.at]) ? k.at : Math.max(0, all.findIndex(same)); return steps[i].end ? 0 : i; };
/** How many turns of page i a kept cube has made; null: all, or an older version kept it. */
const doneOf = (i, k) => (Number.isInteger(k.turned) && k.turned >= 0 && i === k.at ? Math.min(k.turned, steps[i].turn.length) : null);

// ---- my cubes: the last five without a name, and those with a name, each where the reader left it
const nameOf = (k, last) => T(last ? 'Last cube' : { photos: 'The cube from your photos', hand: 'The cube you entered', scramble: 'The scrambled cube' }[k.from] || 'The cube you chose');
const { library, nameForm } = myCubes({ T, show: () => screen('library'), lasts: () => own.lasts || !!window.claude, ready: async () => { await page; return !!rules; },
  list: () => own.list(nameOf).map(c => { const { k } = c, steps = made(k.parts, rules, k.from), i = stepOf(steps, k), n = STAGES[steps[i].stage]; return { ...c, cube: steps[i].cube, line: n ? `Step ${n[0]} of 3: ${n[1]}` : steps[k.at]?.end ? 'Solved. Tap to start again.' : 'From the start' }; }),
  draw: (l, cubes) => l.forEach((e, i) => new Drawing(e, true).show(cubes[i])), open: c => begin(null, c.k.from, c.k), call: (c, name) => own.call(c.k, name), remove: c => own.remove(c.k) });

/** last: a kept cube, to go on with. still: after a reload; the page may not play a sound before a tap. id: the cube has a name already. */
async function begin(cube, source, last = null, still = false, id = null) {
  if (still) addEventListener('click', () => wake(), { once: true, capture: true }); else wake();
  await page;
  if (!rules) return;
  const anew = !last && source !== 'bank' && lastWay() === 'beginner' && !cube.solved();      // a new cube begins with the introduction (#230); Advanced, a ready cube and a kept one don't
  from = source; parts = last ? last.parts : [first(cube.colours, lastWay())]; mine = last?.id || id || own.idFor({ parts }); build();      // the same cube again is not a second row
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
  from = 'bank'; parts = [first(ready(c).colours, a.way)]; mine = own.idFor({ parts }); own.linked(mine, a.way); build(); at = Math.max(0, pageOf(steps, a.step)); linkedAt = at; if (at) bar.jumped = at;
  opener.opened(); say(''); screen('guide'); go(at);
}
addEventListener('hashchange', () => linked());
// The Tutorial (#230): lesson.js says what is in it, ../../shared/tutorial.js is its page and the way out of a step and back (#267).
const LINES = { puzzle: 'The pieces and the colours', moves: "What U, R2 and U' mean", pairs: 'How you see it in Step 2', fit: 'How you see it in Step 3', broken: 'Why that is normal in Step 3' }, taught = async () => { await page; return !!rules; }; let pages = null, introduced = false;      // introduced: the lesson over the step is the introduction of a new cube
/** A lesson, or one page of it. help: only this lesson, over the step that is there. */
async function learn(id, help = false) {
  if (!help && !$('guide').hidden) halt(); if (!await taught()) return; pages ||= course(ready(TRIED).colours, rules); if (pageAt(pages, id) < 0) return screen('tutorial');
  if (!help) { introduced = false; lessons.drop(); opener.opened(); say(''); wake(); }
  parts = [{ way: lastWay(), cut: 0 }]; mine = null; steps = help ? alone(pages, id) : pages; at = pageAt(steps, id); bar.jumped = linkedAt = -1; screen('guide'); go(at);
}
const lessons = tutorial({ T, screen, home: () => screen('photos'), ready: taught, play: learn, follow: link => { wake(); linked(link); }, keep: () => { if (!$('guide').hidden) keep(); },
  rows: Object.entries(LESSONS).flatMap(([id, name]) => (id === 'steps' ? ['white', 'first', 'middle'].map(k => STAGES[k]).map(([n, title]) => ({ id: 'steps.' + n, name: `Step ${n}`, line: title, tries: `#ready=${TRIED.id}&step=${n}` })) : [{ id, name, line: LINES[id] }])),
  hold: () => { const was = { parts, from, mine, steps, at, linkedAt, jumped: bar.jumped }, done = busy || waits !== null ? turned : null; halt(done); return () => { const begins = introduced; introduced = false; halt(); ({ parts, from, mine, steps, at, linkedAt } = was); bar.jumped = was.jumped; screen('guide'); if (begins) go(at); else resume(done, done !== null); }; } });
$('learn').onclick = () => screen('tutorial');
/** The button beside the cube: one at a time, with two the cube gets too small on a small phone. */
function helps(s) {
  const to = (text, lesson) => [{ text, tap: () => lessons.help(lesson) }];
  if (lessons.helping) return [{ text: introduced ? 'Skip intro' : 'To your step', tap: lessons.leave }];
  if (s.lesson) return s.lesson === 'puzzle' ? [{ text: 'Skip intro', tap: () => go(pageAt(steps, 'moves')) }] : [];
  return s.done ? [] : s.stage === 'middle' ? (s.sequence?.length > 3 ? to('Looks broken?', 'broken') : to('Does it fit?', 'fit')) : ['first', 'last'].includes(s.stage) ? to('What is a pair?', 'pairs') : to('Read the moves', 'moves');
}
/** The two ways, and the small line under the heading. */
function ways() {
  const s = steps[at], then = pending(parts, steps, at); document.querySelectorAll('[data-way]').forEach(b => b.setAttribute('aria-pressed', b.dataset.way === wayNow()));
  $('part').textContent = then ? T(`${then === 'advanced' ? 'Advanced' : 'Beginner'} starts after these moves.`) : at === linkedAt ? T('This is an example.') : at === bar.jumped ? T('Your cube must look like this now.') : [s.name, s.sum].filter(Boolean).map(T).join(' · ');
}
function paint(s) {
  const [n, name, anchor] = STAGES[s.stage] || [], taught = inLesson();
  $('guide').classList.toggle('taught', taught); $('lostBtn').hidden = $('again').hidden = taught; $('lesson').textContent = taught ? T(LESSONS[s.lesson]) : ''; if (lessons.beside(helps(s))) drawing.sat = null;      // other buttons: another room for the cube
  $('where').textContent = taught ? T(`Page ${s.nr} of ${s.of}`) : n && !s.done ? T(`Step ${n} of 3: ${name}${s.count === null ? '' : ` · ${s.count} of 4`}`) : '';
  ways();
  const to = bar.ahead(), k = to && !taught && !to.s.done && STAGES[to.s.stage][0]; $('skip').disabled = !to;
  $('skip').title = T(taught ? 'Skip to the next lesson' : k ? `Skip to step ${k}` : 'Skip to the solved cube'); $('skip').setAttribute('aria-label', $('skip').title);
  title(s);
  const m = $('more'); m.replaceChildren();
  if (n && !s.done) { const a = document.createElement('a'); a.href = `../../guides/2x2x3/#${anchor}`; a.target = '_blank'; a.textContent = T(`Step ${n} in the guide`); m.append(a); }
  $('back').disabled = $('first').disabled = !at; $('back').title = T('Back'); $('first').title = T('Back to the start of the step. Twice: the previous step'); for (const b of ['back', 'first']) $(b).setAttribute('aria-label', $(b).title);
  speaker();
}
/** The heading; for moves the whole row, with the one that is played now in colour. */
function title(s, now = s.at) {
  const h = $('title'); h.className = s.big ? 'big' : ''; h.replaceChildren();
  h.style.fontSize = s.big ? `${Math.max(1, Math.min(2.2, 30 / s.sequence.join(' ').length))}rem` : '';      // the moves stay in one row
  h.dir = s.sequence ? 'ltr' : '';                                    // moves go from left to right, also in Hebrew
  if (!s.sequence) { h.textContent = T(s.title); return; }
  s.sequence.forEach((m, i) => { const e = document.createElement('span'); e.textContent = m; e.className = i === now ? 'now' : 'seq'; h.append(e, ' '); });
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
  const from = box.scrollTop, to = rolledTo(), over = drawing.clock(PACE.roll); scrolledBack = false;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { box.scrollTop = to; return; }
  const move = () => { if (mine !== roll.run) return; const f = over(); box.scrollTop = from + (to - from) * f * (2 - f); if (f < 1) requestAnimationFrame(move); }; move();
}
roll.run = 0;
// The phone is turned: the letters and the lines have another size, so the last sentence gets its place at once. Not when the reader scrolled back.
let scrolledBack = false; $('rolled').addEventListener('scroll', () => { if (inHand) scrolledBack = $('rolled').scrollTop < rolledTo() - 4; }, { passive: true });
function rolledAgain() { if (voice.on || scrolledBack) return; roll.run++; $('rolled').scrollTop = rolledTo(); }
const hand = on => { if (voice.on) return; clearTimeout(letGo); inHand = true; roll.run++; if (!on) letGo = setTimeout(() => { inHand = false; if (busy && !bar.paused) roll(); }, PACE.letGo); };
for (const [event, on] of [['touchstart', true], ['touchend', false], ['touchcancel', false], ['wheel', false]]) $('rolled').addEventListener(event, () => hand(on), { passive: true });
// How fast it goes, with the voice and without it (#212): the reader's choice, one button for the voice, the text, the pauses and the turns. It is kept for the next visit.
const tempo = () => PACE.reader[pace];
voice.speed = tempo; voice.held = () => inHand; voice.time = t => timeFor(T(t));
/** What the page looks like with and without the voice. */
function quiet() { drawing.rate = bar.rush ? PACE.fast : tempo(); $('rolled').classList.toggle('off', !voice.on); speed.show(pace); Speed.spoken(voice.audio, PACE.spoken[pace]); if (voice.on) { inHand = false; $('rolled').scrollTop = 0; } }
// The buttons under the drawing, Pause and >> too: ../../shared/bar.js
const bar = new Bar({ T, voice, now: () => ({ steps, at, busy, turned }), number: i => number(i), go: i => (waits !== null && i !== bar.jumped && [at, at + 1].includes(i) ? go(at, waits) : go(i)), next, runOn: () => runOn(), hurried: () => { leaving = false; quiet(); }, auto: { box: $('pace'), PACE } }), { auto } = bar;
// Next while the page still runs: the turns that are still to come are played, without the sentences, then the next page begins. A second tap, also while the cube turns, goes straight to the next move, or to the next page after the last one (issues 157, 158; Boaz, 2026-12-27).
let leaving = false;
// Fast forward: a tap on >>, at any moment, stops the voice and runs at three times the speed, over as many pages as it takes, to the start of the next sub-step (way.js).
// There the page begins as always. Next and >> are two buttons, each always in its own place (Boaz, issue 83).
const runOn = () => waits !== null ? go(at, waits, true) : go(at + 1, 0, !starts(parts, steps, at + 1));
list({ moves: MOVES, small, bar, cube: () => steps[at].cube, keep: () => keep() });      // the button "Moves" (#257)
const speed = new Speed({ box: $('pace'), PACE, turned: to => { pace = to; write(SPEED, { time: Date.now(), pace }); quiet(); } });      // below Auto

/** The outline that a sentence names flashes until the sentence is over: pink for a piece, cyan for its place (#202). t is the English sentence in Hebrew too: the words are translated only when they are shown or spoken. */
const namedIn = t => ({ pink: 'orange', cyan: 'cyan' })[/highlighted in (pink|cyan)/.exec(t)?.[1]] || null;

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
  const placed = drawing.look(needed(steps)[i], cube, drawn, bar.rush || $('guide').hidden || matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : PACE.zoom, () => leaving || bar.rush).then(ok => { if (!ok || !on()) return false; if (seen && !(fast && acts.some(a => a.move))) drawing.show(cube, drawn); return true; });      // other hidden faces: only where a new piece begins (#258, #271). The words don't wait for it, all else that is drawn does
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
      if (drawn.some(m => m.colour === namedIn(t))) { if (grown) await soon(grown); if (!(await placed) || !on() || !(await flashing(t, drawn, saying))) return; }      // the outline that it names is there already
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
  paint(s); if (part && s.together) title(s, done); drawing.matters = matters(s) || null; drawing.arrows = []; drawing.faces = needed(steps)[at]; stands(); bar.says(part ? 'Go on' : 'Repeat'); bar.show(true);
}
/** The page while nothing moves: its end, or where it waits. */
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
  $('lostWhen').textContent = T(`${k ? `${k} turn${k > 1 ? 's' : ''} back` : 'Now'}${last ? `, just after ${last}` : k === past.length - 1 ? ', the cube you started with' : ''}.`);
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
$('again').onclick = () => { halt(); parts = [first(parts[0].colours, wayNow())]; build(); go(0); $('where').textContent = T('Your cube must look like this, or press Home.'); };
$('restart').onclick = () => { halt(); introduced = false; lessons.drop(); newPhotos(); };
const opener = wayBack({ key: KEEP, screens: SCREENS, screen, halt, opens: { tutorial: () => screen('tutorial'), bank: () => $('choose').click(), library, mix: () => (mixed ? screen('mix') : false), check: () => { if (!cube) return false; $('check').style.removeProperty('--pic'); screen('check'); address(checkAt()); if (entered) follow(); checked(); } } });      // "Back", beside it
const out = $('out').onclick; $('out').onclick = () => {      // from a lesson over a step: to the step; from another one: to the Tutorial; from the introduction of a new cube: to where it was opened, when the lesson's own place in the history is gone
  if (!lessons.helping) { if (!inLesson()) return out(); halt(); return screen('tutorial'); }
  const begins = introduced; introduced = false; lessons.leave(); if (!begins) return;
  let gone = false; const on = () => { if (!gone) { gone = true; out(); } }; addEventListener('popstate', on, { once: true }); setTimeout(on, 400);
};
function newPhotos() { photos = []; look(); screen('photos'); }
document.onkeydown = e => { if ($('guide').hidden || e.target.closest('button,a')) return; const [on, off] = words.lang === 'he' ? ['ArrowLeft', 'ArrowRight'] : ['ArrowRight', 'ArrowLeft']; if (e.key === on) $('next').click(); if (e.key === off) $('back').click(); if (e.key === ' ') { e.preventDefault(); $('pause').click(); } };
addEventListener('resize', () => { if (!$('guide').hidden) rolledAgain(); if (!$('check').hidden) checked(); if (!$('guide').hidden && !busy) stands(); });

// the language: a button on the first screen, and one beside the speaker while guiding (the step is said again), for the page and its voice. For everyone since 2026-12-25 (Boaz)
const LANG = KEEP + '-lang';
function language(lang) { turnPage(lang); if (SPEAKS) voice.load(lang === 'he' ? 'voice/he/index.json' : 'voice/index.json'); const other = lang === 'he' ? ['en', 'English', 'EN'] : ['he', 'עברית', 'עב']; for (const b of [$('lang'), $('lang2')]) [b.lang, b.title, b.textContent] = [other[0], other[1], b === $('lang') ? other[1] : other[2]]; $('lang2').setAttribute('aria-label', other[1]); say(noticed); thumbs(); $('problem').textContent = T(told); }
$('lang').onclick = $('lang2').onclick = () => { const lang = words.lang === 'he' ? 'en' : 'he'; try { localStorage.setItem(LANG, lang); } catch { /* not allowed here */ } language(lang); if (!$('guide').hidden) go(at, waits || 0); };
let spoken = 'en'; try { spoken = localStorage.getItem(LANG) || spoken; } catch { /* not allowed here */ }
language(spoken);

// Opened again: the first screen, with "My cubes". A reload, or an address with a cube: that cube, where it was.
const opened = location.hash, [what, given] = [location.hash.slice(1).split('=')[0], decodeURIComponent(location.hash).split('=')[1]];
screen('photos');
if (what === 'ready' || what === 'learn') linked(opened);
openLasting([...own.keys, SOUND, SPEED], (key, t) => { const old = read(key); let k = null; try { k = JSON.parse(t); } catch { return; } if (!k || old && (old.time || 0) >= (k.time || 0)) return; own.put(key, t); if (key === SOUND) { sounds(k.on, true); speaker(); } if (key === SPEED && PACE.reader[k.pace]) { pace = k.pace; quiet(); } if (!$('library').hidden && !document.querySelector('.naming')) library(); });
if (what === 'cube') page.then(() => { const k = rules && long(given); if (k) begin(null, k.from, k, true); });
if (what === 'check') try { const at = /\.hand([0-5]?)$/.exec(given), hand = !!at; if (hand) heldFor = +(at[1] || read(HAND)?.side || 0); check(new Cube(colours(given.slice(0, 32))), [], [], hand ? enter : null, null, hand); } catch { /* not a cube */ }
if (what === 'hand') { const m = /^([WYBRGO-]{32})([0-5])$/.exec(given || ''); if (m && !read(HAND)?.c) write(HAND, { c: Object.fromEntries(CELLS.map((id, i) => [id, m[1][i]]).filter(([, k]) => k !== '-')), side: +m[2], turned: false }); enter(); }
