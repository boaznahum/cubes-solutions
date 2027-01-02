// The page: photos, or a cube entered by hand -> check -> guiding. Everything runs in the browser.
import { onto, findFace, readFace } from './photos.js';
import { FAR, NAMES, reader } from './assemble.js';
import { CELLS } from './cube.js';
import { Drawing, painted } from './draw.js';
import { turning } from './arrows.js';
import { PAINT, lookIs } from './render.js';
import { scramble } from './scramble.js';
import { byColours, turnTo, upTo } from './hand.js';
import { engine } from './engine.js';
import { cornerName, dimmed, flight, heard, homes, marks, page, placeName, signsAt, standing, stepName } from './guide.js';
import { GUIDE, solvedFrom } from './solved.js';
import { T, page as words, turnPage } from './words.js';
import { VERSION } from './version.js';
import { ABOUT, NOTES } from './notes.js';
import { menu } from '../../shared/menu.js';
import { stays } from '../../shared/rolled.js';
import { list } from '../../shared/moves.js';
import { MOVES, small } from './moves.js';
import { settings } from '../../shared/settings.js';
import { byHand } from '../../shared/byhand.js';
import { address, myCubes, row, store } from '../../shared/cubes.js';
import { added, called, tiles, toNamed } from '../../shared/photos.js';
import { tutorial } from '../../shared/tutorial.js';
import { wayBack } from '../../shared/back.js';
import { Bar } from '../../shared/bar.js';
import { Speed } from '../../shared/auto.js';
import { LOADING, Voice } from '../../shared/voice.js';
import { PACE, timeFor } from './pace.js';
import { asked as linkOf, pageOf as pageOfStep } from './link.js';
import { LESSONS, lesson } from './lesson.js';
import { clicks } from '../../shared/click.js';
import { top } from '../../shared/top.js';
import { needed } from './view.js';
import { cubeAt, history, number, pagesOf, starts } from './parts.js';

const $ = id => document.getElementById(id), KEEP = 'bandaged-3x3-tiles', SCREENS = ['photos', 'tutorial', 'library', 'bank', 'mix', 'hand', 'corners', 'check', 'lost', 'guide'];
const click = clicks(), set = settings(KEEP, { signs: true, sound: click }, name => { if (name !== 'signs') return; drawing.signed = set.now.signs; if (!$('guide').hidden) drawing.again(); });      // the gear in the menu (#272)
$('version').textContent = VERSION; menu({ version: VERSION, notes: NOTES, ...ABOUT, settings: set, hold: (on, left) => bar.menu(on, left) });
top({ lost: $('lostBtn'), again: $('again'), back: $('out'), home: $('restart'), settings: set });      // icons at the top of the guiding, and the gear (#275)
addEventListener('click', () => click.unlock(), { once: true, capture: true });      // a phone lets a page sound only after a tap
const screen = name => { if (['photos', 'library', 'tutorial'].includes(name)) address(''); SCREENS.forEach(s => { $(s).hidden = s !== name; }); $('lang').hidden = name !== 'photos'; $('tools').hidden = name !== 'guide'; document.querySelector('main').classList.toggle('guiding', name === 'guide'); $('name').hidden = !['photos', 'corners'].includes(name); say(''); scrollTo(0, 0); };
let noticed = '', told = '';
const say = t => { noticed = t; $('notice').textContent = T(t); $('notice').hidden = !t; };
const pause = ms => new Promise(r => setTimeout(r, ms));

// ---- the solved cube comes from the guide: with it the app knows every cube that there can be
let known = null, byhand = null;
const file = name => fetch(GUIDE + name, { cache: 'no-cache' }).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
const start = Promise.all(['cube.json', 'look.json'].map(file)).then(([k, look]) => { lookIs(look); const solved = solvedFrom(k), read = reader(solved); known = { solved, E: engine(solved), ...read, ...byColours(solved, read) }; handPage(); })
  .catch(() => say('The guide could not be read. Check your connection and open the page again.'));
/** A cube as a short text: its 54 colours. They fit only one cube, so its long tiles needn't be in it. */
const packed = cube => CELLS.map(id => cube.colours[id]).join(''), colours = t => Object.fromEntries(CELLS.map((id, i) => [id, t[i]]));
const unpacked = t => (/^[WBOYGR]{54}$/.test(t) ? known.cubeOf(colours(t)) : null);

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
  for (let i = 0; i < 4; i++) for (const [a, b] of [[[i / 3, 0], [i / 3, 1]], [[0, i / 3], [1, i / 3]]]) { g.beginPath(); g.moveTo(...onto(p.q, ...a).map(v => v * k)); g.lineTo(...onto(p.q, ...b).map(v => v * k)); g.stroke(); }
  if (dots) for (const [x, y] of p.q) { g.beginPath(); g.arc(x * k, y * k, c.width / 28, 0, 7); g.fillStyle = 'rgba(0,224,138,.45)'; g.fill(); g.stroke(); }
}
/** A phone may empty every canvas while the page is in the background, and the camera sends it there at each photo (#196): the photos are put back from their points in the memory, and all that shows one is drawn again. */
function photosBack() {
  if (document.hidden) return;
  for (const p of new Set([...photos, open])) if (p) p.small.getContext('2d').putImageData(new ImageData(p.img.data, p.img.w, p.img.h), 0, 0);
  [...$('thumbs').querySelectorAll('canvas')].forEach((c, i) => net(c, photos[i]));
  if (open && !$('corners').hidden) net($('big'), open, true);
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
  busyWith('Analyzing your cube…', 1, true); const since = performance.now(); await new Promise(r => requestAnimationFrame(() => setTimeout(r)));      // on the screen before the work begins, and long enough to read
  await start; if (!known) return busyWith('');
  const r = known.assemble(photos.map(p => readFace(p.img, p.q))); await pause(Math.max(0, 600 - (performance.now() - since)));
  if (run !== look.run) return; busyWith(''); if ($('photos').hidden) return;
  if (r.error === 'twice') { r.photos.flat().forEach(i => { if (photos[i]) photos[i].again = 'The same face?'; }); thumbs(); return tell(`${called(photos.filter(p => p.again), true)} seem to show the same face. Is it so? Then remove one and add the face that is missing. If not, take both again.`); }
  if (r.bent > FAR) return tell("The six photos don't fit together. Was a layer turned between them? Then take all six again. Or does a lamp or window shine on a face? Then take that one again.");
  const mine = {}; forth(() => check(r.seen, r, { sure: r.sure, mine })); onward();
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
  open = p; p.was = { q: p.q.map(q => [...q]), sure: p.sure, moved: p.moved }; screen('corners'); $('corners').querySelector('h2').textContent = T(`Photo ${p.n}: Put the four dots on the corners of the face`);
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

// ---- 2. Is this your cube? The reader can put a square right: the app then shows the nearest real cube that has this colour there, so one tap may put right more than one square
const view = new Drawing($('checkCube'));
let now = null;                                                    // {seen: what was read, fixed: the squares that the reader put right, cube, ways, odd, sure, hand: entered by hand, picked: the square that was tapped, refused, saved: the id of this cube in "My cubes"}
function check(seen, { cube, ways, odd }, { sure = true, hand = false, mine = null } = {}) {      // mine: what the reader put right, for "Go on" after "Back"
  now = mine?.now || { seen, fixed: [], cube, ways, odd, sure, hand }; if (mine) mine.now = now; now.picked = null; now.refused = false; now.saved = own.named().find(k => begun(k) === packed(now.cube))?.id || null;
  nameHere(null); $('check').style.removeProperty('--pic'); screen('check'); checked();
}
function checked() {
  const { cube, picked, odd, sure, hand, refused, fixed } = now, marks = odd.filter(id => !fixed.some(x => same(x, known.squareOf(now.ways, id)))); address('check=' + packed(cube) + (hand ? '.hand' : ''));
  $('warn').textContent = T(refused ? 'No cube has this colour there. Compare the other squares first.' : !sure && !fixed.length ? 'These photos were hard to read. Compare every square. Many are different? Take the photos again, without a lamp on the cube.' : marks.length ? 'The squares with a pink frame were hard to read. Compare them well.' : '');
  $('save').querySelector('svg').toggleAttribute('hidden', !now.saved); $('save').setAttribute('aria-label', T(now.saved ? 'Saved' : 'Save')); $('save').title = now.saved ? T('Change the name') : '';
  $('palette').hidden = !picked;
  $('palette').replaceChildren(...Object.keys(NAMES).map(k => { const b = document.createElement('button'); b.style.background = PAINT[k]; b.setAttribute('aria-label', T(NAMES[k])); b.setAttribute('aria-pressed', !!picked && cube.colours[picked] === k); b.onclick = () => put(k); return b; }));
  if (!picked) room();
  view.show(cube, picked ? [{ ids: [picked], colour: 'cyan' }] : marks.length ? [{ ids: marks, colour: 'orange' }] : []);
}
const same = (a, b) => a.face === b.face && a.k === b.k;
/** The tapped square has this colour. The colour that it had before the taps on it leads back to the cube of then: a wrong tap may have changed other squares too. */
function put(colour) {
  const id = now.picked, at = known.squareOf(now.ways, id), was = packed(now.cube), { cube, ways, odd, fixed } = now, past = now.past || []; let k = past.length; while (k && past[k - 1].id === id) k--;
  const back = past.slice(k).find(p => p.cube.colours[id] === colour), then = [...now.fixed.filter(x => !same(x, at)), { ...at, colour }], r = back || known.mend(now.seen, then);
  now.picked = null; now.refused = !r;
  if (r) { Object.assign(now, { cube: r.cube, ways: r.ways, odd: r.odd, fixed: back ? back.fixed : then, past: back ? past.slice(0, past.indexOf(back)) : [...past, { id, cube, ways, odd, fixed }] }); if (now.saved && packed(r.cube) !== was) own.setNamed(own.named().map(x => (x.id === now.saved ? { ...asKept(), id: x.id, name: x.name } : x))); }
  checked();
}
/** The page is longer than a small phone: the cube gets smaller until all is on one screen (#210). Not while a colour is chosen, and never larger again on this page: the cube must not move under the finger. */
function room() {
  const el = $('checkCube'), over = () => document.documentElement.scrollHeight - innerHeight;
  for (let k = 0; k < 4 && over() > 0; k++) { const { width, height } = el.getBoundingClientRect(); if (width <= 170) return; $('check').style.setProperty('--pic', Math.max(170, Math.floor(width - over() * width / height)) + 'px'); }
}
$('checkCube').onclick = e => { const id = view.squareAt(e.offsetX, e.offsetY); now.picked = id && id.slice(1) !== '22' ? id : null; now.refused = false; checked(); };      // (the middle squares name the faces: they are right)
$('no').onclick = () => { if (!now.hand) return screen('photos'); if (!own.read(HAND)?.c) own.write(HAND, { c: { ...now.cube.colours }, side: 0, turned: false }); enter(); };      // the squares are still there, also when the guiding had begun
$('yes').onclick = () => { if (now.hand) own.write(HAND, {}); begin(asKept()); };

// ---- my cubes: the last five without a name, and those with a name. A kept cube: {parts: [{colours, way}], from, at, time, id}
const begun = k => k.parts[0].colours, own = store({ key: KEEP, start: begun });
const asKept = () => ({ parts: [{ colours: packed(now.cube), way: own.way() }], from: now.hand ? 'hand' : 'photos', at: 0, time: Date.now() });
function nameHere(form) { const row = $('no').parentNode; if (row.nextElementSibling) row.nextElementSibling.remove(); row.hidden = !!form; if (form) { row.after(form); form.ready(); } }
$('save').onclick = () => {
  const old = own.named().find(k => k.id === now.saved), n = 1 + Math.max(0, ...own.named().map(k => +(/^(?:Cube|קובייה) (\d+)$/.exec(k.name) || [])[1] || 0)), back = () => { nameHere(null); checked(); $('save').focus(); };
  nameHere(nameForm(old ? old.name : T(`Cube ${n}`), name => { const k = old || own.recent().find(k => begun(k) === packed(now.cube)) || { ...asKept(), id: Date.now().toString(36) }; now.saved = k.id; own.call(k, name); back(); }, back));
};
const nameOf = (k, last) => T(last ? 'Last cube' : { photos: 'The cube from your photos', hand: 'The cube you entered', bank: 'A ready cube', scramble: 'The scrambled cube' }[k.from] || 'The cube you chose');
const { nameForm } = myCubes({ T, show: () => screen('library'), lasts: () => own.lasts, ready: async () => { await start; return !!known; },
  list: () => own.list(nameOf).map(c => ({ ...c, cube: unpacked(begun(c.k)), line: c.k.at ? 'Where you left it' : 'From the start' })).filter(c => c.cube),
  draw: (l, cubes) => l.forEach((e, i) => new Drawing(e, true).show(cubes[i])), open: c => begin(c.k), call: (c, name) => own.call(c.k, name), remove: c => own.remove(c.k) });

// ---- or entered by hand, colour by colour (#188). What is there is kept until the guiding starts with it; it is in the address too, for a browser that keeps nothing.
const HAND = KEEP + '-hand', handView = new Map(), empty = Object.fromEntries(CELLS.map(id => [id, 'grey']));
const heldAs = (c, side) => painted(c).turn(upTo(side));
function handPage() {
  byhand = byHand({ section: $('hand'), colours: Object.fromEntries(Object.entries(NAMES).map(([k, name]) => [k, [PAINT[k], name]])), many: 9, sides: known.SIDES, given: known.CENTRES, check: known.check, T, leave: () => screen('photos'),
    draw(el, c, side, wrong, turn) {      // small, without the hidden faces: each side is on the page anyway
      if (!handView.has(el)) handView.set(el, new Drawing(el, true)); const d = handView.get(el), on = { ...empty, ...c }, at = heldAs(on, side), marks = heldAs(Object.fromEntries(CELLS.map(id => [id, wrong.includes(id)])), side).colours, ids = CELLS.filter(id => marks[id]), m = ids.length ? [{ ids, colour: 'orange' }] : [];
      d.stop(); if (turn && side) d.play(heldAs(on, side - 1), [turnTo(side)]).then(done => done && d.show(at, m)); else d.show(at, m);
    },
    keep: k => { own.write(HAND, { ...k, time: Date.now() }); address('hand=' + CELLS.map(id => k.c[id] || '-').join('') + k.side); },
    done: c => { const seen = known.seenAs(c); check(seen, known.mend(seen, []), { hand: true }); } });
}
const enter = async () => { await start; if (!byhand) return; screen('hand'); byhand.open(own.read(HAND)); };
$('byHand').onclick = enter;

// ---- a scrambled cube: the moves for a solved one in the reader's hand
let mixed = null, mixView = null;
function mix() {
  mixed = scramble(known.solved); const { moves } = mixed;
  $('mixMoves').replaceChildren(...Array.from({ length: moves.length / 4 }, (_, i) => { const e = document.createElement('span'); e.textContent = moves.slice(4 * i, 4 * i + 4).join(' '); return e; }));
  (mixView ||= new Drawing($('mixCube'))).show(mixed.cube);
}
$('scramble').onclick = async () => { await start; if (known) { screen('mix'); mix(); } };
$('mixNew').onclick = mix;
$('mixGo').onclick = () => begin({ parts: [{ colours: packed(mixed.cube), way: own.way() }], from: 'scramble', at: 0, time: Date.now() });

// ---- or a ready one (cubes.json, made by build/bank.mjs): one for each case of the method
let bank = null;
const caseOf = c => {      // c: {step, kind, pair, from}
  const he = words.lang === 'he', { kind, pair, from } = c, name = pair && cornerName(pair, words.lang), at = from && placeName(from, words.lang);
  if (pair) return he ? `הפינה ${name} נמצאת ${at}` : `The ${name} corner is ${at}`;
  return { free: ['A centre whose face doesn\'t turn', 'מרכז שהפאה שלו לא מסתובבת'], blue: ['Blue can\'t be freed', 'אי אפשר לשחרר את הפאה הכחולה'], orange: ['Orange and green don\'t turn', 'הפאות הכתומה והירוקה לא מסתובבות'], last: ['Only the last moves', 'רק המהלכים האחרונים'], middle: ['A whole cube', 'קובייה שלמה'], long: ['A long one', 'פתרון ארוך'] }[kind][+he];
};
const loaded = async () => { await start; if (!known) return false; try { bank ||= await (await fetch('cubes.json', { cache: 'no-cache' })).json(); return true; } catch { say('The cubes could not be loaded. Check your connection and try again.'); return false; } };
async function choose() {
  if (!await loaded()) return;
  screen('bank'); const cubes = bank.map(c => unpacked(c.colours));
  $('list').replaceChildren(...bank.map((c, i) => row(stepName(c.step, words.lang), caseOf(c), () => begin({ parts: [{ colours: c.colours, way: own.way() }], from: 'bank', at: 0, time: Date.now() }))));
  [...$('list').querySelectorAll('canvas')].forEach((e, i) => new Drawing(e, true).show(cubes[i]));
}
$('choose').onclick = choose;

// ---- 3. the guiding: a page for each part of the solution. One thing after the other: a sentence, the outline that it speaks of, and then the turns. For now without a voice (#251): each sentence waits as long as it takes to read it
const drawing = new Drawing($('cube')), voice = new Voice(line), SOUND = KEEP + '-sound'; voice.on = (own.read(SOUND) || { on: true }).on; drawing.signed = set.now.signs;
/** A click for each turn of a layer (#274), only while the speaker is on */
drawing.sound = { slide: ms => voice.on && click.slide(ms), click: quiet => voice.on && click.click(quiet), stop: () => click.stop() };
addEventListener('click', () => voice.unlock(), { once: true, capture: true });      // a phone lets a page speak only after a tap
drawing.free = () => { const o = $('cubebox').getBoundingClientRect(); return [$('pace'), $('movesBtn'), lessons.box].filter(e => e && e.offsetWidth).map(e => e.getBoundingClientRect()).map(r => [r.left - o.left, r.top - o.top, r.right - o.left, r.bottom - o.top]); };      // the buttons on the picture (#258)
/** The words of a page; without the signs nothing explains them */
const pageOf = (p, lang) => { const r = page(p, lang), seen = l => l.filter(x => x[2] !== 'signs' || set.now.signs); return { ...r, lines: seen(r.lines), then: seen(r.then) }; };
let mine = null, parts = [], at = 0, busy = false, moving = false, turned = 0, waits = null, linkedAt = -1;      // linkedAt: the page that a link opened: there the text says that it is an example
// mine: the kept cube; at: the page; turned: how many of its turns are made; moving: one is made now; waits: after a reload the page waits after so many turns, and goes on from there (#223)
// The way: parts[0] of a kept cube has its colours and the way it began with; each change after it: {way, from: so many pages stay}. METHOD: pages are counted as this version counts them; a cube kept by an older one begins at its first page
const METHOD = 3, wayNow = () => mine.parts[mine.parts.length - 1].way;
const waysText = l => l.map(p => p.way[0] + (p.from ?? '')).join('-'), waysFrom = (colours, t) => t.split('-').map((x, i) => ({ way: x[0] === 'a' ? 'advanced' : 'beginner', ...(i ? { from: +x.slice(1) } : { colours }) }));
function build() { parts = mine.lesson ? lesson(mine.lesson, known.E, known.solved) : pagesOf(known.E, unpacked(begun(mine)), mine.parts); bar.jumped = -1; }
/** Where the reader is, for a reload: also how many turns of the page are made */
function kept() { if (mine.lesson) { if (!lessons.helping) address(`learn=${mine.lesson}&step=${parts[at].id}`); return; } mine = { ...mine, method: METHOD, at, turned }; own.save(mine); address(`cube=${begun(mine)}.${at * 100 + turned}.${waysText(mine.parts)}`); }
/** The lesson that helps on this page (#267), beside the cube. Advanced has none: it knows no loop */
const helpOn = p => (p.says || p.end || p.stage === 'advanced' || wayNow() === 'advanced' && p.stage !== 'shape' ? null : p.stage === 'shape' ? ['shape', 'The shape'] : p.stage === 'top' || p.name === 'top' || String(p.sub).startsWith('2.4') || p.then === 3 ? ['circle', 'The top loop'] : ['loop', 'The loop']);
/** The head of the page: its title, its moves (the one that comes now in colour), how far it is, the way, the buttons */
function paint() {
  const p = parts[at], { title } = pageOf(p, words.lang), sum = l => l.reduce((n, x) => n + x.moves.length, 0), total = sum(parts), done = sum(parts.slice(0, at)) + turned;
  document.querySelector('main').classList.toggle('lesson', !!p.says); const [n, of] = p.says ? [at + 1, parts.length] : [done, total];      // a lesson counts its pages, a solution its turns
  const n4 = homes(p, cubeAt(p, turned === p.moves.length ? turned : 0), known.E); $('homes').hidden = n4 === null; $('homes').textContent = n4 === null ? '' : T(`${n4} of 4 home`); $('homes').setAttribute('aria-label', n4 === null ? '' : T(`${n4} of 4 corners home`));
  $('title').textContent = title; $('count').textContent = `${n}/${of}`; $('count').setAttribute('aria-label', T(`${p.says ? 'Page' : 'Turn'} ${n} of ${of}`)); document.querySelectorAll('[data-way]').forEach(b => b.setAttribute('aria-pressed', b.dataset.way === wayNow()));
  $('row').className = p.moves.length > 10 ? 'many' : ''; $('row').replaceChildren(...p.moves.map((m, i) => { const e = document.createElement('span'); e.textContent = m; e.className = i < turned ? 'was' : i === turned ? 'now' : ''; return e; }));
  const h = helpOn(p); lessons.beside(lessons.helping ? [{ text: introduced ? 'Skip intro' : 'To your step', tap: lessons.leave }] : h ? [{ text: h[1], tap: () => lessons.help(h[0]) }] : []);
  const to = bar.ahead(); $('skip').disabled = !to; $('skip').title = T(p.says ? 'Next page' : !to || to.s.end ? 'Skip to the solved cube' : `Skip to step ${number(to.s)}`); $('back').disabled = $('first').disabled = !at; $('back').title = T('Back'); $('first').title = T(p.says ? 'Back to the start of the page. Twice: the previous page' : 'Back to the start of the step. Twice: the previous step'); for (const b of ['back', 'first', 'skip']) $(b).setAttribute('aria-label', $(b).title); $('fast').setAttribute('aria-label', T('Fast forward'));
}
/** The arrow on a page that stands still before its first turn: the way of the piece to its place, or the first turn */
const ahead = (p, done) => { const l = done ? [] : flight(p, known.E, -1, needed(parts, known.E)[at]); return l.length || done || !p.moves.length ? l : turning(p.moves[0]); };
const picture = (marked, n) => { const still = !marked; marked ??= marks(parts[at], cubeAt(parts[at], turned), known.E, turned); const cube = cubeAt(parts[at], turned); drawing.signs = standing(parts[at], known.E, turned); if (still) drawing.arrows = ahead(parts[at], turned); drawing.show(dimmed(parts[at], cube, known.E, n), marked); };      // n: the sentence, in a lesson
// The text rolls like the credits of a film: a new sentence comes in at the bottom and pushes the others up. The sentences of this page are dark, those before it pale (#94, #95). The reader can scroll back; then the text waits until they let go.
let newText = true, inHand = false, letGo = 0;      // newText: the next sentence begins a new text
/** A sentence with its label: [label or '', words] */
function written([name, t]) { const e = document.createElement('p'); if (name) { const b = document.createElement('b'); b.textContent = `${name}: `; e.append(b); } e.append(t); return e; }
function line(said) {
  $('told').querySelector('.loading')?.remove(); if (said === LOADING) { const e = written(['', T(LOADING)]); e.className = 'loading'; $('told').append(e); roll(); return; }
  const box = $('told'), e = written(said); if (newText) { box.replaceChildren(); newText = false; } else if (box.lastElementChild?.textContent === e.textContent && !box.lastElementChild.className) return;
  box.append(e); while (box.children.length > PACE.oldLines) box.firstElementChild.remove(); roll();
}
/** stay: sentences that are still true */
const older = (stay = []) => $('told').querySelectorAll('p').forEach(e => { if (!stay.includes(e.textContent)) e.className = 'old'; });
function roll() {
  const box = $('told'), run = ++roll.run; if (inHand) return; const from = box.scrollTop, to = box.scrollHeight - box.clientHeight, over = drawing.clock(PACE.roll);
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { box.scrollTop = to; return; }
  const move = () => { if (run !== roll.run) return; const f = over(); box.scrollTop = from + (to - from) * f * (2 - f); if (f < 1) requestAnimationFrame(move); }; move();
}
roll.run = 0; stays($('told'));      // also after the phone is turned (#312)
const hand = on => { clearTimeout(letGo); inHand = true; roll.run++; if (!on) letGo = setTimeout(() => { inHand = false; if (busy && !bar.paused) roll(); }, PACE.letGo); };
for (const [event, on] of [['touchstart', true], ['touchend', false], ['touchcancel', false], ['wheel', false]]) $('told').addEventListener(event, () => hand(on), { passive: true });
/** All sentences of the page at once, for a page that stands still */
function whole() { const p = parts[at], { lines, then } = pageOf(p, words.lang); newText = false; $('told').replaceChildren(...(turned && turned === p.moves.length ? then : lines).map(written)); roll.run++; $('told').scrollTop = $('told').scrollHeight; }
// How fast it goes (#212, #225): the reader's choice, one button for the text, the pauses and the turns. It is kept for the next visit.
const SPEED = KEEP + '-pace'; let pace = own.read(SPEED)?.pace; if (!(pace in PACE.spoken)) pace = 'normal';
const tempo = () => PACE.reader[pace]; voice.speed = tempo; voice.held = () => inHand; voice.time = ([name, t]) => timeFor(name + t); voice.key = heard;
function quiet() { drawing.rate = bar.rush ? PACE.fast : tempo(); speed.show(pace); Speed.spoken(voice.audio, PACE.spoken[pace]); }
/** The speaker at the top. Off or on in the middle: it goes on from the sentence that is there. On when the page is over: it is said again. The choice holds for every cube, also the next time. */
function speaker() { const b = $('sound'); b.className = voice.on ? '' : 'muted'; b.title = T(voice.on ? 'Turn the voice off' : 'Turn the voice on'); b.setAttribute('aria-label', b.title); }
$('sound').onclick = () => { voice.turn(!voice.on); if (!voice.on) click.stop(); own.write(SOUND, { time: Date.now(), on: voice.on }); speaker(); bar.show(bar.waits); if (voice.on && !busy) go(at, waits || 0); };
// The buttons under the drawing: ../../shared/bar.js
const bar = new Bar({ T, voice, now: () => ({ steps: parts, at, busy, turned }), number: i => number(parts[i]), go: i => (waits !== null && i === at ? go(at, waits) : go(i)), next, runOn: () => runOn(), hurried: () => { leaving = false; quiet(); }, auto: { box: $('pace'), PACE } }), { auto } = bar;
list({ moves: MOVES, small, bar, cube: () => cubeAt(parts[at], turned), keep: () => kept() });      // the button "Moves" (#257)
const speed = new Speed({ box: $('pace'), PACE, turned: to => { pace = to; own.write(SPEED, { time: Date.now(), pace }); quiet(); } });
/** >>: fast over as many pages as it takes, to the start of the next sub-step */
const runOn = () => (waits !== null ? go(at, waits, true) : go(at + 1, 0, !starts(parts, at + 1)));
let leaving = false;      // Next while the page still runs: the turns that are left are made without the sentences, then the next page comes
/** "Now" and "Goal" of page i, if the page before it has just said both (#281): they stay, and aren't said again */
const twice = i => { const [a, b] = [i - 1, i].map(k => pageOf(parts[k], words.lang).lines.slice(0, 2).map(l => written(l).textContent)); return a.join() === b.join() && parts[i].moves.length ? b : []; };
/** Shows page i. done: so many of its turns are made already; fast: it runs to the next sub-step; seen = false: the next turn begins at once */
async function go(i, done = 0, fast = false, seen = true) {
  if (i >= parts.length) return lessons.leave();      // after the last page of a lesson over a step
  const same = i === at + 1 && !done && !fast && parts[i].pair ? twice(i) : []; if (i !== at + 1 || done || fast) newText = true; else older(same);      // another place: the old sentences don't belong to it
  const p = parts[i], run = ++go.run, on = () => run === go.run, still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  inHand = false; bar.free(); at = i; busy = true; moving = false; turned = done; waits = null; bar.hurry(fast); kept();
  const speak = async t => { while (true) { await bar.gate; if (!on()) return false; if (leaving || bar.rush) return true; const h = bar.holds, ok = await voice.say([t]); if (!on()) return false; if (ok) return true; if (h === bar.holds && !bar.rush && !leaving) return false; } };
  const wait = async ms => { for (let t = 0; t < ms && !bar.rush && !leaving; t += 50 * tempo()) { await bar.gate; if (!on()) return false; await pause(50); } await bar.gate; return on(); };
  drawing.stop(); drawing.arrows = []; drawing.signs = []; paint(); bar.says('Pause'); bar.show(false); if (fast) $('told').replaceChildren();
  const S = pageOf(p, words.lang), all = marks(p, cubeAt(p, done), known.E, done), only = c => all.filter(m => m.colour === c); let drawn = done || same.length ? all : [];
  drawing.sat = null; const faces = needed(parts, known.E)[i], start = cubeAt(p, done), n0 = done ? undefined : 0;      // other hidden faces: softly (#271). The words don't wait for it, all else that is drawn does
  if (same.length) drawing.arrows = flight(p, known.E, -1, faces);      // the goal is still the same, and so is its arrow
  const placed = drawing.look(faces, dimmed(p, start, known.E, n0), drawn, still || fast || !seen ? 0 : PACE.zoom).then(ok => { if (!ok || !on()) return false; if (seen) picture(drawn, n0); return true; });
  const look = bar.looks(i); if (i === bar.jumped && !p.end && !p.says) { newText = true; line(['', T(i === linkedAt ? 'This is an example.' : 'Your cube must look like this now.')]); if (look && !(await wait(PACE.autoLook))) return; }
  if (!done) for (const [n, said] of S.lines.entries()) if (n >= same.length) {      // the first sentence: what it speaks of, in pink; the second: where it goes, in cyan; the last: the arrow of the first turn
    const colour = ['orange', 'cyan'][n], now = p.says ? marks(p, p.before, known.E, 0, n) : n ? all : only('orange'), fresh = p.says ? p.says[n].fresh && now.length > 0 : now.length > drawn.length, cube = dimmed(p, cubeAt(p, 0), known.E, n), last = n === S.lines.length - 1, way = n || p.says ? flight(p, known.E, p.says ? n : -1, faces) : [], saying = speak(said); let over = false; saying.then(() => { over = true; });
    const shown = (async () => {
      if (!await wait(PACE.firstWords)) return false; if (leaving || bar.rush) return true;
      if (!await placed) return false; if (p.says) drawing.arrows = fresh ? [] : way; if (p.says && !fresh) drawing.show(cube, drawn = now);      // other pieces are in colour now
      if (fresh) { const was = p.says ? [] : drawn; drawn = now; if (!await drawing.fade(cube, was, now, PACE.outlineNamed)) return false; if (way.length && !await drawing.grow(cube, now, way, PACE.arrow)) return false; if (!still && !await drawing.flash(cube, now, colour, () => over || leaving || bar.rush, () => bar.paused)) return false; }
      return !last || !p.moves.length || drawing.grow(cube, drawn = all, p.moves[0], PACE.arrow);
    })();
    const [said1, there] = await Promise.all([saying, shown]); if (!said1 || !there || !on()) return;
  }
  if (p.moves.length > done && !(await wait(PACE.beforeMoves))) return;
  if (!await placed) return;
  while (turned < p.moves.length) {
    await bar.gate; if (!on()) return; drawing.arrows = []; drawing.signs = signsAt(p, known.E, turned); const cube = cubeAt(p, turned), m = p.moves[turned]; quiet(); moving = true;
    if (turned > done && 'xyz'.includes(m[0]) && !bar.rush && !leaving && !await drawing.grow(dimmed(p, cube, known.E), marks(p, cube, known.E, turned), m, PACE.arrow)) return; await bar.gate; if (!on()) return; drawing.arrows = [];      // each turn of the whole cube has its own ring
    const played = await drawing.play(dimmed(p, cube, known.E), [m], marks(p, cube, known.E, turned, -1, true)); if (!on()) return; moving = false; if (!played) return;
    turned++; kept(); paint(); bar.show(false);
  }
  drawing.arrows = []; if (bar.paused || p.end || !bar.rush && !leaving) picture();
  if (bar.rush && !p.end) { await bar.gate; if (on()) runOn(); return; }
  if (leaving && !p.end) { await bar.gate; if (on()) go(i + 1); return; }
  if (p.moves.length && (!p.says || p.after)) { if (!(await speak(S.then[0]))) return; if (bar.rush) return runOn(); if (leaving) return go(i + 1); }
  if (p.end) auto.end();
  if (auto.on) {
    await auto.rest(auto.after(p.moves.length), tempo, () => bar.gate, () => !on() || bar.rush || leaving); if (!on()) return;
    if (bar.rush) return runOn(); if (leaving || auto.on) return go(at + 1);
  }
  if (bar.rush) bar.hurry(false); leaving = false; busy = false; bar.says('Repeat'); bar.show(true);
}
go.run = 0;
/** Next, while the page still runs: its turns are made at once, one after the other, then the next page comes. A second tap goes straight to the next turn (#157, #158) */
function next() {
  const p = parts[at]; if (p.end) return; if (waits !== null) return go(at, waits);
  if (leaving && !bar.paused) { const to = turned + 1; if (to >= p.moves.length) return go(at + 1); go(at, to, false, false); leaving = true; bar.show(false); return; }
  if (!busy || turned >= p.moves.length) return go(at + 1);
  bar.hurry(false); leaving = true; inHand = false; voice.stop(); bar.goOn(); bar.show(false);
}
/** It stops. done: the page stands still after so many of its turns, and Next goes on from there; without it: the end of the page */
function halt(done = null) {
  go.run++; auto.end(); busy = moving = leaving = false; bar.hurry(false); bar.free(); voice.stop(); drawing.stop(); drawing.arrows = []; if (!parts.length) return;
  drawing.sat = null; drawing.faces = needed(parts, known.E)[at]; const all = parts[at].moves.length; turned = done === null ? all : Math.min(done, all); waits = done !== null && !parts[at].end && (turned < all || !all) ? turned : null; paint(); picture(); whole(); bar.says(waits === null ? 'Repeat' : 'Go on'); bar.show(true);
}
/** The other way: from this page on, or from the next one if a turn of this one is made or begun */
document.querySelectorAll('[data-way]').forEach(b => { b.onclick = () => {
  const { way } = b.dataset; if (way === wayNow()) return; const begunPage = turned || moving, from = at + (begunPage ? 1 : 0), [first, ...rest] = mine.parts;
  mine = { ...mine, parts: from ? [first, ...rest.filter(p => p.from < from), { way, from }] : [{ ...first, way }] }; build();
  if (!begunPage) go(Math.min(at, parts.length - 1)); else { kept(); paint(); bar.show(bar.waits); }
}; });
// lost: compare with how the cube should look, turn by turn backwards, and go on from there
let past = [], back = 0;
function compare(k) {
  back = k; const { page: i, done, cube } = past[k], last = done ? parts[i].moves[done - 1] : null, side = f => NAMES[cube.colours[f + '22']]; screen('lost');
  $('lostHold').textContent = T(`Turn the whole cube until ${side('U')} is on top and ${side('F')} in front.`);
  $('lostWhen').textContent = T(`${k ? `${k} turn${k > 1 ? 's' : ''} back` : 'Now'}${last ? `, just after ${last}` : k === past.length - 1 ? ', the cube you started with' : ''}.`);
  $('lostNo').disabled = k === past.length - 1; new Drawing($('lostCube')).show(cube);
}
$('lostBtn').onclick = () => { const t = turned; halt(t); past = history(parts, at, t); compare(0); };
$('lostBack').onclick = () => { screen('guide'); halt(turned); };      // the same place, and it waits (#231)
$('lostNo').onclick = () => compare(back + 1);
$('lostYes').onclick = () => { const { page: i, done } = past[back]; screen('guide'); if (done < parts[i].moves.length || !parts[i].moves.length) go(i, done); else { at = i; halt(); kept(); } };
$('lostPhotos').onclick = () => { photos = []; look(); screen('photos'); };
$('again').onclick = () => { halt(); if (mine.lesson) return go(0); mine = { ...mine, parts: [{ colours: begun(mine), way: wayNow() }] }; build(); bar.jumped = 0; go(0); };
$('restart').onclick = () => { halt(turned); introduced = false; lessons.drop(); screen('photos'); };
document.onkeydown = e => { if ($('guide').hidden || e.target.closest('button,a')) return; const [on, off] = words.lang === 'he' ? ['ArrowLeft', 'ArrowRight'] : ['ArrowRight', 'ArrowLeft']; if (e.key === on) $('next').click(); if (e.key === off) $('back').click(); if (e.key === ' ') { e.preventDefault(); $('pause').click(); } };
new ResizeObserver(() => { if (!$('guide').hidden && drawing.last && !moving) drawing.show(...drawing.last); }).observe($('cubebox'));
/** k: a kept cube, or a new one. fresh: not after a reload; then the page waits where it was */
async function begin(k, fresh = true) {
  await start; const cube = known && unpacked(begun(k)); if (!cube) return screen('photos'); linkedAt = -1;
  if (fresh) opener.opened(); mine = { ...k, id: k.id || own.idFor(k) }; if (mine.method !== METHOD) Object.assign(mine, { at: 0, turned: 0, parts: [{ colours: begun(k), way: k.parts[k.parts.length - 1].way || 'beginner' }] });
  build(); at = mine.at || 0; turned = mine.turned || 0; if (!parts[at] || turned > parts[at].moves.length || fresh && parts[at].end) at = turned = 0;
  screen('guide'); if (!fresh) { halt(turned); kept(); } else if (!k.id && k.from !== 'bank' && !at && !turned && parts[0].kind === 'begin' && parts[0].stage === 'shape') introduce(); else if (turned && turned === parts[at].moves.length) go(at + 1); else go(at, turned);
}
/** A new cube that begins with step 1 gets the introduction first, the lesson "The puzzle"; "Skip intro", or its end, leads to step 1 (#230). introduced: it is there now */
let introduced = false; function introduce() { halt(0); kept(); introduced = true; lessons.help('puzzle'); }
const opener = wayBack({ key: KEEP, screens: SCREENS, screen, halt: () => halt(turned), opens: { tutorial: () => screen('tutorial'), bank: choose, library: () => $('mine').click(), mix: () => (mixed ? screen('mix') : false), check: () => { if (!now) return false; screen('check'); checked(); } } });
/** A link from the guide (link.js). The reader's own cube stays in "My cubes". No such cube: the list of all. Here again with another link: that one */
async function linked(hash) {
  const a = linkOf(hash); if (a?.learn) return learn(a); if (!a || !await loaded()) return; if (!$('guide').hidden) halt(turned); introduced = false; lessons.drop();
  const c = bank.find(c => c.id === a.ready); if (!c) return choose();
  opener.opened(); mine = { parts: [{ colours: c.colours, way: a.way }], from: 'bank', time: Date.now() }; mine.id = own.idFor(mine); own.linked(mine.id, a.way); build(); at = linkedAt = bar.jumped = pageOfStep(parts, a.step); screen('guide'); go(at);
}
/** A lesson of the Tutorial (lesson.js), at one of its pages. No such lesson: the Tutorial */
async function learn({ learn: name, step }) {
  await start; if (!known) return; if (!$('guide').hidden) halt(turned); introduced = false; lessons.drop(); if (!LESSONS.includes(name)) return screen('tutorial');
  opener.opened(); linkedAt = -1; mine = { lesson: name, parts: [{ way: own.way() }] }; build(); at = Math.max(0, parts.findIndex(p => p.id === step)); screen('guide'); go(at);
}
// A lesson over a step (#267): every way back leads to the same page and the same turn. The frame is ../../shared/tutorial.js; the page "Tutorial" is this app's own, in index.html, so the one of the frame goes.
const lessons = tutorial({ T, rows: [], screen, home: () => screen('photos'), follow: () => {}, ready: async () => { await start; return !!known; }, keep: () => { if (!$('guide').hidden) kept(); },
  play: id => { linkedAt = -1; mine = { lesson: id, parts: [{ way: own.way() }] }; build(); parts[parts.length - 1].end = false; screen('guide'); go(0); },
  hold: () => { const was = { mine, parts, at, linkedAt }, done = !busy && waits === null ? null : turned; halt(done); return () => { halt(turned); ({ mine, parts, at, linkedAt } = was); bar.jumped = -1; const first = introduced; introduced = false; screen('guide'); if (first) go(at); else halt(done); kept(); }; } });
document.querySelectorAll('#tutorial')[1].remove();
const out = $('out').onclick; $('out').onclick = () => { if (!lessons.helping) return out(); const first = introduced; introduced = false; lessons.leave(); if (!first) return; let gone = false; const on = () => { if (!gone) { gone = true; out(); } }; addEventListener('popstate', on, { once: true }); setTimeout(on, 400); };      // from the introduction: to where this cube was opened, when the lesson's place in the history is gone
addEventListener('hashchange', () => linked(location.hash));
$('tutorialLink').onclick = () => screen('tutorial');
$('tutorialBack').onclick = $('mixBack').onclick = $('bankBack').onclick = $('mineBack').onclick = () => screen('photos');

// ---- the language: kept for the next visit
const LANG = KEEP + '-lang';
function language(l) {
  turnPage(l); voice.load(l === 'he' ? 'voice/he/index.json' : 'voice/index.json'); speaker(); const other = l === 'he' ? ['en', 'English', 'EN'] : ['he', 'עברית', 'עב']; for (const b of [$('lang'), $('lang2')]) [b.lang, b.title, b.textContent] = [other[0], other[1], b === $('lang') ? other[1] : other[2]]; $('lang2').setAttribute('aria-label', other[1]); quiet(); say(noticed); $('problem').textContent = T(told); thumbs(); if (!$('check').hidden) checked(); 
}
$('lang').onclick = $('lang2').onclick = () => { const l = words.lang === 'he' ? 'en' : 'he'; try { localStorage.setItem(LANG, l); } catch { /* not allowed here */ } language(l); if ($('guide').hidden) return; if (busy || waits === null && turned < parts[at].moves.length) go(at, turned < parts[at].moves.length ? turned : 0); else { paint(); whole(); picture(); } };
let spoken = 'en'; try { spoken = localStorage.getItem(LANG) || spoken; } catch { /* not allowed here */ }
// Opened again: the first screen. A reload, or an address with a cube: that page, as it was.
const opened = location.hash, [what, given] = [location.hash.slice(1).split('=')[0], decodeURIComponent(location.hash).split('=')[1] || ''];
screen('photos'); language(spoken);
if (what === 'check') start.then(() => { const c = known && unpacked(given.slice(0, 54)); if (c) { const seen = known.seenAs(c.colours); check(seen, known.mend(seen, []), { hand: given.endsWith('.hand') }); } });
if (['ready', 'learn'].includes(what)) linked(opened);
if (what === 'cube') { const [c, at, ways] = given.split('.'); start.then(() => { if (!known || !unpacked(c)) return; const k = [own.last(), ...own.named(), ...own.recent()].find(k => k && begun(k) === c); begin({ ...(k || { from: 'bank', time: Date.now() }), ...(ways ? { method: METHOD, parts: waysFrom(c, ways), at: Math.floor((+at || 0) / 100), turned: (+at || 0) % 100 } : { method: 0, parts: [{ colours: c, way: own.way() }] }) }, false); }); }
if (what === 'hand') { const m = /^([WBOYGR-]{54})([0-5])$/.exec(given); if (m && !own.read(HAND)?.c) own.write(HAND, { c: Object.fromEntries(CELLS.map((id, i) => [id, m[1][i]]).filter(([, k]) => k !== '-')), side: +m[2], turned: false }); enter(); }
