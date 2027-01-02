// The page: photos -> check -> guiding. Everything runs in the browser.
import { standing } from './signs.js';
import { settings } from '../../shared/settings.js';
import { clicks } from '../../shared/click.js';
import { top } from '../../shared/top.js';
import { stays } from '../../shared/rolled.js';
import { needed } from './view.js';
import { answer, reason, solvable } from './analyse.js';
import { scramble } from './scramble.js';
import { onto, findFace, readFace } from './photos.js';
import { assemble, fits, judge, NAMES, yellowDone } from './assemble.js';
import { readLater, readPage } from './page.js';
import { KNOWN, KNOWN34, mark } from './recipe.js';
import { changed, history, isWay, SAY, script, starts, wayAt } from './guide.js';
import { asked as linkOf } from '../../shared/link.js';
import { pageOf } from './link.js';
import { LESSONS, SHOWN, alone, course, pageAt } from './lesson.js';
import { tutorial } from '../../shared/tutorial.js';
import { CELLS, Cube, beside, moved, UP, yellowLayer } from './cube.js';
import { Drawing, flat, HEX } from './draw.js';
import { LOADING, Voice } from '../../shared/voice.js';
import { PACE, timeFor } from './pace.js';
import { Speed } from '../../shared/auto.js';
import { wayBack } from '../../shared/back.js';
import { about, packed, ready } from './bank.js';
import * as mine from './mine.js';
import { VERSION } from './version.js';
import { ABOUT, NOTES } from './notes.js';
import { menu } from '../../shared/menu.js';
import { none } from '../../shared/none.js';
import { byHand } from '../../shared/byhand.js';
import { address, myCubes, sum } from '../../shared/cubes.js';
import { added, called, tiles, toNamed } from '../../shared/photos.js';
import { Bar } from '../../shared/bar.js';
import { list } from '../../shared/moves.js';
import { MOVES, small } from './moves.js';
import { HAND_WORDS } from './hehand.js';
import { CENTRES, SIDES, check as sound, cubes as canBe, drawnTiles, heldAt, tilesOf, turnTo as turnOfSide, upTo } from './hand.js';
import { FIRST } from './layers.js';
import { lang, setLang, show, T } from './words.js';

const $ = id => document.getElementById(id), KEEP = 'bandaged-step2';
/** A text on the page: written here in English, shown in the reader's language, and again when the language changes. */
const put = (el, text) => { el.dataset.en = text; el.textContent = show(text); };
const SCREENS = ['photos', 'library', 'bank', 'mix', 'hand', 'corners', 'which', 'none', 'check', 'lost', 'tutorial', 'guide'];
const screen = name => { if (['photos', 'library'].includes(name)) address(''); SCREENS.forEach(s => { $(s).hidden = s !== name; }); $('tools').hidden = name !== 'guide'; $('lang').hidden = name !== 'photos'; const full = name === 'guide' || ['lost', 'which', 'none'].includes(name); $('name').hidden = name !== 'photos'; document.querySelector('main').classList.toggle('guiding', full); scrollTo(0, 0); };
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
let photos = [], open = null, read = null;                          // photo: {n: its number, img, small, q, sure, again: what is wrong with it} (#209)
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
  photos = added(photos, Object.assign(p, findFace(p.img)));
}
function thumbs() { tiles($('thumbs'), photos, coming, { T: show, net, open: corners, away, state: p => (!p.sure ? ['Tap: show the corners'] : p.again ? [p.again] : ['Found', true]) }); }
/** Takes a photo away. While others are still being read the page only shows it; it looks at them all when they are there. */
function away(p) { photos = photos.filter(o => o !== p); if (coming) thumbs(); else look(); }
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
  const mine = ++looking; $('problem').classList.remove('clock'); first = now = null; $('goOn').hidden = true; photos.forEach(p => { p.again = false; });
  thumbs(); const tell = t => { put($('problem'), t); toNamed($('thumbs'), $('problem')); }, lost = photos.filter(p => !p.sure);
  put($('problem'), '');
  if (lost.length) return tell(`Tap ${called(lost)} and show me the corners.`);
  if (photos.length < 6) { if (photos.length) tell(`${6 - photos.length} more to go.`); return; }
  if (photos.length > 6) return tell('There are more than six photos. Remove the extra ones with the trash icon.');
  read = assemble(photos.map(p => readFace(p.img, p.q)));
  if (read.error) {
    const l = a => `${a.map(c => NAMES[c]).join(' and ')} face${a.length > 1 ? 's' : ''}`, one = read.missing.length === 1; read.photos.forEach(i => { photos[i].again = 'The same face?'; }); thumbs();
    return tell(`${called(photos.filter(p => p.again), true)} show the ${l(read.twice)}, and the ${l(read.missing)} ${one ? 'is' : 'are'} missing. The middle square tells which face it is. ${one ? `Remove one and add the other.` : `Remove the extra ones and add the missing ones.`}`);
  }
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
  open = p; p.was = { q: p.q.map(q => [...q]), moved: p.moved }; screen('corners'); put($('corners').querySelector('h2'), `Photo ${p.n}: Put the four dots on the corners of the face`);
  const c = $('big'); c.width = p.img.w; c.height = p.img.h; net(c, p, true);
  let held = -1;
  const at = e => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) * c.width / r.width, (e.clientY - r.top) * c.height / r.height]; };
  c.onpointerdown = e => { const [x, y] = at(e), d = p.q.map(q => Math.hypot(q[0] - x, q[1] - y)); held = d.indexOf(Math.min(...d)); c.setPointerCapture(e.pointerId); };
  c.onpointermove = e => { if (held < 0) return; p.q[held] = at(e); p.moved = true; net(c, p, true); };
  c.onpointerup = c.onpointercancel = () => { held = -1; };
}
$('cornersOk').onclick = () => { if (first && !open.moved) { turnTo(first); return; } if (open.moved) { const f = findFace(open.img, open.q); if (f.sure) open.q = f.q; } open.sure = true; open.moved = false; screen('photos'); look(); };
$('cornersBack').onclick = () => { Object.assign(open, open.was); screen('photos'); thumbs(); };      // the dots as they were (#231)
$('remove').onclick = () => { screen('photos'); away(open); };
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
    mine.call({ colours: cube.colours, tiles: cube.tiles, from: entered ? 'hand' : 'photos', way: readers(), at: 0, look: null, sound: voice.on }, name === plain ? undefined : name); back();
  }, back));
};
// a ready cube instead of photos: the list tells what each needs, solved now by the guide's cases
let bank = null;
const loaded = async () => { await page; if (!cases) return false; try { bank = bank || await (await fetch('cubes.json')).json(); return true; } catch { say('The cubes could not be loaded. Check your connection and try again.'); return false; } };
$('choose').onclick = async () => {
  if (!await loaded()) return;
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
const click = clicks(), set = settings(KEEP, { signs: true, sound: click }, name => { if (name !== 'signs') return; drawing.signed = set.now.signs; if (!$('guide').hidden) drawing.again(); });      // the gear in the menu (#272)
const drawing = new Drawing($('cube')), voice = new Voice(line); drawing.signed = set.now.signs;
// The click of a turn (#274) is heard only while the voice is on (Boaz, 2027-01-01)
drawing.sound = { slide: ms => voice.on && click.slide(ms), click: quiet => voice.on && click.click(quiet), stop: () => click.stop() };
/** In a tap: the browser lets the voice and the click of a turn be heard from now on. */
const wake = () => { voice.unlock(); click.unlock(); };
drawing.faces = 'LBD'; drawing.free = () => { const o = $('cubebox').getBoundingClientRect(); return [...['pace', 'movesBtn', 'after'].map($), lessons.box].filter(e => e && e.offsetWidth).map(e => e.getBoundingClientRect()).map(r => [r.left - o.left, r.top - o.top, r.right - o.left, r.bottom - o.top]); };      // the buttons on the picture (#258)
/** A row of the white cross: beside the cube stands a small one, as it is after these moves (#277). Its room is kept in all of this part, so the cube doesn't jump. */
const result = new Drawing($('afterCube'), true);
function after(s) {
  const box = $('after'), part = s.place?.stage === 'up', row = part && s.sequence?.length > 1; if (box.hidden === part) { box.hidden = !part; drawing.sat = null; }
  box.style.visibility = row ? '' : 'hidden'; if (row) { result.pale = s.pale; result.show(s.after); }
}
let start = null, from = 'photos', steps = [], at = 0, way = 'learn', busy = false, turned = 0, waits = null;      // turned: the turns of this screen that are made; waits: after a reload in the middle of a screen: go on after so many turns (#223)
const lookOf = s => `${s.title} ${packed(s.after)}`;
/** A cube that was kept before 2026-12-25 has all squares by name. */
const lookNow = t => { try { const [title, c] = JSON.parse(t); return `${title} ${packed({ colours: c })}`; } catch { return t; } };
/** A page of the Tutorial (lesson.js), not of a solve: nothing of it is kept. */
const inLesson = () => !!steps[at]?.lesson;
const kept = mine.last, keep = (turn = false) => { if (inLesson()) { if (!lessons.helping) address('learn=' + steps[at].id); return; } mine.save({ colours: start.colours, tiles: start.tiles, from, way, at, turned, look: lookOf(steps[at]), sound: voice.on }, turn); address('cube=' + short()); };
const short = () => [from, way, `${at}.${turned}`, sum(lookOf(steps[at])), voice.on ? 1 : 0, packed(start), start.tiles.map(t => t.join('-')).join('.')].join(';');
function long(t) {
  const [source, way, at, look, sound, colours, tiles] = t.split(';'), l = (tiles || '').split('.');
  if (!['photos', 'hand', 'bank', 'scramble'].includes(source) || !isWay(way) || !/^[WYBRGO]{150}$/.test(colours) || !l.every(t => /^([FRBLUD])[1-5]{2}-\1[1-5]{2}$/.test(t))) return null;
  const c = ready({ colours, tiles: l.join(' ') }), [screen, turned] = at.split('.');
  return { colours: c.colours, tiles: c.tiles, from: source, way, at: +screen, turned: turned === undefined ? undefined : +turned, sum: look, sound: sound === '1' };
}
/** Turns were made in this case already: then the other way begins after it, or the cube on the page would be an older one than the cube in the hand (#56). */
const inside = () => { const r = steps[at]?.round || 0; return steps.slice(steps.findIndex(s => s.round === r), at + 1).some(s => s.turn.length); };
const wayNow = () => wayAt(way, (steps[at]?.round || 0) + inside());           // step by step or advanced: what the buttons show
/** The reader's own way: a link that opens a cube in the other one doesn't change it */
const readers = () => { const l = mine.link(), w = wayNow(); return l && w === l.way ? l.was : w; };
/** The step where a kept cube goes on. The app may have changed since: then the step that looks the same. */
const stepOf = (k, l = steps) => { const all = l.map(lookOf), look = k.look && lookNow(k.look), same = t => (look ? t === look : !k.sum || sum(t) === k.sum); return all[k.at] && same(all[k.at]) ? k.at : Math.max(0, all.findIndex(same)); };
/** How many turns of screen i a kept cube has made; null: all, or an older version kept it. */
const doneOf = (i, k) => (Number.isInteger(k.turned) && k.turned >= 0 && i === k.at ? Math.min(k.turned, steps[i].turn.length) : null);

/** last: a kept cube, to go on with. still: after a reload; the page may not play a sound before a tap. */
async function begin(cube, source = 'photos', last = null, still = false) {
  if (still) addEventListener('click', wake, { once: true, capture: true }); else wake();
  await page;
  if (!cases) return;
  introduced = false; lessons.drop(); if (!last) way = readers(); if (!still) mine.setLink(null);
  start = cube; from = source; steps = script(start, cases, way, from, later); bar.jumped = linkedAt = -1; at = last ? stepOf(last) : 0;
  if (!still) opener.opened(); screen('guide'); if (!last && from !== 'bank' && steps[0].first === 1) { halt(0, true); introduced = true; return lessons.help('puzzle'); }      // a scrambled cube begins with the introduction (#230); a ready cube and a kept one don't
  const done = last && doneOf(at, last);
  if (still) resume(done); else go(at, done || 0);
}
/** The screen waits for Next. done: after so many of its turns, and Next makes the others; null: at its end. */
function resume(done, open) { halt(done, open); keep(); line('Press Next to go on.'); }
let linkedAt = -1;                                                  // the page that a link opened: there it says that it is an example (#219)
/** A link (link.js, #219). The reader's own cube stays in "My cubes". No such cube: the list; no such step: its first page. Here again with another link: that one. */
async function linked(hash = location.hash) {
  const taught = /^#learn=([\w.]+(?:&step=\w+)?)$/.exec(hash); if (taught) { addEventListener('click', wake, { once: true, capture: true }); return learn(taught[1]); }
  const a = linkOf(hash); if (!a) return; if (!$('guide').hidden) halt(); introduced = false; lessons.drop(); if (!await loaded()) return;
  const c = bank.find(c => c.id === a.ready); if (!c) return $('choose').click();
  addEventListener('click', wake, { once: true, capture: true });
  const was = readers(); way = a.way === 'advanced' ? 'quick' : 'learn'; mine.setLink({ was, way }); start = ready(c); from = 'bank'; steps = script(start, cases, way, from, later); bar.jumped = -1; at = Math.max(0, pageOf(steps, a.step)); linkedAt = at; if (at) bar.jumped = at;
  opener.opened(); say(''); screen('guide'); go(at);
}
addEventListener('hashchange', () => linked());
// The Tutorial (#230): lesson.js says what is in it, ../../shared/tutorial.js is its page and the way out of a step and back (#267).
const LINES = { puzzle: 'The long tiles and the turns', tiles: 'When a layer alone turns', inside: 'Why R becomes Rw', moves: 'What R, Rw and r mean', slots: 'How you see it in Step 2', broken: 'Why that is normal in Step 5', swapped: 'What to do in Step 6b' }, taught = async () => { await page; return !!cases; }; let pages = null, introduced = false;      // introduced: the lesson over the step is the introduction of a new cube
/** A lesson, or one page of it. help: only this lesson, over the step that is there. */
async function learn(id, help = false) {
  if (!help && !$('guide').hidden) halt(); if (!await taught()) return; pages ||= course(Object.fromEntries(Object.entries(SHOWN).map(([k, c]) => [k, ready(c)])), cases, later); if (pageAt(pages, id) < 0) return screen('tutorial');
  if (!help) { introduced = false; lessons.drop(); if (steps.length && !inLesson()) way = readers(); mine.setLink(null); opener.opened(); say(''); wake(); }
  steps = help ? alone(pages, id) : pages; at = pageAt(steps, id); bar.jumped = linkedAt = -1; screen('guide'); go(at);
}
const lessons = tutorial({ T: show, screen, home: () => screen('photos'), ready: taught, play: learn, follow: link => { wake(); linked(link); }, keep: () => { if (!$('guide').hidden) keep(); },
  rows: Object.entries(LESSONS).flatMap(([id, name]) => (id === 'steps' ? [1, 2, 3, 4, 5, 6].map(n => ({ id: 'steps.' + n, name: `Step ${n}`, line: SAY.part[n][8].toUpperCase() + SAY.part[n].slice(9, -1), tries: `#ready=${SHOWN.mixed.id}&step=${n}` })) : [{ id, name, line: LINES[id] }])),
  hold: () => { const was = { start, from, way, steps, at, linkedAt, jumped: bar.jumped }, done = busy || waits !== null ? turned : null; halt(done, true); return () => { const begins = introduced; introduced = false; halt(); ({ start, from, way, steps, at, linkedAt } = was); bar.jumped = was.jumped; screen('guide'); if (begins) go(at); else resume(done, done !== null); }; } });
$('learn').onclick = () => screen('tutorial');
/** The buttons beside the cube: one at a time, or the cube gets too small on a small phone. */
function helps(s) {
  const to = (text, lesson) => [{ text, tap: () => lessons.help(lesson) }], { part, stage, id, colour } = s.place || {};
  if (lessons.helping) return [{ text: introduced ? 'Skip intro' : 'To your step', tap: lessons.leave }];
  if (s.lesson) return s.lesson === 'puzzle' ? [{ text: 'Skip intro', tap: () => go(pageAt(steps, 'tiles')) }] : [];
  if (s.done || s.end || s.ends) return [];
  return part === 1 ? to('The 3x3 inside', 'inside') : s.opens === 2 || colour && !part ? to('Free or occupied?', 'slots') : part === 5 && stage === 'twist' ? to('Looks broken?', 'broken') : id === 's6b-parity' ? to('Two halves swapped', 'swapped') : [];
}
// ---- my cubes: each goes on where the reader left it. What is kept, and how long: mine.js
const { library, nameForm } = myCubes({ T: show, show: () => screen('library'), lasts: () => mine.lasts, ready: async () => { await page; return !!cases; },
  list: () => mine.list().flatMap(k => { try { const l = script(new Cube(k.colours, k.tiles), cases, k.way, k.from, later), i = stepOf(k, l), s = l[i], over = s.end && s.done, name = k.name || show(`Cube ${k.n}`); return { k, name, value: name, saved: true, over, cube: (over ? l[0] : s).cube, line: over ? 'Done. Tap to start again.' : i ? PARTS[s.place?.part || s.part || 2] : 'From the start' }; } catch { return []; } }),      // (a damaged one doesn't block the others)
  draw: (l, cubes) => l.forEach((e, i) => new Drawing(e).show(cubes[i])), open: ({ k, over }) => goOn(over ? { ...k, at: 0, turned: 0, look: null } : k), call: ({ k, name }, now) => { if (k.name || now !== name) mine.call(k, now); }, remove: ({ k }) => mine.remove(k) });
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
  const p = s.place, taught = inLesson();
  $('guide').classList.toggle('taught', taught); $('lostBtn').hidden = $('again').hidden = taught; $('lesson').textContent = taught ? show(LESSONS[s.lesson]) : ''; if (lessons.beside(helps(s))) drawing.sat = null;      // other buttons: another room for the cube
  where(s, told); if (taught) put($('where'), `Page ${s.nr} of ${s.of}`);
  title(s); drawing.pale = s.pale || null; after(s);
  $('lines').replaceChildren(...s.lines.map(l => { const li = document.createElement('li'), text = show(l.text), name = p && /^(Case|מקרה) \d+/.exec(text); if (name) { const e = document.createElement('span'); e.className = 'c-' + p.colour; e.textContent = name[0]; li.append(e, text.slice(name[0].length)); } else li.textContent = text; if (l.ok !== undefined) li.dataset.ok = l.ok; if (l.small) li.className = 'small'; if (l.head) li.className = 'head'; return li; }));
  if (at === bar.jumped || at === linkedAt) { const li = document.createElement('li'); li.className = 'head'; li.textContent = show(at === linkedAt ? 'This is an example.' : 'Your cube must look like this now.'); $('lines').append(li); }
  const to = bar.ahead(), n = to && !to.s.done && numberOf(to.s.place); $('skip').hidden = $('skip').disabled = !to;
  if (to) { $('skip').title = show(taught ? 'Skip to the next lesson' : n ? `Skip to step ${n}` : 'Skip to the end'); $('skip').setAttribute('aria-label', $('skip').title); }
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
roll.run = 0; stays($('rolled'), $('subtitle'), () => !voice.on);      // also after the phone is turned (#312)
const hand = on => { if (voice.on) return; clearTimeout(letGo); inHand = true; roll.run++; if (!on) letGo = setTimeout(() => { inHand = false; if (busy && !bar.paused) roll(); }, PACE.letGo); };
for (const [event, on] of [['touchstart', true], ['touchend', false], ['touchcancel', false], ['wheel', false]]) $('rolled').addEventListener(event, () => hand(on), { passive: true });
// How fast it goes, with the voice and without it (#212): the reader's choice, one button for the voice, the text, the pauses and the turns. It is kept for the next visit.
let pace = 'normal'; try { const t = localStorage.getItem(KEEP + '-pace'); if (Object.hasOwn(PACE.reader, t)) pace = t; } catch { /* private window */ }
const tempo = () => PACE.reader[pace];
voice.speed = tempo; voice.held = () => inHand; voice.time = t => timeFor(T(t)); voice.key = T;
/** What the page looks like with and without the voice. */
function quiet() { speed(); $('rolled').classList.toggle('off', !voice.on); dial.show(pace); Speed.spoken(voice.audio, PACE.spoken[pace]); if (voice.on) { inHand = false; $('rolled').scrollTop = 0; } }
// The buttons under the drawing, Pause and >> too: ../../shared/bar.js
const bar = new Bar({ T: show, voice, now: () => ({ steps, at, busy, turned }), number: i => number(steps[i]), go: i => (waits !== null && i !== bar.jumped && [at, at + 1].includes(i) ? go(at, waits) : go(i)), next, runOn: () => runOn(), hurried: () => { turnsFirst = false; speed(); }, named: (b, word) => put(b.querySelector('span'), word), shown: () => { const f = $('fast'); f.title = show('Fast forward'); f.setAttribute('aria-label', f.title); }, auto: { box: $('pace'), PACE } }), { auto } = bar;
list({ moves: MOVES, small, bar, cube: () => steps[at].cube, keep: () => keep() });      // the button for the list of moves (#257)
const dial = new Speed({ box: $('pace'), PACE, turned: to => { pace = to; try { localStorage.setItem(KEEP + '-pace', pace); } catch { /* private window */ } quiet(); } });      // below Auto
// Fast forward (#84): >> is always there, beside Next. A tap, at any moment, stops the voice and runs to the start of the next sub-step (starts() in guide.js), over as many screens as it takes: the turns
// are seen, three times as fast; everything else is there at once. There the screen begins as always. Pause stops it.
let turning = false;
// Next without the voice, before the turns of this page are seen (#158): the sentences are skipped at once, the turns come right after the tap, as fast as always, and then the next page. Next once more, or a page whose turns are seen: the next page at once.
let turnsFirst = false;
const skims = () => bar.rush || turnsFirst;
function speed() { drawing.rate = !skims() ? tempo() : !turning ? 1000 : bar.rush ? PACE.fast : tempo(); $('fast').className = bar.rush ? 'on' : ''; $('fast').setAttribute('aria-pressed', bar.rush); }
const runOn = () => waits !== null ? go(at, waits, true) : go(at + 1, 0, at + 1 < steps.length && !starts(steps, at + 1));

/** The outline that a sentence names: pink is a piece, cyan its place (#202). The text here is always the English one, also when the reader sees Hebrew. */
const namedIn = t => ({ pink: 'orange', cyan: 'cyan' })[/highlighted in (pink|cyan)|\bthe (cyan) (?:outline|place)/.exec(t)?.slice(1).find(Boolean)] || null;

/** The cube on a screen when so many of its turns are made, its tiles with a pink outline, and all its outlines. */
const cubeAt = (s, done) => s.cube.copy().turn(s.turn.slice(0, done).join(' ')), pink = l => l.map(place => ({ place, colour: 'orange' }));
const tilesAt = (s, done) => (s.tiles || (s.tile ? [s.tile] : [])).map(t => s.turn.slice(0, done).reduce((l, m) => moved(l, m), t));
function marksAt(s, done) {
  const going = (done ? s.acts.filter(a => a.move)[done]?.along : null) || (done ? null : s.before), tiles = tilesAt(s, done);
  return going ? going.map(({ still, ...m }) => m) : tiles.length ? pink(tiles) : done < s.turn.length || s.acts.some(a => a.marks) ? [] : s.open || s.marks;
}

/** Shows step i. One thing after the other: a sentence, then the turn it speaks of, then the next sentence. Then the cases, one by one:
 *  "Look at case 2" while its outlines fade in, time to look, the answer. A step with nothing to do goes on by itself. */
async function go(i, done = 0, fast = false) {               // done: turns of this step that the reader has made already; fast: it runs to the next sub-step
  if (i >= steps.length) return lessons.leave();                       // after the last page of a lesson: back to the step
  if (i !== at + 1 || done || fast) newText = true;                       // another place: the old sentences don't belong to it
  inHand = false; bar.free(); at = i; busy = true; turned = done; waits = null; turning = false; bar.hurry(fast); keep();
  const s = steps[i], mine = ++go.run, on = () => mine === go.run, moves = s.turn.length, tries = s.tries || [];
  const speak = async list => { for (const t of list) while (true) { await bar.gate; if (!on()) return false; if (bar.rush) { put($('subtitle'), ''); newText = true; forget(); } if (skims()) break; const h = bar.holds, ok = await voice.say([t]); if (!on()) return false; if (ok) break; if (h === bar.holds && !skims()) return false; } return true; };
  const wait = async ms => { for (let t = 0; t < ms && !skims(); t += 50 * tempo()) { await bar.gate; if (!on()) return false; await new Promise(r => setTimeout(r, 50)); } await bar.gate; return on(); };
  let cube = cubeAt(s, done), acts = s.acts;
  if (done) { let n = 0; acts = acts.slice(acts.findIndex(a => a.move && ++n === done) + 1); }
  drawing.stop(); paint(s, !tries.length); bar.says('Pause'); bar.show(false); drawing.arrows = []; drawing.signs = standing(steps, i, done);
  const rows = t => [...box.children].slice(t.row, t.row + t.rows);
  tries.forEach(t => rows(t).forEach(li => { li.hidden = true; }));     // the answers come when they are said
  box.scrollTop = 0; edges();
  let tiles = tilesAt(s, done), drawn = marksAt(s, done);             // the moves of a case: the pink outline stays on the tile; drawn: the outlines that are on the cube now
  const orange = () => pink(tiles);
  // other hidden faces: the cube grows or shrinks softly (#271). The words don't wait for it, all else that is drawn does
  const placed = drawing.look(needed(steps)[i], cube, drawn, done || fast || turnsFirst || matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : PACE.zoom).then(ok => ok && on());
  if (bar.looks(i)) { put($('subtitle'), ''); if (!(await wait(PACE.autoLook))) return; }
  let grown = Promise.resolve();                                                              // the arrows have grown: only then may an outline flash, one drawing at a time
  const glowing = async (text, marks, said) => { const colour = namedIn(text); if (!colour || skims() || !marks.some(m => m.colour === colour) || matchMedia('(prefers-reduced-motion: reduce)').matches) return true; let over = false; said.then(() => { over = true; }); await placed; await grown; return !on() || drawing.glow(cube, marks, colour, () => over || skims(), () => bar.paused); };
  // a sentence, and while it is said the outlines fade in; the one that it names flashes until it is over
  const point = async (text, marks) => { const saying = speak([text]), [said, there] = await Promise.all([saying, wait(PACE.firstWords).then(async ok => ok && await placed && await drawing.fade(cube, drawn, marks, namedIn(text) ? PACE.outlineNamed : PACE.outline) && glowing(text, marks, saying))]); drawn = marks; return said && there; };
  for (const a of acts) {
    if (a.signs && !set.now.signs) continue;                          // nothing to explain
    if (a.move && s.together) title(s, (s.start || 0) + done);
    const arrows = a.arrows || a.move && !s.sequence && [['turn', a.move]];                // before a turn that isn't one of a row: which way it goes
    if (arrows) { const [c, d] = [cube, drawn]; grown = placed.then(ok => ok && drawing.grow(c, d, arrows, a.move ? PACE.arrow / 2 : PACE.arrow)); }               // nobody waits for them; they stay until the first turn
    if (a.lit) { if (!(await placed)) return; drawing.pale = a.lit; drawing.show(cube, drawn); }                         // one part of the cube has its full colour while it is said (#80)
    if (a.flash && !skims()) {                                                                // the squares that the sentence speaks of (#93)
      const said = speak([a.say]), [ok, there] = await Promise.all([said, placed.then(ok => ok && drawing.flash(cube, [...drawn, ...a.flash], 'cyan', said, () => bar.paused))]);
      if (!ok || !there || !on()) return; drawing.show(cube, drawn);
    } else if (a.marks && a.say) { if (!(await point(a.say, a.marks))) return; }
    else if (a.marks) { if (!(await placed) || !(await drawing.fade(cube, drawn, a.marks, PACE.soonOutline)) || !on()) return; drawn = a.marks; }
    else if (!a.rest && (a.say || !a.move)) { const text = a.say || a, saying = speak([text]), there = glowing(text, drawn, saying); if (!(await saying) || !(await there)) return; }
    if (a.rest && !(await wait(PACE.beforeMoves))) return;
    if (!a.move) continue; if (!(await placed)) return;
    const along = a.along || orange(); drawing.arrows = []; await bar.gate; if (!on()) return;
    turning = true; speed(); if (!(await drawing.play(cube, [a.move], along)) || !on()) return; turning = false; speed();
    cube = cube.copy().turn(a.move); tiles = tiles.map(t => moved(t, a.move)); drawn = along.map(m => (m.still ? m : { ...m, place: moved(m.place, a.move) }));
    turned = ++done; keep(true); if (done === moves && s.together) title(s);
    if (turnsFirst && done === moves) { await bar.gate; if (on()) go(i + 1); return; }
  }
  for (const [k, t] of tries.entries()) {
    if (!(await placed)) return; if (k) { drawn = s.open || s.marks; drawing.show(cube, drawn); }
    if (!(await point(SAY.look(t.number), t.all)) || !(await wait(PACE.beforeMoves))) return;
    rows(t).forEach(li => { li.hidden = false; li.classList.add('new'); });
    if (!t.line) where(s, true);
    box.scrollTop = 0; outlines(s, t.row);
    // why it doesn't fit: the outline that the sentence speaks of flashes while it is said
    if (t.line) {
      if (!(await speak(t.say.slice(0, 1)))) return;
      const why = speak(t.say.slice(1)), [said, there] = await Promise.all([why, drawing.flash(s.after, t.line.marks, t.line.why, why, () => bar.paused)]);
      if (!said || !there) return;
    } else if (!(await speak(t.say))) return;
    if (k < tries.length - 1 && !(await wait(PACE.afterCase))) return;
  }
  if (!(await placed)) return; drawing.signs = standing(steps, i, moves); if (!tries.length) drawing.show(cube, s.marks);
  if (bar.rush && !s.end) { await bar.gate; if (on()) runOn(); return; }
  if (s.end) auto.end();
  if (auto.on) {
    await auto.rest(s.wait ? auto.after(moves) : PACE.nextPage, tempo, () => bar.gate, () => !on() || bar.rush); if (!on()) return;
    if (bar.rush) return runOn();
    if (auto.on) return go(at + 1);
  }
  busy = false; bar.hurry(false); bar.says('Repeat'); bar.show(s.wait);
  if (!s.wait && !s.end) { await new Promise(r => setTimeout(r, PACE.nextPage / tempo())); if (await bar.left()) { if (on() && !busy) bar.show(true); return; } if (on() && !busy) go(i + 1); }
}
go.run = 0;
/** The outlines of the case in line i: one that doesn't fit, now or on a tile before, or the one that fits, with its checks under it. */
function outlines(s, i) { const l = s.lines[i], li = box.children[i]; drawing.show(s.after, l.marks || s.marks); [...box.children].forEach(e => e.classList.toggle('now', e === li && !!l.marks)); edges(); }
/** It stops, and shows the end of the screen. done: after so many of its turns, to go on from there. */
function halt(done = null, open = false) {
  if (steps.length) { drawing.faces = needed(steps)[at]; drawing.sat = null; }
  if (!$('guide').hidden && steps.length) keep();                     // the list too: "My cubes" goes on at the same turn
  const s = steps[at], part = done !== null && (open || done < s.turn.length); go.run++; auto.end(); busy = turning = false; bar.hurry(false); turned = part ? done : s.turn.length; waits = part ? done : null;
  bar.free(); voice.stop(); drawing.stop(); drawing.arrows = []; const y = box.scrollTop; paint(s); box.scrollTop = y; edges(); stands(); if (part && s.together) title(s, (s.start || 0) + done); else title(s); bar.says(part ? 'Go on' : 'Repeat'); bar.show(true);
}
/** The screen while nothing moves: its end, or where it waits. */
function stands() { const s = steps[at]; drawing.signs = standing(steps, at, waits ?? s.turn.length); if (waits === null) drawing.show(s.after, s.marks); else drawing.show(cubeAt(s, waits), marksAt(s, waits)); }
function next() {
  if (waits !== null) { go(at, waits); return; }
  if (at >= steps.length - 1 && !lessons.helping) return;
  if (voice.on && !auto.on || !busy || skims() || turned >= steps[at].turn.length) { go(at + 1); return; }
  turnsFirst = true; speed(); voice.stop(); if (bar.paused) { bar.goOn(); bar.show(false); }
}
/** The step of the guide that a screen is in; 6a, 6b and 6c are three. */
const number = s => (s.lesson ? Object.keys(LESSONS).indexOf(s.lesson) + 1 : s.done ? 9 : s.place?.part === 6 ? 6 + ({ white: .2, centres: .3 }[s.place.stage] || .1) : s.place?.part || s.first || 2);
// the voice, on or off: for every cube, and the next visit (before 2026-12-25 it was kept with each cube)
const heard = () => { try { const t = localStorage.getItem(KEEP + '-sound'); return t && t === 'on'; } catch { return null; } };
function speaker() { const b = $('sound'); b.className = voice.on ? '' : 'muted'; b.title = show(voice.on ? 'Turn the voice off' : 'Turn the voice on'); b.setAttribute('aria-label', b.title); quiet(); }
/** Off or on in the middle: it goes on from the sentence that is there. On when the step is over: the step is said again. */
$('sound').onclick = () => { voice.turn(!voice.on); try { localStorage.setItem(KEEP + '-sound', voice.on ? 'on' : 'off'); } catch { /* private window */ } speaker(); keep(); if (!steps.length) return; bar.show(bar.waits); if (voice.on && !busy) go(at, waits || 0); else roll(); };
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
$('again').onclick = () => {
  halt(); go(0);
  put($('where'), 'Your cube must look like this, or press Home.');
};
$('restart').onclick = () => { halt(); introduced = false; lessons.drop(); newPhotos(); };
const opener = wayBack({ key: KEEP, screens: SCREENS, screen, halt, opens: { tutorial: () => screen('tutorial'), bank: () => $('choose').click(), library, mix: () => (mixed ? screen('mix') : false), check: () => { if (!now || !read) return false; now.show(); if (entered) follow(); } } });      // "Back", beside it
const out = $('out').onclick; $('out').onclick = () => {      // from a lesson over a step: to the step; from another one: to the Tutorial; from the introduction of a new cube: to where it was opened, when the lesson's own place in the history is gone
  if (!lessons.helping) { if (!inLesson()) return out(); halt(); return screen('tutorial'); }
  const begins = introduced; introduced = false; lessons.leave(); if (!begins) return;
  let gone = false; const on = () => { if (!gone) { gone = true; out(); } }; addEventListener('popstate', on, { once: true }); setTimeout(on, 400);
};
function newPhotos() { photos = []; look(); screen('photos'); }
// the other way: from the start of the case that the reader is in; if it has been turned already, from the next one, and this screen goes on as it was
document.querySelectorAll('[data-way]').forEach(b => { b.onclick = () => { if (b.dataset.way === wayNow()) return; mine.setLink(null); const r = steps[at].round, later1 = inside(), one = wayAt(way, r) === b.dataset.way; way = changed(way, r + later1, b.dataset.way); steps = script(start, cases, way, from, later);
  if (!later1) { bar.jumped = -1; go(steps.findIndex(s => s.round === r)); return; }
  keep(); pressed(); if (one || steps[steps.length - 1].round === r) where(steps[at], true); else put($('where'), `${b.dataset.way === 'quick' ? 'Advanced' : 'Step by step'}: after this case`);
}; });
document.onkeydown = e => { if ($('guide').hidden || e.target.closest('button,a')) return; const on = lang === 'he' ? 'ArrowLeft' : 'ArrowRight'; if (e.key === on) $($('next').hidden ? 'fast' : 'next').click(); else if (/^Arrow(Left|Right)$/.test(e.key)) $('back').click(); if (e.key === ' ') { e.preventDefault(); $('pause').click(); } };
addEventListener('resize', () => { if (!$('check').hidden) checked(); if (!$('guide').hidden && !busy) stands(); });

// ---- the language: English, or Hebrew by the button (?lang=he opens it in Hebrew); the reader's choice is kept.
const fixed = [];                                                    // the texts that stand in index.html
for (const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); w.nextNode();) { const n = w.currentNode, en = n.data.trim(); if (en && !n.parentNode.closest('script,.lang,[data-own]')) fixed.push([t => { n.data = n.data.replace(n.data.trim(), () => t); }, en]); }
for (const e of document.querySelectorAll('[aria-label]:not([data-own])')) fixed.push([t => e.setAttribute('aria-label', t), e.getAttribute('aria-label')]);
fixed.push([t => { document.title = t; }, document.title]);
menu({ version: VERSION, notes: NOTES, ...ABOUT, settings: set, hold: (on, left) => bar.menu(on, left) });
top({ lost: $('lostBtn'), again: $('again'), back: $('out'), home: $('restart'), settings: set });      // icons at the top of the guiding, and the gear (#275)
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
  const l = lang === 'he' ? 'en' : 'he', on = !$('guide').hidden; let from1 = null;      // from1: it waited after so many turns
  try { localStorage.setItem(KEEP + '-lang', l); } catch { /* private window */ }
  window.history.replaceState(null, '', location.pathname + location.hash);
  if (on) { const plays = auto.on; from1 = waits; halt(); auto.on = plays; } wake();      // Auto plays on in the other language
  language(l);
  if (on) go(at, from1 || 0); else if (photos.length) thumbs();
}; });
language(document.documentElement.lang);

// Opened again: the first screen, with "My cubes". A reload, or an address with a cube: that cube, where it was.
const given = location.hash;
const goOn = (k, still) => { way = k.way; voice.on = heard() ?? k.sound; return begin(new Cube(k.colours, k.tiles), k.from, k, still); };
voice.on = heard() ?? kept()?.sound !== false;
screen('photos');
if (!given.startsWith('#cube=')) mine.setLink(null);
if (/^#(ready|learn)=/.test(given)) linked(given);
if (given.startsWith('#cube=')) try { const t = decodeURIComponent(given.slice(6)), k = long(t); if (k) { address('cube=' + t); goOn(k, true).catch(() => screen('photos')); } } catch { /* not a cube */ }
if (given.startsWith('#check=')) { const m = /^([WYBRGO]{150});((?:([FRBLUD])[1-5]{2}-\3[1-5]{2}(?:\.|$)){16})$/.exec(decodeURIComponent(given.slice(7))); if (m) { now = handPage(); check(ready({ colours: m[1], tiles: m[2].split('.').join(' ') }), null, false, '', true); follow(); page.then(() => { if (!$('check').hidden) checked(); }); } }      // (before the guide is loaded nobody knows if step 1 can begin)
if (given.startsWith('#hand=')) { const m = /^([WYBRGO-]{150})([0-5])$/.exec(given.slice(6)); if (m && !mine.hand().c) mine.setHand({ c: Object.fromEntries(CELLS.map((id, i) => [id, m[1][i]]).filter(([, k]) => k !== '-')), side: +m[2], turned: false }); if (m) enter(); }
