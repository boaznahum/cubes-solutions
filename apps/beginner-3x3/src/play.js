// "Play with the cube" (#279): a page over everything, with the cube and buttons for all moves. A finger on a layer turns it, a finger beside the cube looks round it. Undo, Scramble, Reset. The design: how-to-create-a-cube/designs/free-play/.
// Nothing of the 3x3 is in it. The app gives:  n: how many layers;  sets: the letters on the buttons, one list or two;  names: for each axis the letters of its layers, from the negative side;
//   spec(move): [axis, layers, quarter turns];  quarters(move): the same with a sign, the way it is shown;  turn(cube, moves): a new cube;  solved(cube);  pack(cube), unpack(text): a cube as a text;  scramble(): a row of moves;
//   draw(canvas, cube, turning, view, unit): one picture; false: none to be had now;  keep(text), kept(): what the browser keeps;  PACE: playTurn, playQuick, playSnap;  sound: { slide(ms), click(), stop() };  settled(): a step back in the history is done;  elsewhere(): is the address a link to something else now? Then the app opens that, with drop().
// It gives open(...), drop(), on, kept(). Nothing in index.html: the page goes at the end of <body>. The words and the looks are here.
import { CLICK_AT } from '../../shared/click.js';
import { START, angle, asCube, asSeen, held, inverse, meant, quartersAt, round, touched } from './touch.js';

const WORDS = {
  en: { title: 'Play with the cube', back: 'Back', solve: 'Solve it', hint: 'Swipe a layer to turn it. Swipe beside the cube to look round it.', turned: 'You turned', undo: 'Undo', mix: 'Scramble', reset: 'Reset', front: 'Front view', solved: 'Solved!', cube: 'The cube', moves: 'The moves', more: 'Other moves' },
  he: { title: 'לשחק עם הקובייה', back: 'חזרה', solve: 'לפתור אותה', hint: 'החליקו על שכבה כדי לסובב אותה. החליקו ליד הקובייה כדי לראות אותה מכל הצדדים.', turned: 'סובבתם', undo: 'ביטול מהלך', mix: 'ערבוב', reset: 'איפוס', front: 'מבט מלפנים', solved: 'נפתרה!', cube: 'הקובייה', moves: 'הסיבובים', more: 'סיבובים אחרים' },
};
const LOOK = `#play { position: fixed; inset: 0; z-index: 30; box-sizing: border-box; display: flex; flex-direction: column; gap: .5rem; max-width: 700px; margin: 0 auto; padding: .4rem 1rem calc(.6rem + env(safe-area-inset-bottom)); background: var(--bg); box-shadow: 0 0 0 100vmax var(--bg); overscroll-behavior: none; -webkit-user-select: none; user-select: none; -webkit-touch-callout: none; outline: none; } #play[hidden] { display: none; }
#play button { min-height: 48px; min-width: 0; margin: 0; padding: 0 .1rem; line-height: 1.15; touch-action: manipulation; -webkit-user-select: none; user-select: none; } #play button:disabled { opacity: .4; cursor: default; }
#play .head { flex: none; display: flex; align-items: center; gap: .5rem; min-height: 44px; } #play h2 { flex: 1; min-width: 0; border: 0; margin: 0; padding: 0; font-size: 1.15rem; line-height: 1.2; } #play .head button { flex: none; min-height: 44px; padding: .2rem .8rem; }
#play .box { position: relative; flex: 1 1 0; min-height: 0; } #play canvas { position: absolute; inset: 0; width: 100%; height: 100%; touch-action: none; cursor: grab; } #play .front { position: absolute; top: 0; inset-inline-end: 0; width: 64px; min-height: 46px; font-size: .8rem; color: var(--accent); }
#play .says { flex: none; display: grid; align-content: end; min-height: 2.7em; margin: 0; text-align: center; font-size: .95rem; line-height: 1.35; color: var(--muted); } #play .says b { color: var(--fg); font: 700 1.1em ui-monospace, Menlo, monospace; }
#play .moves { flex: none; display: grid; grid-template-columns: repeat(var(--n), minmax(0, 1fr)); gap: 6px 4px; direction: ltr; } #play .moves button { font: 700 1.2rem ui-monospace, Menlo, monospace; }
#play .row { flex: none; display: flex; gap: 4px; margin: 0; } #play .row button { flex: 1 1 0; font-size: .92rem; } #play .row .more { direction: ltr; }
@media (max-width: 350px) { #play { padding-inline: .7rem; } #play .row button { font-size: .82rem; } }
@media (max-height: 480px) and (min-width: 560px) { #play { max-width: 900px; display: grid; grid-template: auto 1fr auto auto / minmax(0, 1fr) minmax(0, 1.1fr); column-gap: 1rem; } #play .head { grid-area: 1 / 1 / 2 / 3; } #play .box { grid-area: 2 / 1 / 5 / 2; } #play .says { grid-area: 2 / 2; } #play .moves { grid-area: 3 / 2; } #play .row { grid-area: 4 / 2; } }`;
const TAP = 10, LONGEST = 24, ROOM = .88, SLOW = 45;      // so many points of way decide which layer is meant, and at most so many; the widest picture of the cube takes so much of the box, the rest is for the finger beside it; a picture that takes longer than SLOW ms is drawn coarser while something moves

export function freePlay({ n = 3, sets, names, spec, quarters, turn, solved, pack, unpack, scramble, draw, keep, kept, PACE, sound, settled = () => {}, elsewhere = () => false }) {
  const el = (tag, cls, ...inside) => { const e = document.createElement(tag); if (cls) e.className = cls; e.append(...inside); return e; }, key = (cls, tap) => { const b = el('button', cls); b.type = 'button'; b.onclick = tap; return b; };
  const words = () => WORDS[document.documentElement.lang] || WORDS.en, canvas = el('canvas'), title = el('h2'), says = el('p', 'says'), moves = el('div', 'moves');
  const solve = key('go solve', () => leave('solve')), out = key('back', () => leave('back')), front = key('front', () => { look = { ...START }; changed(); }), undo = key('undo', back1), mix = key('mix', mixed), reset = key('reset', again), more = key('more', () => { set = (set + 1) % sets.length; buttons(); });
  const page = el('section', '', el('div', 'head', title, solve, out), el('div', 'box', canvas, front), says, moves, el('div', 'row', undo, mix, reset, ...(sets.length > 1 ? [more] : [])));
  page.id = 'play'; page.hidden = true; page.tabIndex = -1; page.setAttribute('role', 'dialog'); page.setAttribute('aria-modal', 'true'); canvas.setAttribute('role', 'img'); says.setAttribute('aria-live', 'polite'); moves.setAttribute('role', 'group'); page.querySelectorAll('*').forEach(e => { e.dataset.own = ''; }); page.dataset.own = '';
  document.head.append(el('style', '', LOOK)); document.body.append(page);

  // What is played: start: the cube that Undo goes back to; home: the one of Reset; done: all that counts, also what still waits (a scramble is one of them); row: what still has to be shown; cube: as it is without these.
  let job = null, start = null, home = null, cube = null, done = [], row = [], look = { ...START }, set = 0, said = null;
  let now = null, grip = null, asked = 0, ours = false, closing = false, rough = 1, last = 0;      // now: the turn on the screen; grip: what the finger has; ours: the step in the history is this page's; rough: coarser pictures on a slow phone
  const fingers = new Map(), turns = () => round(look.yaw), unit = () => Math.min(canvas.clientWidth, canvas.clientHeight) * ROOM / (n * Math.sqrt(3));      // CSS points for one piece: whichever way it is turned, the cube is never wider than its diagonal

  // ---- the picture
  const show = () => {
    asked = 0; if (page.hidden || !canvas.clientWidth) return; const moving = !!now || !!grip, t = performance.now();
    if (moving && last && t - last < 400) { if (t - last > SLOW && rough > .4) rough *= .85; } last = moving ? t : 0;
    const r = Math.max(1, Math.min(devicePixelRatio || 1, 3) * (moving ? rough : 1)), w = Math.round(canvas.clientWidth * r), h = Math.round(canvas.clientHeight * r);
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    if (draw(canvas, cube, now && { axis: now.axis, layers: now.layers, angle: now.angle }, held(look), unit() * r) === false) setTimeout(paint, 300);      // the phone took the picture away: a little later again
  }, paint = () => { asked ||= requestAnimationFrame(show); };
  function say() {
    const w = words(); title.textContent = w.title; out.textContent = w.back; solve.textContent = w.solve; undo.textContent = w.undo; mix.textContent = w.mix; reset.textContent = w.reset; front.textContent = w.front; page.setAttribute('aria-label', w.title); canvas.setAttribute('aria-label', w.cube); moves.setAttribute('aria-label', w.moves); more.setAttribute('aria-label', `${w.more}: ${more.textContent}`);
    if (!said) says.textContent = w.hint; else if (said === 'solved') says.textContent = w.solved; else { const b = el('b', '', asSeen(said, turns())); b.dir = 'ltr'; says.replaceChildren(el('span', '', `${w.turned} `, b)); }
  }
  function buttons() {
    const l = sets[set]; moves.style.setProperty('--n', l.length); moves.replaceChildren(...["", "'"].flatMap(p => l.map(c => { const b = key('', () => play(asCube(c + p, turns()))); b.textContent = c + p; b.dataset.own = ''; return b; })));
    const other = sets[(set + 1) % sets.length]; more.textContent = other.slice(0, 3).join(' '); say();
  }
  const aside = () => Math.abs(look.yaw - START.yaw) > 1 || Math.abs(look.pitch - START.pitch) > 1;
  function state() { undo.disabled = !done.length; front.hidden = !aside(); solve.hidden = !job?.solve; solve.disabled = solved(now || row.length ? whole() : cube); }
  function changed() { state(); say(); paint(); save(); }
  /** The cube when all that waits is done. */
  const whole = () => [now?.move, ...row].filter(Boolean).reduce((c, m) => turn(c, m), cube);
  function save() { if (job) keep(JSON.stringify({ form: 1, kind: job.kind, start: pack(start), home: pack(home), done, look })); }

  // ---- the turns. Nothing is refused while something turns: it waits in the row, and then they go faster
  function turnTo(axis, layers, from, to, ms, move, then = () => {}, click = false) {
    const t0 = performance.now(), me = now = { axis, layers, move, angle: from, end: () => { if (now !== me) return; now = null; if (click) sound?.click(); if (move) { cube = turn(cube, move); said = (solved(cube) && wasOpen() ? 'solved' : move); } then(); } };
    const go = t => {
      if (now !== me) return; const f = Math.max(0, Math.min(1, (t - t0) / ms)); me.angle = from + (to - from) * (1 - (1 - f) ** 3); if (click && f >= CLICK_AT) { click = false; sound?.click(); }
      if (f < 1) { show(); requestAnimationFrame(go); } else { me.end(); next(); }
    }; requestAnimationFrame(go);
  }
  function next() {
    if (now || grip || !row.length) { state(); say(); paint(); return; }
    const m = row.shift(), [axis, layers] = spec(m), ms = row.length ? PACE.playQuick : PACE.playTurn, layer = layers.length < n; if (layer) sound?.slide(ms);
    turnTo(axis, layers, 0, quarters(m) * Math.PI / 2, ms, m, () => {}, layer); state();
  }
  /** A button while a finger holds a layer: the layer lets go, so that `done` has the moves in their order. */
  const loose = () => { if (grip?.m) { grip = null; now = null; } };
  function play(m) { loose(); done.push(m); row.push(m); save(); next(); }
  /** "Solved!" is said only if it wasn't all the time: a solved cube after R R' has nothing to tell. */
  const wasOpen = () => !solved(start) || done.some(m => m.includes(' '));
  /** All that waits is done at once. */
  function finish() { loose(); now?.end(); for (const m of row) cube = turn(cube, m); row = []; }
  function back1() { loose(); const m = done.pop(); if (!m) return; if (m.includes(' ')) { finish(); cube = turn(cube, inverse(m)); said = null; changed(); } else { row.push(inverse(m)); save(); next(); } }
  function mixed() { finish(); const m = scramble(); done.push(m); cube = turn(cube, m); said = null; changed(); }
  function again() { finish(); start = cube = home; done = []; said = null; look = { ...START }; changed(); }

  // ---- the finger: it begins on a layer and turns it, or beside the cube and turns the view. That is decided when it comes down, and not again. Two fingers always turn the view
  const at = e => { const r = canvas.getBoundingClientRect(), u = unit(); return [(e.clientX - r.left - r.width / 2) / u, (r.top + r.height / 2 - e.clientY) / u]; };
  const closes = ({ m, angle: a }) => turnTo(m.axis, [m.layer - (n - 1) / 2], a, 0, PACE.playSnap, null);
  const nameOf = (axis, layer, q) => { const l = names[axis][layer], k = ((q % 4) + 4) % 4; return !k ? null : k === 2 ? l + '2' : Math.sign(quarters(l)) === (k === 1 ? 1 : -1) ? l : l + "'"; };
  canvas.onpointerdown = e => {
    if (e.button) return; try { canvas.setPointerCapture(e.pointerId); } catch { /* it is gone already */ } fingers.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (fingers.size > 1) { const g = grip; grip = { orbit: true }; if (g?.m) closes(g); return; }
    finish(); state(); say(); const hit = touched(at(e), look, n / 2); grip = hit ? { hit, from: at(e), px: [e.clientX, e.clientY], trail: [[e.timeStamp, 0]] } : { orbit: true };
  };
  canvas.onpointermove = e => {
    const f = fingers.get(e.pointerId); if (!f || !grip) return; const dx = e.clientX - f.x, dy = e.clientY - f.y; f.x = e.clientX; f.y = e.clientY;
    if (grip.orbit) { const k = 57.3 / (unit() * n / 2 * Math.sqrt(1.5)) / fingers.size; look = { yaw: look.yaw - dx * k, pitch: Math.max(-80, Math.min(80, look.pitch + dy * k)) }; front.hidden = !aside(); paint(); return; }
    const p = at(e), d = [p[0] - grip.from[0], p[1] - grip.from[1]], far = Math.hypot(e.clientX - grip.px[0], e.clientY - grip.px[1]);
    if (!grip.m) { if (far < TAP) return; grip.m = meant(grip.hit, d, look, n, far < LONGEST ? .12 : -1); if (!grip.m) return; const a = angle(grip.m, d); grip.start = Math.sign(a) * Math.min(Math.abs(a), TAP / unit() / grip.m.per); }      // the layer begins where the finger was sure, without a jump; no more than that is taken off, because a slow phone reports a whole flick at once
    grip.angle = Math.max(-Math.PI, Math.min(Math.PI, angle(grip.m, d) - grip.start)); grip.trail.push([e.timeStamp, grip.angle]); while (grip.trail.length > 2 && grip.trail[1][0] < e.timeStamp - 80) grip.trail.shift();      // the last 80 thousandths by the finger's own clock: on a slow phone the page hears of it late
    now = { axis: grip.m.axis, layers: [grip.m.layer - (n - 1) / 2], angle: grip.angle, end() { now = null; } }; paint();
  };
  const up = lost => e => {
    if (!fingers.delete(e.pointerId)) return; if (grip?.orbit) { if (!fingers.size) { grip = null; changed(); next(); } return; }
    const g = grip; grip = null; if (!g?.m) return next(); if (lost) return closes(g);
    const [t0, a0] = g.trail[0], q = quartersAt(g.angle, (g.angle - a0) / Math.max(16, e.timeStamp - t0)), m = nameOf(g.m.axis, g.m.layer, q); if (!m) return closes(g);
    done.push(m); save(); turnTo(g.m.axis, [g.m.layer - (n - 1) / 2], g.angle, q * Math.PI / 2, PACE.playSnap, m, () => {}, true); state();
  };
  canvas.onpointerup = up(false); canvas.onpointercancel = up(true);

  // ---- open, and every way back: "Back", "Solve it", the phone's own Back, Escape
  function shut() { finish(); grip = null; fingers.clear(); save(); sound?.stop?.(); page.hidden = true; document.documentElement.style.overflow = ''; }
  function leave(how) { if (page.hidden) return; shut(); const j = job; job = null; if (ours) { ours = false; closing = true; history.back(); } j.back({ cube, start, done: [...done], how }); }
  const mark = own => { try { history[own ? 'pushState' : 'replaceState']({ play: job.kind, own: true }, ''); return true; } catch { return false; } };
  page.onkeydown = e => {
    e.stopPropagation(); if (e.key === 'Escape') return leave('back'); if (e.altKey || e.repeat && e.key.length > 1) return;
    if (e.ctrlKey || e.metaKey) { if (e.key.toLowerCase() === 'z') { e.preventDefault(); back1(); } return; }
    const c = [e.key.toUpperCase(), e.key.toLowerCase()].find(c => c.length === 1 && sets.some(l => l.includes(c))); if (c) play(asCube(c + (e.shiftKey ? "'" : ''), turns()));
  };
  addEventListener('popstate', () => { if (elsewhere()) { closing = false; return; } if (closing) { closing = false; settled(); } else if (!page.hidden) { ours = false; const j = job; shut(); job = null; j.back({ cube, start, done: [...done], how: 'phone' }); settled(); } });
  new MutationObserver(say).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  new ResizeObserver(() => { if (!page.hidden) show(); }).observe(canvas); for (const t of ['visibilitychange', 'picturelost']) document.addEventListener(t, () => paint()); addEventListener('pageshow', () => paint());

  return {
    get on() { return !page.hidden; },
    /** kind: a word of the app, from where it was opened;  from: { start, home, done, look }, cubes: home: the one of Reset;  solve: is there a button "Solve it"?  reload: the page was loaded again while this was open, and its step in the history is there still;  back({ cube, start, done, how }). */
    open({ kind, from, solve: can = false, reload = false, back }) {
      job = { kind, solve: can, back }; ({ start, home = start } = from); done = [...(from.done || [])]; look = { ...START, ...from.look }; row = []; now = grip = null; said = null; set = 0; cube = done.reduce((c, m) => turn(c, m), start);
      page.hidden = false; document.documentElement.style.overflow = 'hidden'; ours = mark(!reload); closing = false; buttons(); state(); show(); save(); page.focus({ preventScroll: true });
    },
    /** Shut without a word: a link opens something else. */
    drop() { if (page.hidden) return; shut(); job = null; ours = false; },
    /** What was played last on this phone: { kind, start, home, done, look }, or null. */
    kept() { try { const k = JSON.parse(kept()); return k && k.form === 1 ? { ...k, start: unpack(k.start), home: unpack(k.home) } : null; } catch { return null; } },
  };
}
