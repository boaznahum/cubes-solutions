// The page: photos -> check -> guiding. Everything runs in the browser.
import { answer, reason, solvable } from './analyse.js';
import { scramble } from './scramble.js';
import { onto, findFace, readFace } from './photos.js';
import { assemble, fits, judge, NAMES, yellowDone } from './assemble.js';
import { readLater, readPage } from './page.js';
import { KNOWN, KNOWN34, mark } from './recipe.js';
import { changed, history, isWay, SAY, script, starts, wayAt } from './guide.js';
import { CELLS, Cube, beside, moved, UP, yellowLayer } from './cube.js';
import { Drawing, flat, HEX } from './draw.js';
import { LOADING, Voice } from '../../shared/voice.js';
import { PACE, timeFor } from './pace.js';
import { about, packed, ready } from './bank.js';
import * as mine from './mine.js';
import { VERSION } from './version.js';
import { ABOUT, NOTES } from './notes.js';
import { menu } from '../../shared/menu.js';
import { none } from '../../shared/none.js';
import { byHand } from '../../shared/byhand.js';
import { HAND_WORDS } from './hehand.js';
import { CENTRES, SIDES, check as sound, cubes as canBe, drawnTiles, heldAt, tilesOf, turnTo as turnOfSide, upTo } from './hand.js';
import { FIRST } from './layers.js';
import { lang, setLang, show, T } from './words.js';

const $ = id => document.getElementById(id), KEEP = 'bandaged-step2';
/** A text on the page: written here in English, shown in the reader's language, and again when the language changes. */
const put = (el, text) => { el.dataset.en = text; el.textContent = show(text); };
const SCREENS = ['photos', 'library', 'bank', 'mix', 'hand', 'corners', 'which', 'none', 'check', 'lost', 'guide'];
const screen = name => { if (['photos', 'library'].includes(name)) address(''); SCREENS.forEach(s => { $(s).hidden = s !== name; }); $('tools').hidden = name !== 'guide'; $('lang').hidden = name !== 'photos'; const full = name === 'guide' || ['lost', 'which', 'none'].includes(name); $('name').hidden = full || name === 'hand'; document.querySelector('main').classList.toggle('guiding', full); scrollTo(0, 0); };
$('version').textContent = VERSION;
const say = t => { put($('notice'), t); $('notice').hidden = !t; };

// ---- the guide's page: the only place the cases come from
let cases = null, later = null;                                   // step 2; steps 1 and 3 to 6 (null: only step 2; without step 1 the yellow layer must be done)
const file = name => fetch('../../guides/bandaged-5x5/' + name, { cache: 'no-cache' }).then(r => { if (!r.ok) throw new Error(r.status); return r.text(); });
const page = Promise.all([file('index.html'), file('algs.json').catch(() => ''), file('../beginner-3x3/index.html').catch(() => '')]).then(([html, algs, three]) => {
  const p = readPage(html);
  for (const read of [...[[6, 1], [5, 1], [6, 2], [5, 2]].map(l => () => readLater(html, JSON.parse(algs), three.slice(), ...l)), () => readLater(html, JSON.parse(algs))]) try { later = later || read(); } catch { /* then without its last step */ }
  if (!later || !later[6]) say(!later ? 'Steps 3 and 4 could not be read from the guide. This page stops after step 2.' : later[5] ? 'Step 6 could not be read from the guide. This page stops after step 5.' : 'Step 5 could not be read from the guide. This page stops after step 4.');
  else if (!later[1]) say('Step 1 could not be read from the guide. This page starts with step 2.');
  cases = p.cases;
  if (mark(p.recipe) !== KNOWN || later && Object.keys(later.words).some(n => mark(later.words[n]) !== KNOWN34[n])) say('The recipe in the guide has changed. This page may not follow it yet.');
}).catch(() => say('The guide could not be read. Check your connection and open the page again.'));

// ---- 1. photos
let photos = [], open = null, read = null;                          // photo: {img, small, q, sure}
async function add(file) {
  const im = new Image(), url = URL.createObjectURL(file);
  im.src = url;
  try { await im.decode(); } catch { throw new Error(`${file.name}: this browser can't open the photo. Use a JPG or PNG.`); } finally { URL.revokeObjectURL(url); }
  const c = document.createElement('canvas'), k = Math.min(1, 900 / Math.min(im.width, im.height));
  c.width = Math.round(im.width * k); c.height = Math.round(im.height * k);
  const g = c.getContext('2d', { willReadFrequently: true });
  g.drawImage(im, 0, 0, c.width, c.height);
  const p = { small: c, img: { data: g.getImageData(0, 0, c.width, c.height).data, w: c.width, h: c.height } };
  await new Promise(r => setTimeout(r, 20));
  Object.assign(p, findFace(p.img));
  photos.push(p);
}
function thumbs() {
  $('thumbs').replaceChildren(...photos.map((p, i) => {
    const b = document.createElement('button'), c = document.createElement('canvas'), s = document.createElement('span');
    c.width = 240; c.height = Math.round(240 * p.img.h / p.img.w);
    net(c, p); const found = p.sure ? 'Found' : 'Tap: show the corners'; put(s, found);
    b.className = p.sure ? '' : 'bad'; b.setAttribute('aria-label', show(`Photo ${i + 1}: ${found}`)); b.append(c, s); b.onclick = () => corners(p);
    return b;
  }), ...Array.from({ length: coming }, () => { const e = document.createElement('i'); e.setAttribute('aria-hidden', 'true'); return e; }));
}
/** The line that stays at the bottom of the screen while photos are read, with an empty place for each photo that is still to come (#61). */
let coming = 0;
/** The phone may empty every canvas while the page is in the background, and the camera sends it there. Back in the page the photos are put back from what was read (#196); the drawn cubes: draw.js. */
function photosBack() {
  if (document.hidden) return;
  photos.forEach((p, i) => { p.small.getContext('2d').putImageData(new ImageData(p.img.data, p.img.w, p.img.h), 0, 0); const c = $('thumbs').children[i]?.querySelector('canvas'); if (c) net(c, p); });
  if (open && photos.includes(open)) net($('big'), open, true);
}
document.addEventListener('visibilitychange', photosBack); addEventListener('pageshow', photosBack);
function busyWith(text, part = 0) { const e = $('problem'); put(e, text); e.classList.toggle('busy', !!text); e.style.setProperty('--part', `${Math.round(part * 100)}%`); }
for (const id of ['files', 'shot']) if ('oncancel' in $(id)) {      // the phone may need some seconds before it gives the photos to the page
  $(id).addEventListener('click', () => busyWith('Waiting for your photos…')); $(id).addEventListener('cancel', () => { busyWith(''); if (!first) look(); });
}
function net(c, p, dots) {
  const g = c.getContext('2d'), k = c.width / p.img.w;
  g.drawImage(p.small, 0, 0, c.width, c.height);
  g.strokeStyle = p.sure || dots ? '#00e08a' : '#ff4d4d'; g.lineWidth = Math.max(2, c.width / 160);
  for (let i = 0; i < 6; i++) for (const [a, b] of [[[i / 5, 0], [i / 5, 1]], [[0, i / 5], [1, i / 5]]]) { g.beginPath(); g.moveTo(...onto(p.q, ...a).map(v => v * k)); g.lineTo(...onto(p.q, ...b).map(v => v * k)); g.stroke(); }
  if (dots) for (const [x, y] of p.q) { g.beginPath(); g.arc(x * k, y * k, c.width / 28, 0, 7); g.fillStyle = 'rgba(0,224,138,.45)'; g.fill(); g.stroke(); }
}
// #71: the pages after the photos: the questions "Which one is your cube?", and "Is this your cube?". Back: one page back. A page that was left is as it was when the reader comes again
let first = null, now = null;                                                  // {show, from: the page before it, next: {what was tapped: the page after it}}; first: "Go on" at the photos leads there; null: the photos have changed, or don't fit
const turnTo = p => { now = p; p.show(); };
function onward(key, show) { const from = now, p = from?.next[key] || { from, next: {}, show }; if (from) from.next[key] = p; else if (settled) first = p; $('goOn').hidden = !first; turnTo(p); }
const goBack = () => { const p = now?.from; now = p || null; if (p) p.show(); else screen('photos'); };
$('goOn').onclick = () => turnTo(first);

// #67: the cube is solved once before "Yes, start". A sand clock, long enough to be read; the photos that change meanwhile start it anew (looking)
let looking = 0;
const ANALYSING = 'Analyzing your cube…', pause = ms => new Promise(r => setTimeout(r, ms));
async function analyse(cubes) {
  const t0 = performance.now(); await page; await pause(60);
  if (cases && later) for (const c of cubes) { solvable(c, cases, later); if (performance.now() - t0 > 4000) break; await pause(0); }      // (more than one: what isn't solved in time stays in the choice)
  await pause(700 - (performance.now() - t0));
}
async function look() {
  const mine = ++looking; $('problem').classList.remove('clock'); first = now = null; $('goOn').hidden = true;
  thumbs();
  put($('problem'), '');
  if (photos.length < 6) { if (photos.length) put($('problem'), photos.some(p => !p.sure) ? 'Tap the red photos and show me the corners.' : `${6 - photos.length} more to go.`); return; }
  if (photos.length > 6) { put($('problem'), 'There are more than six photos. Tap the extra ones and remove them.'); return; }
  if (photos.some(p => !p.sure)) { put($('problem'), 'Tap the red photos and show me the corners.'); return; }
  read = assemble(photos.map(p => readFace(p.img, p.q)));
  if (read.error) { const l = a => a.map(c => NAMES[c]).join(' and '); put($('problem'), `Two photos show the ${l(read.twice)} face, and the ${l(read.missing)} face is missing. The middle square tells which face it is. Remove one and add the other.`); return; }
  if (read.badTiles) { put($('problem'), "The six photos don't fit together. Take them again: straight above, sharp, without a strong shadow or reflection. Don't turn any layer between photos."); return; }
  busyWith(ANALYSING); $('problem').classList.add('clock');
  await analyse(judge(read.cube).unsure ? [] : fits(read.cube));
  if (mine !== looking) return;
  busyWith(''); $('problem').classList.remove('clock');
  const { moved } = read; settled = new Set(); ask(read.cube, (cube, key) => check(cube, null, moved, key), '');
}

// ---- "Which one is your cube?": the photos can fit more than one, as after step 2, when the whole edge of the yellow face is yellow. Never choose for the reader (#53)
let settled = null;                                                            // the faces that the reader has compared; null: this cube isn't from photos
/** list: the cubes to choose from, when they don't come from photos but from squares entered by hand (#203) */
function ask(cube, done, key, list = null) {
  const on = (c, f) => { const long = c.long(); return CELLS.filter(id => id[0] === f).map(id => c.colours[id] + (long[id] || '')).join(); };
  const fit = (list || fits(cube)).filter(c => [...settled].every(f => on(c, f) === on(cube, f))), can = judge(cube).unsure ? [] : fit.filter(c => answer(c) !== false);      // what can't be solved isn't offered (#67)
  const all = can.length ? can : fit, f = [...'UDFBRL'].find(f => new Set(all.map(c => on(c, f))).size > 1);
  if (!f) { done(all[0] || cube, key); return; }
  const seen = new Set(settled); onward(key, () => { settled = new Set(seen); question(cube, done, all, f, on, list); });
}
function question(cube, done, all, f, on, list) {
  if (byHandNow !== !!list) { byHandNow = !!list; document.documentElement.lang += ''; }      // the words of the page are written anew when the language is set (shared/none.js)
  // how to hold it: by the middle square, the colour of a face; the tiles next to it can have any colours. Where they are all of another colour, a layer is turned, and a warning says so (#64)
  const near = beside(f, 'bottom'), name = NAMES[cube.colours[f + '33']], middle = cube.colours[near[0][0] + '33'], tiles = new Set([0, 2, 4].map(k => cube.colours[near[k]]));
  asked = [name, NAMES[middle]]; put($('whichHow'), `Look straight at the ${name} face, and keep the face with the ${NAMES[middle]} middle square at the bottom. Tap the picture that looks the same.`);
  $('whichTurned').hidden = tiles.size > 1 || tiles.has(middle); put($('whichTurned'), `Careful: the layers at the ${name} face are turned. Go by the middle squares, not by the tiles.`);
  $('whichWrong').hidden = !judge(cube).unsure || !!read?.moved; screen('which');
  $('faces').replaceChildren(...all.filter((c, i) => all.findIndex(d => on(d, f) === on(c, f)) === i).map((c, i) => {
    const b = document.createElement('button'), e = document.createElement('canvas'); b.setAttribute('aria-label', show(`Picture ${i + 1}`)); b.append(e); b.onclick = () => { settled.add(f); ask(c, done, String(i), list); };
    requestAnimationFrame(() => flat(e, c, f)); return b;
  })); fitting();
}
$('whichBack').onclick = goBack;
let byHandNow = false;                                                           // the question is about a cube that was entered by hand
let asked = ['yellow', 'blue'];                                                  // the face to look at in the question that is asked now, and the middle square at the bottom

// ---- "Is this your cube?": a square that was read wrong gets its right colour with a tap
const view = new Drawing($('checkCube'));
let picked = null, mended = false, was = null, own = false, entered = false;                    // picked: the square that was tapped; mended: a colour was changed here; was: the kept cube that it is about, if it comes from the guiding or was saved here (own); entered: the cube was entered by hand (#188)
function check(cube, about = null, moved = false, key, hand = false) { opened({ read: { ...judge(cube), cube: cube.copy(), moved }, mended: false, was: about, own: false, entered: hand }, key); }
/** This page, on the way from the photos. It keeps what the reader changes on it. */
function opened(state, key = '') {
  const seen = settled && new Set(settled);
  onward(key, () => { ({ read, mended, was, own, entered } = state); settled = seen && new Set(seen); picked = null; naming1(false); screen('check'); checked(); }); now.keep = () => { state = { read, mended, was, own, entered }; };
}
/** The cube on this page is another one now: a colour put right, a face turned. */
function change(cube) {
  if (entered) cube = new Cube(cube.colours, tilesOf(cube.colours) || cube.tiles);      // where the long tiles lie is known only from the colours
  const here = now, go = (cube, key) => { read = judge(cube); picked = null; if (entered) follow(); if (own) { mine.becomes(was, chosen()); was = chosen(); } if (now === here) checked(); else opened({ read, mended, was, own, entered }, key); };
  if (settled && !judge(cube).unsure) ask(cube, go, packed(cube)); else go(cube);
}
function checked() {
  const long = read.cube.long(), of = id => (long[id] ? [id, long[id]].sort().join(' ') : id), up = read.cube.look().every(t => UP.includes(t)), many = Object.keys(NAMES).filter(c => read.counts[c] !== 25);
  // the yellow layer: done; or hard to read, and the reader knows better than the photos (nearly); or not done: step 1 begins, when its pieces are read right
  const from1 = !read.yellow && !read.nearly, open1 = from1 && !(read.first && later?.[1]);
  // can it be solved? Not known yet: the sand clock, and this page again with the answer (#67). Without the guide's later steps nobody knows
  const mine = ++looking, can = open1 || !cases || !later ? true : answer(chosen()), stop = open1 || !can;
  if (can === undefined) analyse([chosen()]).then(() => { if (mine === looking && !$('check').hidden) checked(); });
  const told = from1 && read.first && !later?.[1] ? [`In these photos the ${FIRST}, isn't done yet: the picture shows what I read. Finish step 1 first, then take new photos. If the picture is wrong, tap the wrong squares.`]
    : read.moved && stop ? ["Some stickers seem to be in wrong places. Like this, the cube can't be solved.",      // (the photos were clear: the cube itself is wrong (#15). After the first colour that is put right: the other words)
      read.odd.length ? "Pink frames: at least one of these stickers is in a wrong place. Is one of them different on your cube? Tap it." : 'Is a sticker different on your cube? Tap it.']
    : can === false && !read.unsure ? reason(fits(read.cube))?.map(t => (entered ? t.replace('take new photos', 'enter it again') : t)) || ["This cube can't be solved: at least one square is wrong. Compare, and tap the wrong ones.", 'Is every square right? Then a piece of your cube was twisted or put in wrongly.']
    : [open1 || can === false ? 'Some squares were hard to read. Tap the wrong ones, then we can start.' : from1 ? (read.unsure ? `The ${FIRST}, isn't done yet, so we begin with step 1. Some small squares were hard to read, and later they matter. Compare, and tap the wrong ones.` : `The ${FIRST}, isn't done yet, so we begin with step 1.`)
      : !read.yellow ? `Some small squares were hard to read, also in the ${FIRST}. If yours is done and the long tiles match, go on.`
      : !read.unsure ? (mended ? 'Now all squares fit together.' : '') : up ? 'Some small squares were hard to read, and from step 3 on they matter. Compare, and tap the wrong ones.'
        : 'Some small squares were hard to read. Step 2 needs only the long tiles, but step 4 needs every square: compare, and tap the wrong ones.',
    read.odd.length ? 'Pink frames: at least one of these squares is wrong.' : read.unsure && many.length ? `There must be 25 squares of each colour. Now: ${many.map(c => `${read.counts[c]} ${NAMES[c]}`).join(', ')}.` : ''];
  $('warn').replaceChildren(...(can === undefined ? [ANALYSING] : told).filter(Boolean).map(t => { const p = document.createElement('span'); put(p, t); return p; }));
  $('warn').className = can === undefined ? 'clock' : read.unsure || stop || read.nearly ? '' : 'good';
  const front = read.cube.colours.F33, above = new Set(beside('U', 'bottom').map(id => read.cube.colours[id])), [over] = above;      // the whole yellow layer turned: what is in front is not clear
  put($('hold'), above.size === 1 && over !== front ? `The yellow face on top. In front the ${NAMES[front]} middle square, with ${NAMES[over]} tiles above it.` : `The yellow face on top, the ${NAMES[front]} face in front.`);
  $('yes').hidden = $('save').hidden = can === undefined ? $('yes').hidden : stop; $('yes').disabled = $('save').disabled = stop;      // (while it is analysed the buttons stay in their places)
  const there = !stop && !!inList(); $('save').querySelector('svg').toggleAttribute('hidden', !there); $('save').setAttribute('aria-label', show(there ? 'Saved' : 'Save')); $('save').title = there ? show('Change the name') : '';
  now?.keep?.(); if (entered) address(`check=${packed(read.cube)};${read.cube.tiles.map(t => t.join('-')).join('.')}`);
  view.show(read.cube, picked ? [{ place: of(picked), colour: 'cyan', only: true }] : [...new Set(read.odd.map(of))].map(place => ({ place, colour: 'orange', only: true })));
  $('palette').hidden = !picked;
  $('palette').replaceChildren(...Object.keys(NAMES).map(c => {
    const b = document.createElement('button'); b.style.background = HEX[c]; b.dataset.colour = c; b.setAttribute('aria-label', show(NAMES[c])); b.setAttribute('aria-pressed', !!picked && read.cube.colours[picked] === c);
    b.onclick = () => { const cube = read.cube.copy(); for (const id of of(picked).split(' ')) cube.colours[id] = c; mended = true; change(cube); };
    return b;
  }));
}
$('checkCube').onclick = e => { const id = view.squareAt(e.offsetX, e.offsetY); picked = id && id.slice(1) !== '33' ? id : null; checked(); };      // (a middle square is never wrong: it names the face)
$('files').onchange = $('shot').onchange = async e => {
  const files = [...e.target.files], bad = [];
  e.target.value = '';
  for (const [i, f] of files.entries()) { coming = files.length - i; busyWith(`Reading photo ${i + 1} of ${files.length}…`, i / files.length); thumbs(); await new Promise(r => setTimeout(r, 20)); try { await add(f); } catch (x) { bad.push(x.message); } }
  coming = 0; busyWith(''); look();
  if (bad.length) { delete $('problem').dataset.en; $('problem').textContent = bad.map(show).join(' '); }
};
function corners(p) {
  open = p; screen('corners');
  const c = $('big'); c.width = p.img.w; c.height = p.img.h; net(c, p, true);
  let held = -1;
  const at = e => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) * c.width / r.width, (e.clientY - r.top) * c.height / r.height]; };
  c.onpointerdown = e => { const [x, y] = at(e), d = p.q.map(q => Math.hypot(q[0] - x, q[1] - y)); held = d.indexOf(Math.min(...d)); c.setPointerCapture(e.pointerId); };
  c.onpointermove = e => { if (held < 0) return; p.q[held] = at(e); p.moved = true; net(c, p, true); };
  c.onpointerup = c.onpointercancel = () => { held = -1; };
}
$('cornersOk').onclick = () => { if (first && !open.moved) { turnTo(first); return; } if (open.moved) { const f = findFace(open.img, open.q); if (f.sure) open.q = f.q; } open.sure = true; open.moved = false; screen('photos'); look(); };
$('remove').onclick = () => { photos = photos.filter(p => p !== open); screen('photos'); look(); };
$('no').onclick = () => { if (steps.length && !settled && !entered) screen('guide'); else goBack(); };      // ("Put the colours right" in the guiding: back there)
/** The cube that "Yes, start" starts and "Save" keeps. */
const chosen = () => (!read.nearly ? read.cube : yellowDone(read.cube));
/** It in "My cubes", also before it is started (#52). */
const inList = () => mine.find(chosen()) || was && mine.find(was);
function naming1(form) { const row = $('no').parentNode; if (row.nextElementSibling) row.nextElementSibling.remove(); row.hidden = !!form; if (form) { row.after(form); form.ready(); } }
$('save').onclick = () => {
  const k = inList(), plain = show(`Cube ${k ? k.n : mine.number()}`), back = () => { naming1(false); checked(); $('save').focus(); };
  naming1(nameForm(k?.name || plain, name => {
    const cube = chosen(); if (was) mine.becomes(was, cube); was = cube; own = true;
    mine.call({ colours: cube.colours, tiles: cube.tiles, from: entered ? 'hand' : 'photos', way: wayNow(), at: 0, look: null, sound: voice.on }, name === plain ? undefined : name); back();
  }, back));
};
// a ready cube instead of photos: the list tells what each needs, solved now by the guide's cases
let bank = null;
$('choose').onclick = async () => {
  await page;
  if (!cases) return;
  try { bank = bank || await (await fetch('cubes.json')).json(); } catch { say('The cubes could not be loaded. Check your connection and try again.'); return; }
  screen('bank');
  $('list').replaceChildren(...bank.filter(c => later?.[1] || yellowLayer(ready(c))).map(c => {
    const cube = ready(c), a = about(cube, cases, later), b = document.createElement('button'), pic = document.createElement('canvas'), text = document.createElement('span'), name = document.createElement('b'), info = document.createElement('span'), chips = document.createElement('span');
    name.textContent = show(c.name); info.textContent = show(a.part === 2 ? `${a.down} tiles not in place · ${a.used.length} cases to play` : `Starts with step ${a.part} · ${a.used.length} case${a.used.length > 1 ? 's' : ''} to play`); chips.className = 'chips';
    for (const { colour, cases: n } of a.colours) { const e = document.createElement('i'); e.className = colour; e.textContent = show(`${colour} ${n.join(', ')}`); chips.append(e); }
    pic.setAttribute('aria-hidden', 'true'); text.append(name, info, chips); b.append(pic, text); b.onclick = () => begin(cube, 'bank');
    return b;
  }));
  [...$('list').querySelectorAll('canvas')].forEach((e, i) => new Drawing(e).show(ready(bank[i])));
};
$('bankBack').onclick = $('mixBack').onclick = () => screen('photos');
// ---- a scrambled cube: the moves for a solved one (#76). Shown only after the app has solved it itself, to the end
let mixed = null, mixing = 0;
async function mix() {
  const mine = ++mixing, wait = on => { $('mixNew').disabled = $('mixGo').disabled = on; $('mixMoves').className = on ? 'clock' : ''; };
  wait(true); put($('mixMoves'), 'Scrambling…'); $('mixCube').style.visibility = 'hidden'; let one;
  do { await pause(30); one = scramble(); } while (mine === mixing && !solvable(one.cube, cases, later));
  if (mine !== mixing) return;
  mixed = one.cube; delete $('mixMoves').dataset.en; $('mixCube').style.visibility = ''; new Drawing($('mixCube')).show(mixed);
  $('mixMoves').replaceChildren(...Array.from({ length: one.moves.length / 4 }, (_, i) => { const e = document.createElement('span'); e.textContent = one.moves.slice(4 * i, 4 * i + 4).join(' '); return e; }));
  wait(false);
}
$('scramble').onclick = async () => { await page; if (!cases) return; if (!later?.[1]) { say('Step 1 could not be read from the guide. This page starts with step 2.'); return; } screen('mix'); mix(); };
$('mixNew').onclick = mix;
$('mixGo').onclick = () => begin(mixed, 'scramble');
$('yes').onclick = () => { const cube = chosen(); if (was) mine.becomes(was, cube); if (entered) mine.setHand({}); begin(cube, entered ? 'hand' : 'photos'); };

// ---- or entered by hand, colour by colour (#188). What is there is kept until the guiding starts with it; it is in the address too, for a browser that keeps nothing.
const handView = new Map(), COLOURS = Object.fromEntries([...'YWBGRO'].map(c => [c, [HEX[c], NAMES[c]]]));
const heldAs = (c, side) => new Cube(Object.fromEntries(CELLS.map(id => [id, c[id] || 'grey'])), drawnTiles(c)).turn(upTo(side));
const byhand = byHand({ section: $('hand'), colours: COLOURS, many: 25, sides: SIDES, given: CENTRES, check: sound, T, leave: () => { now = null; screen('photos'); },
  draw(el, c, side, wrong, turn) {      // small, without the hidden faces: each side is on the page anyway
    if (!handView.has(el)) handView.set(el, new Drawing(el, true)); const d = handView.get(el), cube = heldAs(c, side), at = heldAt(side), long = cube.long(), marks = CELLS.filter(id => wrong.includes(at[id]) && !(long[id] < id)).map(id => ({ place: long[id] ? `${id} ${long[id]}` : id, colour: 'orange', only: true }));
    d.stop(); if (turn) d.play(heldAs(c, side - 1), [turnOfSide(side)]).then(done => done && d.show(cube, marks)); else d.show(cube, marks);
  },
  keep: k => { mine.setHand({ ...k, time: Date.now() }); address('hand=' + CELLS.map(id => k.c[id] || '-').join('') + k.side); },
  done: c => { const all = canBe(c); settled = new Set(); now = handPage(); ask(all[0], (cube, key) => { settled = null; check(cube, null, false, key, true); follow(); }, '', all); } });
/** The page by hand, as the one before "Is this your cube?": Back leads there. */
const handPage = () => ({ from: null, next: {}, show: () => enter() });
const enter = () => { screen('hand'); byhand.open(mine.hand()); };
/** A square was put right at "Is this your cube?": the page by hand has it too, and one tap back takes it back (#189). The same for sides that were entered some other way round (#203): there they are as in the picture now. */
function follow() {
  const k = mine.hand(), c = read.cube.colours, changed = Object.fromEntries(CELLS.filter(id => k.c && k.c[id] !== c[id]).map(id => [id, k.c[id] || null])), side = k.side ?? SIDES.length - 1;
  mine.setHand({ c: { ...c }, side, turned: false, past: [...(k.past || []), ...(Object.keys(changed).length ? [{ side, was: changed }] : [])], time: Date.now() });
}
$('byHand').onclick = enter;

// ---- 2. guiding
const drawing = new Drawing($('cube')), voice = new Voice(line);
let start = null, from = 'photos', steps = [], at = 0, way = 'learn', busy = false, jumped = -1;      // jumped: where the button to the next step went last
const lookOf = s => `${s.title} ${packed(s.after)}`;
/** A cube that was kept before 2026-12-25 has all squares by name. */
const lookNow = t => { try { const [title, c] = JSON.parse(t); return `${title} ${packed({ colours: c })}`; } catch { return t; } };
const kept = mine.last, keep = () => { mine.save({ colours: start.colours, tiles: start.tiles, from, way, at, look: lookOf(steps[at]), sound: voice.on }); address('cube=' + short()); };
// The page's address carries the cube too (after #: it is never sent anywhere), so that a reload goes on with it, also where the browser keeps nothing.
const address = t => { try { window.history.replaceState(null, '', location.pathname + location.search + (t && '#' + t)); } catch { /* not allowed here */ } };
const sum = t => { let h = 0; for (const c of t) h = h * 31 + c.charCodeAt(0) | 0; return (h >>> 0).toString(36); };
const short = () => [from, way, at, sum(lookOf(steps[at])), voice.on ? 1 : 0, packed(start), start.tiles.map(t => t.join('-')).join('.')].join(';');
function long(t) {
  const [source, way, at, look, sound, colours, tiles] = t.split(';'), l = (tiles || '').split('.');
  if (!['photos', 'hand', 'bank', 'scramble'].includes(source) || !isWay(way) || !/^[WYBRGO]{150}$/.test(colours) || !l.every(t => /^([FRBLUD])[1-5]{2}-\1[1-5]{2}$/.test(t))) return null;
  const c = ready({ colours, tiles: l.join(' ') });
  return { colours: c.colours, tiles: c.tiles, from: source, way, at: +at, sum: look, sound: sound === '1' };
}
/** Turns were made in this case already: then the other way begins after it, or the cube on the page would be an older one than the cube in the hand (#56). */
const inside = () => { const r = steps[at]?.round || 0; return steps.slice(steps.findIndex(s => s.round === r), at + 1).some(s => s.turn.length); };
const wayNow = () => wayAt(way, (steps[at]?.round || 0) + inside());           // step by step or advanced: what the buttons show
/** The step where a kept cube goes on. The app may have changed since: then the step that looks the same. */
const stepOf = (k, l = steps) => { const all = l.map(lookOf), look = k.look && lookNow(k.look), same = t => (look ? t === look : !k.sum || sum(t) === k.sum); return all[k.at] && same(all[k.at]) ? k.at : Math.max(0, all.findIndex(same)); };

/** last: a kept cube, to go on with. still: after a reload; the page may not play a sound before a tap. */
async function begin(cube, source = 'photos', last = null, still = false) {
  if (still) addEventListener('click', () => voice.unlock(), { once: true, capture: true }); else voice.unlock();
  await page;
  if (!cases) return;
  if (!last) way = wayNow();
  start = cube; from = source; steps = script(start, cases, way, from, later); jumped = -1; at = last ? stepOf(last) : 0;
  screen('guide');
  if (still) { keep(); halt(); line('Press Next to go on.'); } else go(at);
}
// ---- my cubes: each goes on where the reader left it
async function library() {
  await page;
  if (!cases) return;
  const all = mine.list().map(k => ({ k, name: k.name || `Cube ${k.n}`, own: k.name }));
  const rows = all.flatMap(c => { try { const l = script(new Cube(c.k.colours, c.k.tiles), cases, c.k.way, c.k.from, later), i = stepOf(c.k, l), s = l[i], over = s.end && s.done; return { ...c, over, cube: (over ? l[0] : s).cube, line: over ? 'Done. Tap to start again.' : i ? PARTS[s.place?.part || s.part || 2] : 'From the start' }; } catch { return []; } });      // (a damaged one doesn't block the others)
  screen('library'); $('mineNone').hidden = !!rows.length; $('mineHow').hidden = !rows.length; $('mineLost').hidden = mine.lasts;
  $('mineList').replaceChildren(...rows.map(c => {
    const box = document.createElement('div'), b = document.createElement('button'), pic = document.createElement('canvas'), text = document.createElement('span'), name = document.createElement('b'), info = document.createElement('span');
    box.className = 'own'; pic.setAttribute('aria-hidden', 'true'); name.dir = 'auto'; name.textContent = c.own || show(c.name); info.textContent = show(c.line); text.append(name, info); b.append(pic, text); b.className = 'pick';
    b.onclick = () => goOn(c.over ? { ...c.k, at: 0, look: null } : c.k);
    box.append(b, symbol('M4 20l1-4.5L16.5 4a2.1 2.1 0 0 1 3 3L8.5 19zM14.5 6l3.5 3.5', `${show('Edit')}: ${name.textContent}`, () => naming(box, c)), symbol('M4 7h16M9 7V4h6v3M6.5 7l1 13h9l1-13M10.2 11v5.5M13.8 11v5.5', `${show('Delete')}: ${name.textContent}`, () => deleting(box, c.k, name))); return box;
  }));
  [...$('mineList').querySelectorAll('canvas')].forEach((e, i) => new Drawing(e).show(rows[i].cube));
}
/** A button of the row, only a symbol: a pencil, a trash. */
function symbol(path, name, onclick) { const b = document.createElement('button'); b.className = 'link'; b.title = name; b.setAttribute('aria-label', name); b.innerHTML = `<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${path}"/></svg>`; b.onclick = onclick; return b; }
/** The row asks once; then this cube is gone, and no other one (#44). */
function deleting(box, k, name) {
  const ask = document.createElement('p'), [yes, no] = ['Yes, delete', 'No'].map(t => { const b = document.createElement('button'); b.textContent = show(t); return b; });
  box.style.minHeight = `${box.offsetHeight}px`; box.setAttribute('role', 'group'); ask.append(show('Delete this cube?'), ' ', name); no.onclick = library; yes.onclick = () => { mine.remove(k); library(); };
  box.replaceChildren(ask, yes, no); no.focus();
}
/** The row turns into a field for the name. */
function naming(box, { k, name, own }) {
  const form = nameForm(own || show(name), now => { if (own || now !== show(name)) mine.call(k, now); library(); }, library);
  box.replaceChildren(form); form.ready();
}
/** The field for a cube's name, with OK and Cancel. ready(): it is on the page now. */
function nameForm(value, done, cancel) {
  const form = document.createElement('form'), field = document.createElement('input'), [ok, no] = ['OK', 'Cancel'].map(t => { const b = document.createElement('button'); b.type = 'button'; b.textContent = show(t); return b; });
  form.className = 'naming'; field.maxLength = 30; field.dir = 'auto'; field.value = value; field.placeholder = show('A name for this cube'); field.setAttribute('aria-label', field.placeholder); field.enterKeyHint = 'done';
  ok.className = 'go'; ok.type = 'submit'; no.onclick = cancel;
  form.onsubmit = e => { e.preventDefault(); const now = field.value.trim(); if (now) done(now); else field.focus(); };
  form.append(field, ok, no); form.ready = () => { field.focus(); field.select(); }; return form;
}
$('mine').onclick = library;
$('mineBack').onclick = () => screen('photos');

const PARTS = { 1: SAY.part[1].slice(0, -1), 2: 'Step 2: the long tiles up', 3: SAY.part[3].slice(0, -1), 4: SAY.part[4].slice(0, -1), 5: SAY.part[5].slice(0, -1), 6: SAY.part[6].slice(0, -1) }, STAGE = { cross1: 'Step 1: the yellow cross', corners1: 'Step 1: the yellow corners', middle: 'Step 5, 3x3: the second layer', up: 'Step 5, 3x3: the white cross', sides: 'Step 5, 3x3: the side colours', places: 'Step 5, 3x3: corner places', twist: 'Step 5, 3x3: turn the corners', side: 'Step 6a: the side edges', white: 'Step 6b: the white edges', centres: 'Step 6c: the last centres' }, SUB = { side: '6a', white: '6b', centres: '6c' };
/** The guide's number of the step that this place is in: 3, '6b' */
const numberOf = p => SUB[p?.stage] || p?.part || 2;      // (a screen of step 2 has no part)
/** The line at the top: the step (3 and 4), or the colour, and the case that fits (told: it has been said) or the hold. Short: it is one row, also on a small phone. */
function where(s, told) {
  const w = $('where'), p = s.place;
  w.replaceChildren(); delete w.dataset.en;
  if (p && p.part) w.append(show(p.half ? `Step 6b, part ${p.half} of 2: white edges` : STAGE[p.stage] || PARTS[p.part]));                            // the case's name is in the list: it doesn't fit here
  else if (p) { const b = document.createElement('b'); b.className = p.colour; b.textContent = show(p.colour); w.append(b, ' ', show(p.number && told ? `Case ${p.number}` : `Face ${p.side + 1} of 4 · Dw ${p.dw + 1} of 4`)); }
}
const pressed = () => document.querySelectorAll('[data-way]').forEach(b => b.setAttribute('aria-pressed', b.dataset.way === wayNow()));
function paint(s, told = true) {
  pressed();
  const p = s.place;
  where(s, told);
  title(s); drawing.pale = s.pale || null;
  $('lines').replaceChildren(...s.lines.map(l => { const li = document.createElement('li'), text = show(l.text), name = p && /^(Case|מקרה) \d+/.exec(text); if (name) { const e = document.createElement('span'); e.className = 'c-' + p.colour; e.textContent = name[0]; li.append(e, text.slice(name[0].length)); } else li.textContent = text; if (l.ok !== undefined) li.dataset.ok = l.ok; if (l.small) li.className = 'small'; if (l.head) li.className = 'head'; return li; }));
  if (at === jumped) { const li = document.createElement('li'); li.className = 'head'; li.textContent = show('Your cube must look like this now.'); $('lines').append(li); }
  const to = ahead(), n = to && !to.s.done && numberOf(to.s.place); $('skip').hidden = $('skip').disabled = !to;
  if (to) { $('skip').title = show(n ? `Skip to step ${n}` : 'Skip to the end'); $('skip').setAttribute('aria-label', $('skip').title); }
  // tap a case that doesn't fit: its outlines again
  s.lines.forEach((l, i) => { const li = $('lines').children[i]; if (l.marks) { const b = document.createElement('button'); b.className = 'case'; b.append(...li.childNodes); b.onclick = () => { halt(); outlines(s, i); drawing.flash(s.after, l.marks, l.why, Promise.resolve()); }; li.replaceChildren(b); } });
  const m = $('more'); m.replaceChildren();
  if (p && p.number && told) { const a = document.createElement('a'); a.href = `../../guides/bandaged-5x5/#step2-p${p.number}`; a.target = '_blank'; a.textContent = show(`Case ${p.number} in the guide`); m.append(a); }
  const next = s.done && s.part !== 6 ? (s.part || 2) + 1 : 0;
  if (next || p && p.part) { const a = document.createElement('a'); a.href = `../../guides/bandaged-5x5/#step${next || numberOf(p)}`; a.textContent = show(next ? `Go on with step ${next} in the guide` : `Step ${numberOf(p)} in the guide`); if (!next) a.target = '_blank'; m.append(a); }
  if (s.mend) { const li = document.createElement('li'), b = document.createElement('button'); b.id = 'mend'; b.textContent = show('Put the colours right'); b.onclick = () => { halt(); settled = null; now = null; check(s.after, start); }; li.append(b); $('lines').append(li); }
  $('back').disabled = $('first').disabled = !at; $('back').title = show('Back'); $('first').title = show('Back to the start of the step. Twice: the previous step'); $('first').setAttribute('aria-label', $('first').title);
  speaker();
}
/** The heading; for moves the whole row, with the one that is played now in colour. */
function title(s, now = s.at) {
  const h = $('title'); h.className = s.big ? 'big' : ''; h.dir = s.big ? 'ltr' : ''; h.replaceChildren();
  if (!s.sequence) { h.textContent = show(s.title); fit(); return; }
  s.sequence.forEach((m, i) => { if (s.gaps?.includes(i)) h.append('· '); const e = document.createElement('span'); e.textContent = m; e.className = i === now ? 'now' : 'seq'; if (m[0] === 'l') e.style.fontFamily = 'ui-monospace, Menlo, monospace'; h.append(e, ' '); });
  if (s.sum) { const e = document.createElement('small'); e.textContent = s.sum; h.append(e); }
  fit();
}
/** The title always stays in one row, and its height never changes: so the cube under it never moves. */
function fit() { const h = $('title'); h.style.fontSize = ''; const w = h.clientWidth, need = h.scrollWidth; if (w && need > w) h.style.fontSize = `${Math.floor(parseFloat(getComputedStyle(h).fontSize) * w / need * 10) / 10 - .1}px`; }
new ResizeObserver(fit).observe($('title'));
/** The list under the cube: the newest line is on top and pushes the older ones down, as far as there is place; the rest can be scrolled to. */
const box = $('lines');
function edges() { const c = box.parentNode.classList; c.toggle('above', box.scrollTop > 3); c.toggle('below', box.scrollHeight - box.clientHeight - box.scrollTop > 3); }
box.onscroll = edges;
// The text. With the voice: one sentence, the subtitle. Without it the sentences roll like the credits of a film: the newest comes in at the bottom, dark, and pushes the older ones up, pale (Boaz, issue 96).
// The box keeps its place and height, so the page and the cube don't move. The reader can scroll back; then the text waits until they let go.   (from the beginner 3x3 app)
let newText = true, inHand = false, letGo = 0;                             // newText: the next sentence begins a new text; inHand: the reader has the text in hand
const forget = () => $('rolled').querySelectorAll('.old').forEach(e => e.remove());
function line(t) {
  const now = $('subtitle'), was = now.dataset.en;
  if (newText) { forget(); newText = false; }
  else if (was === t) return;
  else if (was && was !== LOADING) { const o = document.createElement('p'); o.className = 'old'; put(o, was); now.before(o); const all = $('rolled').querySelectorAll('.old'); if (all.length > PACE.oldLines) all[0].remove(); }
  put(now, t); roll();
}
function roll() {
  const page = $('rolled'), mine = ++roll.run; if (voice.on || inHand) return;
  const from = page.scrollTop, now = $('subtitle'), to = now.offsetHeight > page.clientHeight + 2 ? now.offsetTop - page.offsetTop : page.scrollHeight - page.clientHeight + 1, over = drawing.clock(PACE.roll);      // a sentence longer than the box: its beginning
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { page.scrollTop = to; return; }
  const move = () => { if (mine !== roll.run) return; const f = over(); page.scrollTop = from + (to - from) * f * (2 - f); if (f < 1) requestAnimationFrame(move); }; move();
}
roll.run = 0;
const hand = on => { if (voice.on) return; clearTimeout(letGo); inHand = true; roll.run++; if (!on) letGo = setTimeout(() => { inHand = false; if (busy && !paused) roll(); }, PACE.letGo); };
for (const [event, on] of [['touchstart', true], ['touchend', false], ['touchcancel', false], ['wheel', false]]) $('rolled').addEventListener(event, () => hand(on), { passive: true });
// How fast it goes without the voice: the reader's choice, one dial for the text, the pauses and the turns. It is kept for the next visit.
let pace = 'normal'; try { const t = localStorage.getItem(KEEP + '-pace'); if (Object.hasOwn(PACE.reader, t)) pace = t; } catch { /* private window */ }
const tempo = () => (voice.on ? 1 : PACE.reader[pace]);
voice.speed = () => PACE.reader[pace]; voice.held = () => inHand; voice.time = t => timeFor(T(t)); voice.key = T;
document.querySelectorAll('[data-pace]').forEach(b => { b.onclick = () => { pace = b.dataset.pace; try { localStorage.setItem(KEEP + '-pace', pace); } catch { /* private window */ } quiet(); }; });
/** What the page looks like with and without the voice. */
function quiet() { speed(); $('rolled').classList.toggle('off', !voice.on); $('pace').hidden = voice.on; document.querySelectorAll('[data-pace]').forEach(b => b.setAttribute('aria-pressed', b.dataset.pace === pace)); if (voice.on) { inHand = false; $('rolled').scrollTop = 0; } }
// Pause holds the step where it is: the sentence is said again when the reader goes on
let paused = false, holds = 0, release = () => {}, gate = Promise.resolve();
/** With the voice Next is on only when the page waits for the reader: the step is over, or they pressed Pause. Without the voice it is on at any moment (Boaz, issue 96). */
let waits = false;                                                    // does the page wait for the reader?
function turnOf(reader) { waits = reader; const n = $('next'), end = steps[at].end; n.disabled = !!end || voice.on && !reader; n.classList.toggle('calls', reader && !end && !paused); $('fast').disabled = steps[at].end && !busy; $('fast').title = show('Fast forward'); $('fast').setAttribute('aria-label', $('fast').title); }
// Pause, Go on, Repeat: one button, with the symbol of what a tap does now
const DRAWN = { Pause: 'M7 5h3.5v14H7zM13.5 5H17v14h-3.5z', 'Go on': 'M7 4.5v15l12-7.5z', Repeat: 'M12 5V1.8L7 6l5 4.2V7a5.5 5.5 0 1 1-5.5 5.5h-2A7.5 7.5 0 1 0 12 5z' };
function pauseIs(word) { const b = $('pause'); b.className = word === 'Go on' ? 'on' : ''; b.title = show(word); put(b.querySelector('span'), word); b.querySelector('path').setAttribute('d', DRAWN[word]); }
// Fast forward (#84): >> is always there, beside Next. A tap, at any moment, stops the voice and runs to the start of the next sub-step (starts() in guide.js), over as many screens as it takes: the turns
// are seen, three times as fast; everything else is there at once. There the screen begins as always. Pause stops it.
let rush = false, turning = false;
// Next without the voice, before the turns of this page are seen (#158): the sentences are skipped at once, the turns come right after the tap, as fast as always, and then the next page. Next once more, or a page whose turns are seen: the next page at once.
let turnsFirst = false;
const skims = () => rush || turnsFirst;
function speed() { drawing.rate = !skims() ? tempo() : !turning ? 1000 : rush ? PACE.fast : tempo(); $('fast').className = rush ? 'on' : ''; $('fast').setAttribute('aria-pressed', rush); }
function hurry(on) { rush = on; turnsFirst = false; speed(); }
const runOn = () => go(at + 1, 0, !starts(steps, at + 1));
$('fast').onclick = () => { tapped = 0; if (rush && !paused) return; if (!busy) { runOn(); return; } hurry(true); voice.stop(); if (paused) { pauseIs('Pause'); free(); turnOf(false); } };
function hold() { paused = true; holds++; gate = new Promise(r => { release = r; }); voice.stop(); pauseIs('Go on'); turnOf(true); }
function free() { paused = false; release(); }
let menuHolds = false, menuShut = Promise.resolve(), shutIt = () => {};                                                       // the menu is open: Pause, and it goes on after it, but not when the reader had pressed Pause before. left: they went to the guide, so it stays on Pause
function behindMenu(on, left) { if (on) menuShut = new Promise(r => { shutIt = r; }); else shutIt(!left || menuHolds); if (on) { menuHolds = !$('guide').hidden && busy && !paused; if (menuHolds) hold(); } else if (menuHolds) { menuHolds = false; if (!left && busy && paused) $('pause').click(); } }

/** The outline that a sentence names: pink is a piece, cyan its place (#202). Hebrew keeps its words for now, and nothing flashes there (Boaz, 2026-12-28). */
const namedIn = t => (lang === 'he' ? null : { pink: 'orange', cyan: 'cyan' }[/highlighted in (pink|cyan)|\bthe (cyan) (?:outline|place)/.exec(t)?.slice(1).find(Boolean)]) || null;

/** Shows step i. One thing after the other: a sentence, then the turn it speaks of, then the next sentence. Then the cases, one by one:
 *  "Look at case 2" while its outlines fade in, time to look, the answer. A step with nothing to do goes on by itself. */
async function go(i, done = 0, fast = false) {               // done: turns of this step that the reader has made already; fast: it runs to the next sub-step
  if (i !== at + 1 || done || fast) newText = true;                       // another place: the old sentences don't belong to it
  inHand = false; free(); at = i; busy = true; turned = done; turning = false; hurry(fast); keep();
  const s = steps[i], mine = ++go.run, on = () => mine === go.run, moves = s.turn.length, open = s.open || s.marks, tries = s.tries || [];
  const speak = async list => { for (const t of list) while (true) { await gate; if (!on()) return false; if (rush) { put($('subtitle'), ''); newText = true; forget(); } if (skims()) break; const h = holds, ok = await voice.say([t]); if (!on()) return false; if (ok) break; if (h === holds && !skims()) return false; } return true; };
  const wait = async ms => { for (let t = 0; t < ms && !skims(); t += 50 * tempo()) { await gate; if (!on()) return false; await new Promise(r => setTimeout(r, 50)); } await gate; return on(); };
  let cube = s.cube.copy().turn(s.turn.slice(0, done).join(' ')), acts = s.acts;
  if (done) { let n = 0; acts = acts.slice(acts.findIndex(a => a.move && ++n === done) + 1); }
  drawing.stop(); paint(s, !tries.length); pauseIs('Pause'); turnOf(false); drawing.arrows = [];
  const rows = t => [...box.children].slice(t.row, t.row + t.rows);
  tries.forEach(t => rows(t).forEach(li => { li.hidden = true; }));     // the answers come when they are said
  box.scrollTop = 0; edges();
  let tiles = (s.tiles || (s.tile ? [s.tile] : [])).map(t => s.turn.slice(0, done).reduce((l, m) => moved(l, m), t));      // the moves of a case: the pink outline stays on the tile
  const orange = () => tiles.map(place => ({ place, colour: 'orange' }));
  const going = done ? s.acts.filter(a => a.move)[done]?.along : null;
  let drawn = going || (s.before && !done) ? (going || s.before).map(({ still, ...m }) => m) : tiles.length ? orange() : done < moves || s.acts.some(a => a.marks) ? [] : open;   // the outlines that are on the cube now
  drawing.show(cube, drawn);
  let grown = Promise.resolve();                                                              // the arrows have grown: only then may an outline flash, one drawing at a time
  const glowing = async (text, marks, said) => { const colour = namedIn(text); if (!colour || skims() || !marks.some(m => m.colour === colour) || matchMedia('(prefers-reduced-motion: reduce)').matches) return true; let over = false; said.then(() => { over = true; }); await grown; return !on() || drawing.glow(cube, marks, colour, () => over || skims(), () => paused); };
  // a sentence, and while it is said the outlines fade in; the one that it names flashes until it is over
  const point = async (text, marks) => { const saying = speak([text]), [said, there] = await Promise.all([saying, wait(PACE.firstWords).then(async ok => ok && await drawing.fade(cube, drawn, marks, namedIn(text) ? PACE.outlineNamed : PACE.outline) && glowing(text, marks, saying))]); drawn = marks; return said && there; };
  for (const a of acts) {
    if (a.move && s.together) title(s, (s.start || 0) + done);
    const arrows = a.arrows || a.move && !s.sequence && [['turn', a.move]];                // before a turn that isn't one of a row: which way it goes
    if (arrows) grown = drawing.grow(cube, drawn, arrows, a.move ? PACE.arrow / 2 : PACE.arrow);               // nobody waits for them; they stay until the first turn
    if (a.lit) { drawing.pale = a.lit; drawing.show(cube, drawn); }                         // one part of the cube has its full colour while it is said (#80)
    if (a.flash && !skims()) {                                                                // the squares that the sentence speaks of (#93)
      const said = speak([a.say]), [ok, there] = await Promise.all([said, drawing.flash(cube, [...drawn, ...a.flash], 'cyan', said, () => paused)]);
      if (!ok || !there || !on()) return; drawing.show(cube, drawn);
    } else if (a.marks && a.say) { if (!(await point(a.say, a.marks))) return; }
    else if (a.marks) { if (!(await drawing.fade(cube, drawn, a.marks, PACE.soonOutline)) || !on()) return; drawn = a.marks; }
    else if (!a.rest) { const text = a.say || a, saying = speak([text]), there = glowing(text, drawn, saying); if (!(await saying) || !(await there)) return; }
    if (a.rest && !(await wait(PACE.beforeMoves))) return;
    if (!a.move) continue;
    const along = a.along || orange(); drawing.arrows = []; await gate; if (!on()) return;
    turning = true; speed(); if (!(await drawing.play(cube, [a.move], along)) || !on()) return; turning = false; speed();
    cube = cube.copy().turn(a.move); tiles = tiles.map(t => moved(t, a.move)); drawn = along.map(m => (m.still ? m : { ...m, place: moved(m.place, a.move) }));
    turned = ++done; if (done === moves && s.together) title(s);
    if (turnsFirst && done === moves) { await gate; if (on()) go(i + 1); return; }
  }
  for (const [k, t] of tries.entries()) {
    if (k) { drawn = open; drawing.show(cube, drawn); }
    if (!(await point(SAY.look(t.number), t.all)) || !(await wait(PACE.beforeMoves))) return;
    rows(t).forEach(li => { li.hidden = false; li.classList.add('new'); });
    if (!t.line) where(s, true);
    box.scrollTop = 0; outlines(s, t.row);
    // why it doesn't fit: the outline that the sentence speaks of flashes while it is said
    if (t.line) {
      if (!(await speak(t.say.slice(0, 1)))) return;
      const why = speak(t.say.slice(1)), [said, there] = await Promise.all([why, drawing.flash(s.after, t.line.marks, t.line.why, why, () => paused)]);
      if (!said || !there) return;
    } else if (!(await speak(t.say))) return;
    if (k < tries.length - 1 && !(await wait(PACE.afterCase))) return;
  }
  if (!tries.length) drawing.show(cube, s.marks);
  if (rush && !s.end) { await gate; if (on()) runOn(); return; }
  busy = false; hurry(false); pauseIs('Repeat'); turnOf(s.wait);
  if (!s.wait && !s.end) { await new Promise(r => setTimeout(r, PACE.nextPage / tempo())); if (await menuShut === false) { menuShut = Promise.resolve(); if (on() && !busy) turnOf(true); return; } if (on() && !busy) go(i + 1); }
}
go.run = 0;
/** The outlines of the case in line i: one that doesn't fit, now or on a tile before, or the one that fits, with its checks under it. */
function outlines(s, i) { const l = s.lines[i], li = box.children[i]; drawing.show(s.after, l.marks || s.marks); [...box.children].forEach(e => e.classList.toggle('now', e === li && !!l.marks)); edges(); }
function halt() { go.run++; busy = turning = false; hurry(false); turned = steps[at].turn.length; free(); voice.stop(); drawing.stop(); drawing.arrows = []; const y = box.scrollTop; paint(steps[at]); box.scrollTop = y; edges(); drawing.show(steps[at].after, steps[at].marks); title(steps[at]); pauseIs('Repeat'); turnOf(true); }
$('next').onclick = () => {
  tapped = 0; if (at >= steps.length - 1) return;
  if (voice.on || !busy || skims() || turned >= steps[at].turn.length) { go(at + 1); return; }
  turnsFirst = true; speed(); voice.stop(); if (paused) { pauseIs('Pause'); free(); turnOf(false); }
};
$('back').onclick = () => { tapped = 0; if (at) go(at - 1); };
/** The step of the guide that a screen is in; 6a, 6b and 6c are three. */
const number = s => (s.done ? 9 : s.place?.part === 6 ? 6 + ({ white: .2, centres: .3 }[s.place.stage] || .1) : s.place?.part || s.first || 2);
/** The start of the next step of the guide, or the end (#30): {i, s}. */
function ahead() { const n = number(steps[at]), i = steps.findIndex((s, k) => k > at && number(s) > n); return i < 0 ? null : { i, s: steps[i] }; }
let tapped = 0, turned = 0;                   // when the button back was tapped last; the turns of this step that are made
/** Back as in a music player (#37): to the start of this step; again within 2 seconds, or at the start already, to the start of the one before. */
const startAt = i => { while (i && number(steps[i - 1]) === number(steps[i])) i--; return i; };
$('first').onclick = () => {
  const again = tapped && performance.now() - tapped < 2000, start = startAt(at), i = start && (again || (at === start && !turned)) ? startAt(start - 1) : start;
  tapped = performance.now(); jumped = i; go(i);
};
$('skip').onclick = () => { const to = ahead(); tapped = 0; if (to) { jumped = to.i; go(to.i); } };
$('pause').onclick = () => { if (!busy) go(at); else if (paused) { pauseIs('Pause'); free(); turnOf(false); } else hold(); };
// the voice, on or off: for every cube, and the next visit (before 2026-12-25 it was kept with each cube)
const heard = () => { try { const t = localStorage.getItem(KEEP + '-sound'); return t && t === 'on'; } catch { return null; } };
function speaker() { const b = $('sound'); b.className = voice.on ? '' : 'muted'; b.title = show(voice.on ? 'Turn the voice off' : 'Turn the voice on'); b.setAttribute('aria-label', b.title); quiet(); }
/** Off or on in the middle: it goes on from the sentence that is there. On when the step is over: the step is said again. */
$('sound').onclick = () => { voice.turn(!voice.on); try { localStorage.setItem(KEEP + '-sound', voice.on ? 'on' : 'off'); } catch { /* private window */ } speaker(); keep(); if (!steps.length) return; turnOf(waits); if (voice.on && !busy) go(at); else roll(); };
// lost: compare with how the cube should look, turn by turn backwards, and go on from there
let past = [], back = 0;
function compare(k) {
  back = k;
  const { step, done, cube } = past[k], last = done ? steps[step].turn[done - 1] : null;
  screen('lost');
  put($('lostHold'), `The ${NAMES[cube.colours.U33]} face on top, the ${NAMES[cube.colours.F33]} face in front.`);
  put($('lostWhen'), `${k ? `${k} turn${k > 1 ? 's' : ''} back` : 'Now'}${last ? `, just after ${last}` : k === past.length - 1 ? ', the cube you started with' : ''}.`);
  $('lostNo').disabled = k === past.length - 1;
  new Drawing($('lostCube')).show(cube);
}
$('lostBtn').onclick = () => { halt(); past = history(steps, at); compare(0); };
$('lostNo').onclick = () => compare(back + 1);
$('lostYes').onclick = () => {
  const { step, done } = past[back];
  screen('guide');
  if (done < steps[step].turn.length) go(step, done);                 // the rest of its turns
  else { at = step; keep(); paint(steps[at]); halt(); line('Press Next to go on.'); }
};
$('lostPhotos').onclick = () => $('restart').click();
$('again').onclick = () => {
  halt(); go(0);
  put($('where'), 'Your cube must look like this, or press New cube.');
};
$('restart').onclick = () => { halt(); newPhotos(); };
function newPhotos() { photos = []; look(); screen('photos'); }
// the other way: from the start of the case that the reader is in; if it has been turned already, from the next one, and this screen goes on as it was
document.querySelectorAll('[data-way]').forEach(b => { b.onclick = () => { if (b.dataset.way === wayNow()) return; const r = steps[at].round, later1 = inside(), one = wayAt(way, r) === b.dataset.way; way = changed(way, r + later1, b.dataset.way); steps = script(start, cases, way, from, later);
  if (!later1) { jumped = -1; go(steps.findIndex(s => s.round === r)); return; }
  keep(); pressed(); if (one || steps[steps.length - 1].round === r) where(steps[at], true); else put($('where'), `${b.dataset.way === 'quick' ? 'Advanced' : 'Step by step'}: after this case`);
}; });
document.onkeydown = e => { if ($('guide').hidden || e.target.closest('button,a')) return; const on = lang === 'he' ? 'ArrowLeft' : 'ArrowRight'; if (e.key === on) $($('next').hidden ? 'fast' : 'next').click(); else if (/^Arrow(Left|Right)$/.test(e.key)) $('back').click(); if (e.key === ' ') { e.preventDefault(); $('pause').click(); } };
addEventListener('resize', () => { if (!$('check').hidden) checked(); if (!$('guide').hidden && !busy) drawing.show(steps[at].after, steps[at].marks); });

// ---- the language: English, or Hebrew by the button (?lang=he opens it in Hebrew); the reader's choice is kept.
const fixed = [];                                                    // the texts that stand in index.html
for (const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); w.nextNode();) { const n = w.currentNode, en = n.data.trim(); if (en && !n.parentNode.closest('script,.lang')) fixed.push([t => { n.data = n.data.replace(n.data.trim(), () => t); }, en]); }
for (const e of document.querySelectorAll('[aria-label]')) fixed.push([t => e.setAttribute('aria-label', t), e.getAttribute('aria-label')]);
fixed.push([t => { document.title = t; }, document.title]);
menu({ version: VERSION, notes: NOTES, ...ABOUT, hold: (on, left) => behindMenu(on, left) });
const fitting = none({ screen: name => screen(name), hold: () => T(`the ${asked[0]} face towards you, the ${asked[1]} middle square at the bottom`), fresh: () => (byHandNow ? enter() : newPhotos()), words: { get en() { return byHandNow ? HAND_WORDS.en : {}; }, get he() { return byHandNow ? HAND_WORDS.he : {}; } } });
function language(l) {
  setLang(l);
  document.documentElement.lang = lang; document.documentElement.dir = lang === 'he' ? 'rtl' : 'ltr';
  fixed.forEach(([set, en]) => set(show(en)));
  document.querySelectorAll('[data-en]').forEach(e => put(e, e.dataset.en));
  document.querySelectorAll('.lang').forEach(b => { const other = lang === 'he' ? ['English', 'EN', 'en'] : ['עברית', 'עב', 'he']; b.textContent = other[b.id === 'lang2' ? 1 : 0]; b.title = other[0]; b.setAttribute('aria-label', other[0]); b.lang = other[2]; });
  document.documentElement.classList.add('ready'); speaker();
  return voice.load(lang === 'he' ? 'voice/he/index.json' : 'voice/index.json');
}
document.querySelectorAll('.lang').forEach(b => { b.onclick = () => {
  const l = lang === 'he' ? 'en' : 'he', on = !$('guide').hidden;
  try { localStorage.setItem(KEEP + '-lang', l); } catch { /* private window */ }
  window.history.replaceState(null, '', location.pathname + location.hash);
  if (on) halt(); voice.unlock();
  language(l);
  if (on) go(at); else if (photos.length) thumbs();
}; });
language(document.documentElement.lang);

// Opened again: the first screen, with "My cubes". A reload, or an address with a cube: that cube, where it was.
const given = location.hash;
const goOn = (k, still) => { way = k.way; voice.on = heard() ?? k.sound; return begin(new Cube(k.colours, k.tiles), k.from, k, still); };
voice.on = heard() ?? kept()?.sound !== false;
screen('photos');
if (given.startsWith('#cube=')) try { const t = decodeURIComponent(given.slice(6)), k = long(t); if (k) { address('cube=' + t); goOn(k, true).catch(() => screen('photos')); } } catch { /* not a cube */ }
if (given.startsWith('#check=')) { const m = /^([WYBRGO]{150});((?:([FRBLUD])[1-5]{2}-\3[1-5]{2}(?:\.|$)){16})$/.exec(decodeURIComponent(given.slice(7))); if (m) { now = handPage(); check(ready({ colours: m[1], tiles: m[2].split('.').join(' ') }), null, false, '', true); follow(); page.then(() => { if (!$('check').hidden) checked(); }); } }      // (before the guide is loaded nobody knows if step 1 can begin)
if (given.startsWith('#hand=')) { const m = /^([WYBRGO-]{150})([0-5])$/.exec(given.slice(6)); if (m && !mine.hand().c) mine.setHand({ c: Object.fromEntries(CELLS.map((id, i) => [id, m[1][i]]).filter(([, k]) => k !== '-')), side: +m[2], turned: false }); if (m) enter(); }
