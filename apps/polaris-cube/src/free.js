// The screen "Turn it": the live cube and its buttons, without any guiding. What the buttons do is in live.js, how the pieces move in cube.js.
import { CORNERS, nameOf, on, solved, step as move } from './cube.js';
import { GUIDE } from './guide.js';
import { Live } from './live.js';
import { PACE } from './pace.js';
import { T } from './words.js';

const $ = id => document.getElementById(id);
const canvas = $('live'), { yaw, pitch } = GUIDE.view, view = { yaw, pitch }, OPEN = { kind: 'all', what: 60 }, CLOSE = { kind: 'all', what: -60 };      // view: from where we look; first as on all pages, then as the finger turns it
let render = null, pose = null, live = null, fine = 3, before = 0, away = 0, finger = null;      // fine: at most so many points of the picture for one of the page; less on a slow phone, while something moves; before: the time that the last one took; away: when the page was hidden or came back; finger: the one that turns the whole cube
let chosen = 'URF';      // the corner that the buttons mean, named as the cube is held now
const size = () => { const { width, height } = canvas.getBoundingClientRect(); return { width, height, one: Math.min(width, height) / 3.55 }; };      // 3.55: the turned half fits in it too
/** Where a corner is on the page, and how near to the eye. */
const spot = c => { const { width, height, one } = size(), [x, y, z] = on(render.camera(view.yaw, view.pitch), c); return { x: width / 2 + x * one, y: height / 2 - y * one, z, one }; };
/** Draws the cube as big as its place on the page; on a screen with large points twice as fine, so its edges are smooth. */
function show(now = pose) {
  pose = now; if (!render) return;
  const { width, height, one } = size(), k = Math.min(Math.max(devicePixelRatio || 1, 2), live?.busy || finger ? fine : 3), w = Math.round(width * k), h = Math.round(height * k); if (!w || !h) return;
  if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
  render.draw(canvas, pose, { ...view, scale: one * k, x: w / 2, y: h / 2 });
  const { x, y, z } = spot(CORNERS.find(c => nameOf(c) === chosen)), g = canvas.getContext('2d');      // the ring on the chosen corner; behind the cube it is faint and broken
  g.globalAlpha = z < -.2 ? .45 : 1; g.setLineDash(z < -.2 ? [one * .1 * k, one * .09 * k] : []);
  for (const [colour, line] of [['#fff', 6], ['#8a2be2', 3.5]]) { g.beginPath(); g.arc(x * k, y * k, one * .2 * k, 0, 7); g.lineWidth = line * k; g.strokeStyle = colour; g.stroke(); }
  g.globalAlpha = 1; g.setLineDash([]);
}
/** The reader's cube stays on this phone, so a reload goes on with it: the moves, the chosen corner and from where we look. form: how it is written down; another one is not read. The solved cube as it was at the start isn't kept. */
const KEEP = 'polaris-cube', FORM = 1;
function save() {
  const { from, plan } = live.keep(), as = JSON.stringify({ form: FORM, from, plan, chosen, view }), fresh = JSON.stringify({ form: FORM, from: [], plan: [], chosen: 'URF', view: { yaw, pitch } });
  try { if (as === fresh) localStorage.removeItem(KEEP); else localStorage.setItem(KEEP, as); } catch { /* not allowed here: then a reload begins again */ }
}
function goOn() {
  let k = null; try { k = JSON.parse(localStorage.getItem(KEEP)); } catch { return; }
  if (k?.form !== FORM || !live.open(k)) return;
  if (CORNERS.some(c => nameOf(c) === k.chosen)) chosen = k.chosen; if (Number.isFinite(k.view?.yaw) && Math.abs(k.view?.pitch) <= 88) Object.assign(view, { yaw: k.view.yaw, pitch: k.view.pitch });
}
/** While something moves: too few pictures in a second? Then coarser ones, the slower the phone the sooner. The time runs from a picture to the next one that the screen can take, so a finger that rests isn't slow. */
function moving(now) {
  const t = performance.now(); show(now); if (!live?.busy && !finger) return;
  const drawn = fine; requestAnimationFrame(() => {
    const took = performance.now() - t, both = Math.min(took, before); before = document.hidden || away > t ? 0 : took;      // two slow ones in a row: a single one can be anything else on the phone
    if (before && fine === drawn && both > PACE.slowFrame) fine = Math.max(1, Math.min(fine, Math.max(devicePixelRatio || 1, 2)) * Math.min(.85, Math.max(.5, Math.sqrt(PACE.slowFrame / both))));
  });
}
document.addEventListener('visibilitychange', () => { away = performance.now(); });      // a page that nobody sees gets no pictures
const can = s => live.can(s), step = (kind, back) => ({ kind, what: (kind === 'twist' ? chosen.toLowerCase() : chosen) + (back ? "'" : '') });
function changed() {
  if (!live) return; const open = live.last.open;
  $('all').textContent = T(open ? 'Twist every corner back half a click' : 'Twist every corner half a click'); $('all').className = open ? '' : 'go';
  for (const id of ['turn', 'turnBack', 'twist', 'twistBack']) $(id).setAttribute('aria-disabled', !open); $('undo').disabled = !live.canUndo;
  const text = T(open ? 'Tap a corner, then turn or twist it.\nSwipe the cube to see all its sides.' : 'In the cube shape nothing turns. First twist every corner half a click.'); if ($('say').innerText !== text) $('say').innerText = text;
  if (!live.busy && !finger) show();      // at rest: as fine as it can be
  save();
}
/** The small pictures on the buttons: the difference between the two words, each in the middle of its movement; what stays is pale. */
function small() {
  const open = move(solved(), OPEN).next;
  for (const kind of ['turn', 'twist']) { const c = $(kind + 'Shown'), { at, moving: mine } = move(open, { kind, what: kind === 'turn' ? "URF'" : "urf'" }), n = c.width = c.height = 192; render.draw(c, at(.5), { yaw, pitch, scale: n / 3.55, x: n / 2, y: n / 2, pale: q => !mine.includes(q) }); }
}
/** The screen "Turn a live cube" opens; the first time it is made. */
export const openFree = () => (made ||= make());
/** Another language, or the screen is there again: its words and its picture anew. */
export const again = () => { if (live) { changed(); show(); } };
let made = null;
async function make() { try {
  render = await import('./render.js'); render.scene();
  live = new Live({ ms: s => GUIDE.seconds[s.kind] * 1000 * (s.kind === 'cube' ? Math.abs(s.what) / 180 : 1), show: moving, changed }); globalThis.polaris = Object.assign(live, { view });      // for the tests: state() and from where we look
  small();
  const press = { all: () => live.do(can(OPEN) ? OPEN : CLOSE), left: () => live.do({ kind: 'cube', what: -90 }), right: () => live.do({ kind: 'cube', what: 90 }), turn: () => live.do(step('turn')), turnBack: () => live.do(step('turn', true)), twist: () => live.do(step('twist')), twistBack: () => live.do(step('twist', true)), undo: () => live.undo(), shuffle: () => live.scramble(), reset: () => { Object.assign(view, { yaw, pitch }); chosen = 'URF'; live.reset(); } };
  const look = () => { const e = $('say'); e.className = ''; void e.offsetWidth; e.className = 'look'; };      // a switched-off button answers too: the sentence that says what comes first shows itself
  for (const [id, f] of Object.entries(press)) $(id).onclick = () => { if (f() === false) look(); };
  const tap = e => {      // the corner nearest to the finger; of two on the same place the one in front
    const r = canvas.getBoundingClientRect(), far = c => { const p = spot(c); return Math.hypot(p.x - e.clientX + r.left, p.y - e.clientY + r.top) / p.one - p.z * .12; };
    const near = CORNERS.filter(c => spot(c).z > -1).sort((a, b) => far(a) - far(b))[0]; if (far(near) < .75) { chosen = nameOf(near); show(); save(); }
  };
  let asked = 0;      // the cube is drawn once for each picture of the screen, however often the finger is reported
  canvas.onpointerdown = e => { if (finger || e.button) return; finger = { id: e.pointerId, x: e.clientX, y: e.clientY, far: false }; canvas.setPointerCapture(e.pointerId); };
  canvas.onpointermove = e => {
    if (e.pointerId !== finger?.id) return; const dx = e.clientX - finger.x, dy = e.clientY - finger.y; if (!finger.far && Math.hypot(dx, dy) < 9) return;      // less is a tap
    const turn = 180 / Math.PI / (size().one * 1.4); view.yaw -= dx * turn; view.pitch = Math.max(-88, Math.min(88, view.pitch + dy * turn)); Object.assign(finger, { x: e.clientX, y: e.clientY, far: true });      // the cube follows the finger
    if (!live.busy) asked ||= requestAnimationFrame(() => { asked = 0; if (finger) moving(pose); });
  };
  const up = lifted => e => { if (e.pointerId !== finger?.id) return; const { far } = finger; finger = null; if (far) { if (!live.busy) show(); save(); } else if (lifted) tap(e); };
  canvas.onpointerup = up(true); canvas.onpointercancel = up(false);
  goOn(); changed(); new ResizeObserver(() => show()).observe(canvas);
  const anew = () => { if (document.hidden) return; small(); if (canvas.clientWidth && !live.busy) show(); }; document.addEventListener('picturelost', () => setTimeout(anew, 500)); document.addEventListener('visibilitychange', anew); addEventListener('pageshow', anew);      // the phone took the picture away: draw all of it again (#196), the two small ones also while this screen isn't open
} catch (e) { console.warn(e); render = null; $('play').hidden = true; $('problem').textContent = T("This browser can't draw the cube."); $('problem').hidden = false; } }
