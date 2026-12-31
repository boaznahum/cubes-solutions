// The first screen's photos (#236): camera or gallery -> the six photos, each with its number and a trash icon -> the four dots where the app doesn't find the side -> one Polaris, or several. What it does with them is said in a line at the bottom of the screen.
// album({screen, T, found}): found(cubes, unsures, number of the first photo) gives the way on, a function: "Is this your cube?", or the question which one it is.
import { trash } from '../../shared/cubes.js';
import { assemble } from './assemble.js';
import { LINES } from './find.js';
import { findFace, onto, readFace } from './photos.js';

const $ = id => document.getElementById(id), pause = ms => new Promise(r => setTimeout(r, ms));
export function album({ screen, T, found }) {
  let photos = [], open = null, told = '', coming = 0, onward = null;      // a photo: {n, small: a canvas, img: its points, q: the corners, sure, again: what is wrong with it}; coming: so many are still to be read; onward: where these six lead to
  async function add(file) {
    const im = new Image(), url = URL.createObjectURL(file); im.src = url;
    try { await im.decode(); } catch { throw new Error(`${file.name}: this browser can't open the photo. Use a JPG or PNG.`); } finally { URL.revokeObjectURL(url); }
    const c = document.createElement('canvas'), k = Math.min(1, 900 / Math.min(im.width, im.height)); c.width = Math.round(im.width * k); c.height = Math.round(im.height * k);
    const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0, c.width, c.height);
    const p = { small: c, img: { data: g.getImageData(0, 0, c.width, c.height).data, w: c.width, h: c.height } }; await pause(20);
    Object.assign(p, findFace(p.img)); p.n = 1; while (photos.some(o => o.n === p.n)) p.n++;      // a photo keeps its number when another one goes
    photos = [...photos, p].sort((a, b) => a.n - b.n);
  }
  function thumbs() {
    $('thumbs').replaceChildren(...photos.map(p => {
      const tile = document.createElement('div'), foot = document.createElement('div'), n = document.createElement('b'), b = document.createElement('button'), c = document.createElement('canvas'), s = document.createElement('span');
      c.width = 240; c.height = Math.round(240 * p.img.h / p.img.w); net(c, p); const state = !p.sure ? 'Tap: show the corners' : p.again || 'Found'; s.textContent = T(state);
      tile.className = p.sure && !p.again ? '' : 'bad'; b.type = 'button'; b.setAttribute('aria-label', T(`Photo ${p.n}: ${state}`)); b.append(c, s); b.onclick = () => corners(p);
      n.textContent = p.n; foot.append(n, trash(T(`Remove photo ${p.n}`), () => away(p))); tile.append(b, foot); return tile;
    }), ...Array.from({ length: coming }, () => { const e = document.createElement('i'); e.setAttribute('aria-hidden', 'true'); return e; }));
    $('begin').classList.toggle('six', !!photos.length || !!coming);
  }
  /** The photos that the text speaks of are brought on the screen, above the text at its bottom. */
  function toRed() {
    const red = [...$('thumbs').querySelectorAll('.bad')].map(e => e.getBoundingClientRect()); if (!red.length) return;
    const top = red[0].top - 8, hidden = red[red.length - 1].bottom + 8 - (innerHeight - $('reading').offsetHeight); scrollBy(0, top < 0 ? top : Math.max(0, Math.min(top, hidden)));
  }
  const listed = l => (l.length === 1 ? `${l[0]}` : `${l.slice(0, -1).join(', ')} and ${l[l.length - 1]}`), called = l => `photo${l.length > 1 ? 's' : ''} ${listed(l.map(p => p.n))}`, Called = l => 'P' + called(l).slice(1);
  function away(p) { photos = photos.filter(o => o !== p); if (coming) thumbs(); else look(); }
  /** While the app works on the photos: how far it is, and at the end a sand clock (#62, #66). */
  function busy(text, part = 0, sand = false) { const e = $('reading'); told = text; e.textContent = T(text); e.classList.toggle('busy', !!text); e.classList.toggle('sand', sand); e.style.setProperty('--part', `${Math.round(part * 100)}%`); }
  const tell = t => { told = t; $('reading').textContent = T(t); toRed(); }, forth = f => { onward = f; $('onward').hidden = !f; };      // "Go on": forward again from the photos to where they led, at once, while nothing was changed (#70)
  $('onward').onclick = () => onward();
  for (const id of ['files', 'shot']) if ('oncancel' in $(id)) {      // the phone may need some seconds before it gives the photos to the page
    let before = ''; $(id).addEventListener('click', () => { before = told; busy('Waiting for your photos…'); }); $(id).addEventListener('cancel', () => { busy(''); tell(before); });
  }
  function net(c, p, dots) {
    const g = c.getContext('2d'), k = c.width / p.img.w; g.drawImage(p.small, 0, 0, c.width, c.height); g.strokeStyle = p.sure || dots ? '#00e08a' : '#ff4d4d'; g.lineWidth = Math.max(2, c.width / 160);
    for (const [[a, b]] of LINES) { g.beginPath(); g.moveTo(...onto(p.q, ...a).map(v => v * k)); g.lineTo(...onto(p.q, ...b).map(v => v * k)); g.stroke(); }
    if (dots) for (const [x, y] of p.q) { g.beginPath(); g.arc(x * k, y * k, c.width / 28, 0, 7); g.fillStyle = 'rgba(0,224,138,.45)'; g.fill(); g.stroke(); }
  }
  /** The phone may empty every canvas while the page is in the background, and the camera sends it there: back in the page the photos are put back from what was read (#196). */
  function back() {
    if (document.hidden) return; photos.forEach((p, i) => { p.small.getContext('2d').putImageData(new ImageData(p.img.data, p.img.w, p.img.h), 0, 0); const c = $('thumbs').children[i]?.querySelector('canvas'); if (c) net(c, p); });
    if (open && photos.includes(open)) net($('big'), open, true);
  }
  for (const e of ['visibilitychange', 'picturelost']) document.addEventListener(e, back); addEventListener('pageshow', back);
  async function look() {
    const run = look.run = (look.run || 0) + 1; busy(''); forth(null); photos.forEach(p => { p.again = ''; }); thumbs();
    const lost = photos.filter(p => !p.sure); if (lost.length) return tell(`Tap ${called(lost)} and show me the corners.`);
    if (photos.length < 6) return tell(photos.length ? `${6 - photos.length} more to go.` : '');
    if (photos.length > 6) return tell('There are more than six photos. Remove the extra ones with the trash icon.');
    busy('Analyzing your cube…', 1, true); const since = performance.now(); await new Promise(r => requestAnimationFrame(() => setTimeout(r)));      // on the screen before the work begins, and long enough to read
    const r = assemble(photos.map(p => readFace(p.img, p.q))), on = r.error ? null : found(r.cubes, r.unsures, photos[0].n); await pause(Math.max(0, 600 - (performance.now() - since)));
    if (run !== look.run) return; busy(''); if ($('begin').hidden) return;
    if (r.error === 'twice') { const l = r.photos.map(i => photos[i]); l.forEach(p => { p.again = 'The same side?'; }); thumbs(); return tell(`${Called(l)} show the same side. Remove one of them, and add the side that is missing.`); }
    if (!on) {
      photos.forEach((p, i) => { p.again = r.photos?.includes(i) ? 'Take it again' : ''; }); thumbs(); const l = photos.filter(p => p.again);
      return tell(`The six photos don't fit together.${l.length ? ` ${Called(l)} ${l.length > 1 ? 'fit least: remove them and take them again' : 'fits least: remove it and take it again'}.` : ''} Look that no lamp or window shines on the side, and that nothing was turned between the photos.`);
    }
    tell(''); forth(on); on();
  }
  $('files').onchange = $('shot').onchange = async e => {
    if (e.target.files.length) forth(null); const files = [...e.target.files], bad = []; e.target.value = '';
    for (const [i, f] of files.entries()) { coming = files.length - i; busy(`Reading photo ${i + 1} of ${files.length}…`, i / files.length); thumbs(); await pause(20); try { await add(f); } catch (x) { bad.push(x.message); } }
    coming = 0; await look(); if (bad.length) $('reading').textContent = bad.map(T).join(' ');
  };
  function corners(p) {
    open = p; screen('corners'); const c = $('big'), lens = $('lens'); c.width = p.img.w; c.height = p.img.h; net(c, p, true); lens.hidden = true; let held = -1, off = [0, 0];
    const at = e => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) * c.width / r.width, (e.clientY - r.top) * c.height / r.height]; }, put = ([x, y]) => [Math.max(0, Math.min(c.width, x + off[0])), Math.max(0, Math.min(c.height, y + off[1]))];
    const closer = () => {      // under a finger nothing is seen: the place of the dot, larger, in the corner of the picture that is farther away
      const [x, y] = p.q[held], g = lens.getContext('2d'), w = c.width / 5; lens.hidden = false; lens.style[x > c.width / 2 ? 'left' : 'right'] = '8px'; lens.style[x > c.width / 2 ? 'right' : 'left'] = 'auto';
      g.fillStyle = '#000'; g.fillRect(0, 0, 240, 240); g.drawImage(p.small, x - w / 2, y - w / 2, w, w, 0, 0, 240, 240); g.lineWidth = 3; g.strokeStyle = '#00e08a'; g.beginPath(); for (const n of [1, 3]) { const [a, b] = p.q[(held + n) % 4], d = Math.hypot(a - x, b - y) || 1; g.moveTo(120, 120); g.lineTo(120 + (a - x) / d * 200, 120 + (b - y) / d * 200); } g.stroke();
    };
    c.onpointerdown = e => { const [x, y] = at(e), d = p.q.map(q => Math.hypot(q[0] - x, q[1] - y)); held = d.indexOf(Math.min(...d)); off = d[held] < c.width / 9 ? [p.q[held][0] - x, p.q[held][1] - y] : [0, 0]; p.q[held] = put([x, y]); p.moved ||= !off[0] && !off[1]; c.setPointerCapture(e.pointerId); net(c, p, true); closer(); };      // near a dot: it is moved from where it is, without a jump
    c.onpointermove = e => { if (held < 0) return; p.q[held] = put(at(e)); p.moved = true; net(c, p, true); closer(); };
    c.onpointerup = c.onpointercancel = () => { held = -1; lens.hidden = true; };
  }
  $('cornersOk').onclick = () => {
    if (open.moved) { const f = findFace(open.img, open.q); if (f.sure) open.q = f.q; }
    const same = open.sure && !open.moved, first = !open.sure; open.sure = true; open.moved = false; const more = first && photos.find(p => !p.sure); if (more) { corners(more); return; }      // the next one at once
    screen('begin'); if (same && onward) onward(); else look();
  };
  $('remove').onclick = () => { screen('begin'); away(open); };
  return { again() { thumbs(); $('reading').textContent = T(told); }, fresh() { photos = []; open = null; screen('begin'); look(); } };      // again: in the other language
}
