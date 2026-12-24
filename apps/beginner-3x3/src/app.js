// The page: photos -> check. Everything runs in the browser.
import { onto, findFace, readFace } from './photos.js';
import { assemble } from './assemble.js';
import { NAMES, legal } from './legal.js';
import { Drawing, placeOf } from './draw.js';

const $ = id => document.getElementById(id), SCREENS = ['photos', 'corners', 'which', 'check'];
const screen = name => { SCREENS.forEach(s => { $(s).hidden = s !== name; }); $('name').hidden = name === 'check'; scrollTo(0, 0); };
const pause = ms => new Promise(r => setTimeout(r, ms));

// ---- 1. photos
let photos = [], open = null;                                      // photo: {img, small, q, sure}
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
  photos.push(Object.assign(p, findFace(p.img)));
}
function thumbs() {
  $('thumbs').replaceChildren(...photos.map((p, i) => {
    const b = document.createElement('button'), c = document.createElement('canvas'), s = document.createElement('span');
    c.width = 240; c.height = Math.round(240 * p.img.h / p.img.w);
    net(c, p); s.textContent = !p.sure ? 'Tap: show the corners' : p.again ? 'Take it again' : 'Found';
    b.className = p.sure && !p.again ? '' : 'bad'; b.setAttribute('aria-label', `Photo ${i + 1}: ${s.textContent}`); b.append(c, s); b.onclick = () => corners(p);
    return b;
  }));
}
function net(c, p, dots) {
  const g = c.getContext('2d'), k = c.width / p.img.w;
  g.drawImage(p.small, 0, 0, c.width, c.height);
  g.strokeStyle = p.sure || dots ? '#00e08a' : '#ff4d4d'; g.lineWidth = Math.max(2, c.width / 160);
  for (let i = 0; i < 4; i++) for (const [a, b] of [[[i / 3, 0], [i / 3, 1]], [[0, i / 3], [1, i / 3]]]) { g.beginPath(); g.moveTo(...onto(p.q, ...a).map(v => v * k)); g.lineTo(...onto(p.q, ...b).map(v => v * k)); g.stroke(); }
  if (dots) for (const [x, y] of p.q) { g.beginPath(); g.arc(x * k, y * k, c.width / 28, 0, 7); g.fillStyle = 'rgba(0,224,138,.45)'; g.fill(); g.stroke(); }
}
function look() {
  photos.forEach(p => { p.again = false; });
  thumbs();
  const say = t => { $('problem').textContent = t; }, list = a => a.map(c => NAMES[c]).join(' and ');
  if (photos.some(p => !p.sure)) return say('Tap the red photos and show me the corners.');
  if (photos.length < 6) return say(photos.length ? `${6 - photos.length} more to go.` : '');
  if (photos.length > 6) return say('There are more than six photos. Tap the extra ones and remove them.');
  const r = assemble(photos.map(p => readFace(p.img, p.q)));
  if (r.error === 'twice') return say(`Two photos show the ${list(r.twice)} face, and the ${list(r.missing)} face is missing. The middle square tells which face it is. Remove one and add the other.`);
  if (r.error) {
    photos.forEach((p, i) => { p.again = r.photos.includes(i); }); thumbs();
    return say(`The six photos don't fit together.${r.photos.length ? ' The red ones fit least: tap them, remove them, and take them again.' : ''} Look that no lamp or window shines on the face, and that no layer was turned between the photos.`);
  }
  say('');
  if (r.cubes.length === 1) return check(r.cubes[0], r.unsure);
  screen('which');
  $('cubes').replaceChildren(...r.cubes.map((cube, i) => { const b = document.createElement('button'), c = document.createElement('canvas'); c.className = 'cube'; b.setAttribute('aria-label', `Cube ${i + 1}`); b.append(c); b.onclick = () => check(cube, []); return b; }));
  [...$('cubes').querySelectorAll('canvas')].forEach((c, i) => new Drawing(c).show(r.cubes[i]));
}
$('files').onchange = async e => {
  const files = [...e.target.files], bad = [];
  e.target.value = '';
  for (const [i, f] of files.entries()) { $('problem').textContent = `Reading photo ${i + 1} of ${files.length}…`; await pause(20); try { await add(f); } catch (x) { bad.push(x.message); } thumbs(); }
  look();
  if (bad.length) $('problem').textContent = bad.join(' ');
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
$('cornersOk').onclick = () => { if (open.moved) { const f = findFace(open.img, open.q); if (f.sure) open.q = f.q; } open.sure = true; open.moved = false; screen('photos'); look(); };
$('remove').onclick = () => { photos = photos.filter(p => p !== open); screen('photos'); look(); };
$('whichBack').onclick = $('no').onclick = () => { screen('photos'); };

// ---- 2. Is this your cube? The reader can put a square right
const view = new Drawing($('checkCube'));
let cube = null, picked = null, unsure = [];
function check(c, hard = []) { cube = c.copy(); unsure = hard; picked = null; screen('check'); checked(); }
function checked() {
  const r = legal(cube.colours), marks = r.ok ? unsure : r.squares;
  view.show(cube, picked ? [{ ids: [picked], colour: 'cyan' }] : marks.length ? [{ ids: marks, colour: 'orange' }] : []);
  $('warn').textContent = r.ok ? (unsure.length ? 'The squares with an orange frame were hard to read. Compare them well.' : '') : `${r.why}${r.unsolvable ? '' : ' Compare, and tap the wrong squares.'}`;
  $('yes').disabled = !r.ok;
  $('palette').hidden = !picked;
  $('palette').replaceChildren(...Object.keys(NAMES).map(k => { const b = document.createElement('button'); b.style.background = { Y: '#ffd800', W: '#fff', B: '#1f55d0', G: '#1d9b4e', R: '#c8202e', O: '#ff7f1f' }[k]; b.setAttribute('aria-label', NAMES[k]); b.setAttribute('aria-pressed', !!picked && cube.colours[picked] === k); b.onclick = () => { cube.colours[picked] = k; unsure = unsure.filter(id => id !== picked); picked = null; checked(); }; return b; }));
}
$('checkCube').onclick = e => { const id = view.squareAt(e.offsetX, e.offsetY); picked = id && placeOf(id) ? id : null; checked(); };      // (a centre is never wrong: it names the face)
addEventListener('resize', () => { if (!$('check').hidden) checked(); });
screen('photos');
