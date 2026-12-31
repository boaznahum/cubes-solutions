// The page: photos, or a cube entered by hand -> check -> guiding. Everything runs in the browser.
import { onto, findFace, readFace } from './photos.js';
import { FAR, NAMES, reader } from './assemble.js';
import { CELLS } from './cube.js';
import { Drawing, painted } from './draw.js';
import { PAINT, lookIs } from './render.js';
import { scramble } from './scramble.js';
import { byColours, turnTo, upTo } from './hand.js';
import { engine } from './engine.js';
import { cornerName, dimmed, marks, page as pageOf, placeName, stepName } from './guide.js';
import { GUIDE, solvedFrom } from './solved.js';
import { T, page as words, turnPage } from './words.js';
import { VERSION } from './version.js';
import { ABOUT, NOTES } from './notes.js';
import { menu } from '../../shared/menu.js';
import { byHand } from '../../shared/byhand.js';
import { address, myCubes, row, store, trash } from '../../shared/cubes.js';
import { wayBack } from '../../shared/back.js';

const $ = id => document.getElementById(id), KEEP = 'bandaged-3x3-tiles', SCREENS = ['photos', 'tutorial', 'library', 'bank', 'mix', 'hand', 'corners', 'check', 'guide'];
$('version').textContent = VERSION; menu({ version: VERSION, notes: NOTES, ...ABOUT, hold: () => {} });
const screen = name => { if (['photos', 'library', 'tutorial'].includes(name)) address(''); SCREENS.forEach(s => { $(s).hidden = s !== name; }); $('lang').hidden = name !== 'photos'; $('name').hidden = !['photos', 'corners'].includes(name); say(''); scrollTo(0, 0); };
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
/** The photos that the text speaks of are brought on the screen, above the text that stays at its bottom. They keep their order: the text names them by number (#209). */
function toRed() {
  const red = [...$('thumbs').querySelectorAll('.bad')].map(e => e.getBoundingClientRect()); if (!red.length) return;
  const top = red[0].top - 8, hidden = red[red.length - 1].bottom + 8 - (innerHeight - $('problem').offsetHeight); scrollBy(0, top < 0 ? top : Math.max(0, Math.min(top, hidden)));
}
/** "photo 3", "photos 2 and 5", "photos 1, 2 and 5" */
const called = l => { const n = l.map(p => p.n); return n.length === 1 ? `photo ${n[0]}` : `photos ${n.slice(0, -1).join(', ')} and ${n[n.length - 1]}`; };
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
  const tell = t => { told = t; $('problem').textContent = T(t); toRed(); };
  const lost = photos.filter(p => !p.sure); if (lost.length) return tell(`Tap ${called(lost)} and show me the corners.`);
  if (photos.length < 6) return tell(photos.length ? `${6 - photos.length} more to go.` : '');
  if (photos.length > 6) return tell('There are more than six photos. Remove the extra ones with the trash icon.');
  busyWith('Analyzing your cube…', 1, true); const since = performance.now(); await new Promise(r => requestAnimationFrame(() => setTimeout(r)));      // on the screen before the work begins, and long enough to read
  await start; if (!known) return busyWith('');
  const r = known.assemble(photos.map(p => readFace(p.img, p.q))); await pause(Math.max(0, 600 - (performance.now() - since)));
  if (run !== look.run) return; busyWith(''); if ($('photos').hidden) return;
  if (r.error === 'twice') { r.photos.flat().forEach(i => { if (photos[i]) photos[i].again = 'The same face?'; }); thumbs(); return tell(`P${called(photos.filter(p => p.again)).slice(1)} seem to show the same face. Is it so? Then remove one and add the face that is missing. If not, take both again.`); }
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
  open = p; screen('corners'); $('corners').querySelector('h2').textContent = T(`Photo ${p.n}: Put the four dots on the corners of the face`);
  const c = $('big'); c.width = p.img.w; c.height = p.img.h; net(c, p, true);
  let held = -1;
  const at = e => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) * c.width / r.width, (e.clientY - r.top) * c.height / r.height]; };
  c.onpointerdown = e => { const [x, y] = at(e), d = p.q.map(q => Math.hypot(q[0] - x, q[1] - y)); held = d.indexOf(Math.min(...d)); c.setPointerCapture(e.pointerId); };
  c.onpointermove = e => { if (held < 0) return; p.q[held] = at(e); p.moved = true; net(c, p, true); };
  c.onpointerup = c.onpointercancel = () => { held = -1; };
}
$('cornersOk').onclick = () => { if (open.moved) { const f = findFace(open.img, open.q); if (f.sure) open.q = f.q; } const same = open.sure && !open.moved; open.sure = true; open.moved = false; screen('photos'); same && onward ? onward() : look(); };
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
$('no').onclick = () => (now.hand ? enter() : screen('photos'));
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
async function choose() {
  await start; if (!known) return;
  try { bank ||= await (await fetch('cubes.json')).json(); } catch { say('The cubes could not be loaded. Check your connection and try again.'); return; }
  screen('bank'); const cubes = bank.map(c => unpacked(c.colours));
  $('list').replaceChildren(...bank.map((c, i) => row(stepName(c.step, words.lang), caseOf(c), () => begin({ parts: [{ colours: c.colours, way: own.way() }], from: 'bank', at: 0, time: Date.now() }))));
  [...$('list').querySelectorAll('canvas')].forEach((e, i) => new Drawing(e, true).show(cubes[i]));
}
$('choose').onclick = choose;

// ---- 3. the guiding, for now without a voice: a page for each part of the solution, and its turns one by one
const drawing = new Drawing($('cube')); let mine = null, parts = [], at = 0, made = 0, moving = false;      // mine: the kept cube; at: the page; made: how many of its turns are made; k.at keeps both
const cubeNow = () => { const { before, moves } = parts[at]; return made ? before.copy().turn(moves.slice(0, made).join(' ')) : before.copy(); };
function guided() {      // what the page says, and the cube as it is now
  const p = parts[at], cube = cubeNow(), { title, lines, then } = pageOf(p, words.lang), total = parts.reduce((n, x) => n + x.moves.length, 0), done = parts.slice(0, at).reduce((n, x) => n + x.moves.length, 0) + made, last = at === parts.length - 1;
  $('title').textContent = title; $('told').replaceChildren(...written(made && made === p.moves.length ? then : lines)); $('count').textContent = `${done}/${total}`; $('count').setAttribute('aria-label', T(`Turn ${done} of ${total}`)); document.querySelectorAll('[data-way]').forEach(b => b.setAttribute('aria-pressed', b.dataset.way === wayNow()));
  $('moves').className = p.moves.length > 10 ? 'many' : ''; $('moves').replaceChildren(...p.moves.map((m, i) => { const e = document.createElement('span'); e.textContent = m; e.className = i < made ? 'was' : i === made ? 'now' : ''; return e; }));
  $('back').disabled = !at && !made; $('next').textContent = T(last ? 'Home' : 'Next'); $('rest').disabled = made >= p.moves.length; drawing.show(dimmed(p, cube, known.E), marks(p, cube, known.E, made));
}
/** The sentences as they stand on the page, each with its label */
const written = lines => lines.map(([name, t]) => { const e = document.createElement('p'); if (name) { const b = document.createElement('b'); b.textContent = `${name}: `; e.append(b); } e.append(t); return e; });
// The way: parts[0] of a kept cube has its colours and the way it began with; each change after it: {way, from: so many pages stay}. METHOD: pages are counted as this version counts them; a cube kept by an older one begins at its first page
const METHOD = 2, wayNow = () => mine.parts[mine.parts.length - 1].way;
const afterPage = p => (p.moves.length ? p.before.copy().turn(p.moves.join(' ')) : p.before);
function pagesOf(cube, ways) {
  let all = known.E.solve(cube, ways[0].way);
  for (const { way, from } of ways.slice(1)) { const was = all.slice(0, from), more = known.E.solve(from ? afterPage(was[from - 1]) : cube, way), there = p => p.kind === 'begin' && was.some(q => q.kind === 'begin' && q.stage === p.stage && q.sub === p.sub); all = [...was, ...more.filter(p => !there(p))]; }
  return all;
}
/** The other way: from this page on, or from the next one if this one is begun */
document.querySelectorAll('[data-way]').forEach(b => { b.onclick = () => {
  const { way } = b.dataset; if (way === wayNow()) return; halt(); const from = at + (made ? 1 : 0), [first, ...rest] = mine.parts;
  mine = { ...mine, parts: from ? [first, ...rest.filter(p => p.from < from), { way, from }] : [{ ...first, way }] }; parts = pagesOf(unpacked(first.colours), mine.parts); kept(); guided();
}; });
const waysText = l => l.map(p => p.way[0] + (p.from ?? '')).join('-'), waysFrom = (colours, t) => t.split('-').map((x, i) => ({ way: x[0] === 'a' ? 'advanced' : 'beginner', ...(i ? { from: +x.slice(1) } : { colours }) }));
function kept() { mine = { ...mine, method: METHOD, at: at * 100 + made }; own.save(mine); address(`cube=${mine.parts[0].colours}.${mine.at}.${waysText(mine.parts)}`); }
function halt() { drawing.stop(); moving = false; }
/** One turn is played; a tap while it turns: at once to its end. */
async function turnOn(all) {
  const p = parts[at];
  do {
    const cube = cubeNow(), m = p.moves[made]; made++; kept(); moving = true; $('moves').children[made - 1].className = 'now';
    if (!await drawing.play(dimmed(p, cube, known.E), [m], marks(p, cube, known.E, 1), all ? 1.6 : 1)) return; moving = false; guided();
  } while (all && made < p.moves.length);
}
$('next').onclick = () => {
  if (moving) { halt(); return guided(); }
  if (made < parts[at].moves.length) return turnOn(false);
  if (at === parts.length - 1) return $('restart').click();
  at++; made = 0; kept(); guided();
};
$('rest').onclick = () => { if (moving) halt(); if (made < parts[at].moves.length) turnOn(true); else guided(); };
$('back').onclick = () => { halt(); if (made) made--; else if (at) { at--; made = parts[at].moves.length; } kept(); guided(); };
$('restart').onclick = () => { halt(); screen('photos'); };
/** k: a kept cube, or a new one. fresh: not after a reload */
async function begin(k, fresh = true) {
  await start; const cube = known && unpacked(begun(k)); if (!cube) return screen('photos');
  if (fresh) opener.opened(); halt(); mine = { ...k, id: k.id || own.idFor(k) }; if (mine.method !== METHOD) Object.assign(mine, { at: 0, parts: [{ colours: begun(k), way: k.parts[k.parts.length - 1].way || 'beginner' }] }); parts = pagesOf(cube, mine.parts); at = Math.floor((mine.at || 0) / 100); made = (mine.at || 0) % 100;
  if (!parts[at] || made > parts[at].moves.length || at === parts.length - 1) at = made = 0;
  screen('guide'); kept(); guided();
}
const opener = wayBack({ key: KEEP, screens: SCREENS, screen, halt, opens: { bank: choose, library: () => $('mine').click(), mix: () => (mixed ? screen('mix') : false), check: () => { if (!now) return false; screen('check'); checked(); } } });
$('tutorialLink').onclick = () => screen('tutorial');
$('tutorialBack').onclick = $('mixBack').onclick = $('bankBack').onclick = $('mineBack').onclick = () => screen('photos');

// ---- the language: kept for the next visit
const LANG = KEEP + '-lang';
function language(l) {
  turnPage(l); $('lang').textContent = l === 'he' ? 'English' : 'עברית'; $('lang').lang = l === 'he' ? 'en' : 'he'; say(noticed); $('problem').textContent = T(told); thumbs(); if (!$('check').hidden) checked(); if (!$('guide').hidden) guided();
}
$('lang').onclick = () => { const l = words.lang === 'he' ? 'en' : 'he'; try { localStorage.setItem(LANG, l); } catch { /* not allowed here */ } language(l); };
let spoken = 'en'; try { spoken = localStorage.getItem(LANG) || spoken; } catch { /* not allowed here */ }
// Opened again: the first screen. A reload, or an address with a cube: that page, as it was.
const [what, given] = [location.hash.slice(1).split('=')[0], decodeURIComponent(location.hash).split('=')[1] || ''];
screen('photos'); language(spoken);
if (what === 'check') start.then(() => { const c = known && unpacked(given.slice(0, 54)); if (c) { const seen = known.seenAs(c.colours); check(seen, known.mend(seen, []), { hand: given.endsWith('.hand') }); } });
if (what === 'cube') { const [c, at, ways] = given.split('.'); start.then(() => { if (!known || !unpacked(c)) return; const k = [own.last(), ...own.named(), ...own.recent()].find(k => k && begun(k) === c); begin({ ...(k || { from: 'bank', time: Date.now() }), ...(ways ? { method: METHOD, parts: waysFrom(c, ways), at: +at || 0 } : { method: 0, parts: [{ colours: c, way: own.way() }] }) }, false); }); }
if (what === 'hand') { const m = /^([WBOYGR-]{54})([0-5])$/.exec(given); if (m && !own.read(HAND)?.c) own.write(HAND, { c: Object.fromEntries(CELLS.map((id, i) => [id, m[1][i]]).filter(([, k]) => k !== '-')), side: +m[2], turned: false }); enter(); }
