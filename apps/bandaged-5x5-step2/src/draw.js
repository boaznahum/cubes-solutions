// Draws the cube as the guide does: from the front and right, the hidden faces floating next to it, and the guide's outlines.
import { PACE } from './pace.js';
import { arrow, drawn } from './arrows.js';
import { CELLS, PLACE, SPIN, beside, moved, pieceOf, spec } from './cube.js';
import { isPale } from './guide5.js';
import { pale6 } from './guide6.js';
import { plain } from './plain.js';
import { C30, floating, scene, solid } from './render.js';
import { show } from './words.js';

export const HEX = { Y: '#f2d21b', W: '#f4f4f0', B: '#2f7fd0', G: '#2fa35f', R: '#d8312c', O: '#f08236' };
/** The first n points of an arrow; of one with two heads, the middle ones. */
const part = (pts, n) => { const from = pts.both ? Math.floor((pts.length - n) / 2) : 0; return pts.slice(from, from + n); };
const FLOAT = { L: [-4.6, 0, 0], B: [0, 0, -4.6], D: [0, -4.6, 0] };     // the hidden faces float this far out
const AX = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
const add = (a, b, k = 1) => a.map((v, i) => v + b[i] * k);
/** The squares that the outline of a mark goes round, in pairs: the tile (or one square: a centre piece), and the other squares of its piece. only: not those. */
const outlined = ({ place, colour, only }) => { const [a, b = a] = place.split(' '); return [[a, b], ...(colour !== 'red' && !only ? pieceOf(a).filter(x => x !== a).map(x => [x, x]) : [])]; };

/** The cubes and faces of the page, the small ones too, also on a screen that is hidden now: the phone may empty every canvas while the page is in the background. Back in the page all are drawn again (#196), also the floating faces that are kept. */
const drawings = new Map(), flats = new Map();
function again() {
  if (document.hidden) return;
  for (const [el, d] of drawings) if (!el.isConnected) drawings.delete(el); else { d.behind = null; if (d.last) d.show(...d.last); }
  for (const [el, { cube, f }] of flats) if (!el.isConnected) flats.delete(el); else flat(el, cube, f);
}
const listen = () => { document.addEventListener('picturelost', again); document.addEventListener('visibilitychange', again); addEventListener('pageshow', again); };      // with the first picture: guide.js is also used without a page

/** One face, seen straight: row 1 at the top. Around it the colours of the four faces next to it: their middle squares. The tiles that touch it can have any colours (#64). */
export function flat(canvas, cube, f) {
  const w = canvas.clientWidth || flats.get(canvas)?.w || 150, r = window.devicePixelRatio || 1, g = canvas.getContext('2d'), long = cube.long(), at = id => [+id[2], +id[1]]; canvas.width = canvas.height = Math.round(w * r); listen(); flats.set(canvas, { cube, f, w });
  const u = canvas.width / 7, box = (x, y, X, Y, colour) => { g.fillStyle = '#1f1f1c'; g.fillRect(x * u, y * u, (X - x) * u, (Y - y) * u); g.fillStyle = colour; const e = u * .05; g.fillRect(x * u + e, y * u + e, (X - x) * u - 2 * e, (Y - y) * u - 2 * e); };
  for (const id of CELLS) if (id[0] === f && !(long[id]?.[0] === f && long[id] < id)) { const [x, y] = at(id), [X, Y] = at(long[id]?.[0] === f ? long[id] : id); box(x, y, X + 1, Y + 1, HEX[cube.colours[id]]); }
  for (const [side, x, y, X, Y] of [['top', 1, .35, 6, .75], ['bottom', 1, 6.25, 6, 6.65], ['left', .35, 1, .75, 6], ['right', 6.25, 1, 6.65, 6]]) box(x, y, X, Y, HEX[cube.colours[beside(f, side)[0][0] + '33']]);
}
export class Drawing {
  /** small: only the cube, without the hidden faces */
  constructor(canvas, small = false) { this.el = canvas; this.g = canvas.getContext('2d'); this.small = small; this.run = 0; this.pale = null; this.arrows = []; listen(); drawings.set(canvas, this); }      // pale: guide5.js, guide6.js

  size() {
    const w = this.wide = this.el.clientWidth || this.wide || 360, r = window.devicePixelRatio || 1, h = w * (this.small ? 1.12 : 1.02);
    if (this.el.width !== Math.round(w * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    this.s = this.el.width / (this.small ? 9.1 : 17.4); this.ox = this.el.width / 2; this.oy = this.el.height * (this.small ? .5 : .445);
  }
  at([x, y, z]) { return [this.ox + (x - z) * C30 * this.s, this.oy + ((x + z) / 2 - y) * this.s]; }
  /** A flat rectangle: the squares a and b (or one square), a little inside the lines. */
  quad(a, b, grow, off = [0, 0, 0]) {
    const n = SPIN[a], c = add(add(PLACE[a], PLACE[b]).map(v => v / 2), n, .5).map((v, i) => v + off[i]);
    const [u, v] = AX.filter((_, i) => !n[i]), half = e => (PLACE[a].some((q, i) => e[i] && q !== PLACE[b][i]) ? 1 : .5) - .07 + grow;
    const du = half(u), dv = half(v);
    return [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([i, j]) => add(add(c, u, i * du), v, j * dv));
  }
  /** The square at this point of the canvas (in the page's pixels), or null. */
  squareAt(x, y) {
    const k = this.el.width / this.el.clientWidth, P = [x * k, y * k];
    for (const f of 'FRULBD') for (const id of CELLS) {
      if (id[0] !== f) continue;
      const q = this.quad(id, id, .08, FLOAT[f]).map(p => this.at(p));
      const side = q.map((a, m) => { const b = q[(m + 1) % 4]; return (b[0] - a[0]) * (P[1] - a[1]) - (b[1] - a[1]) * (P[0] - a[0]) > 0; });
      if (side.every(v => v === side[0])) return id;
    }
    return null;
  }
  /** marks: [{place: 'F14 F24', colour: 'orange'}]; turning: {axis, layers, angle} while a move goes on: the outlines turn with their layer (still: a place that its layer doesn't take along, #75) */
  show(cube, marks = [], turning) {
    this.last = [cube, marks, turning]; this.size();
    const g = this.g, { width: w, height: h } = this.el, S = scene(), long = cube.long(), six = this.pale === 'side' || this.pale === 'white', isGrey = id => (six ? pale6(cube, id, this.pale, long) : isPale(cube, id, this.pale));
    const tiles = CELLS.filter(id => !(long[id] && long[id] < id)).map(id => [id, long[id] || id, cube.colours[id] + (isGrey(id) && (!long[id] || isGrey(long[id])) ? 'pale' : '')]), M = marks.map(m => ({ ...m, tiles: outlined(m) }));
    const start = () => S.start(w, h, this.s, this.ox, this.oy), put = (from, on = g) => { on.clearRect(0, 0, w, h); on.drawImage(from, 0, 0, w, h, 0, 0, w, h); };
    if (!S) { g.clearRect(0, 0, w, h); plain(this, tiles, M, turning); }
    else if (this.small) { start(); solid(S, tiles, cube.tiles, M, turning); put(S.el); }
    else if (turning) {                                             // the floating faces wait until the turn is over: their picture is made once
      const key = JSON.stringify([w, tiles, M]), b = this.back = this.back || document.createElement('canvas');
      if (this.behind !== key) { this.behind = key; b.width = w; b.height = h; start(); floating(S, tiles, M); const on = b.getContext('2d'); on.globalAlpha = .3; put(S.el, on); }
      start(); solid(S, tiles, cube.tiles, M, turning); put(b); g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h);
    } else { start(); floating(S, tiles, M); solid(S, tiles, cube.tiles, M); put(S.el); }
    if (!turning) for (const pts of this.arrows) arrow(g, pts.map(p => this.at(p)), 1.6 * this.s, pts);
    if (this.small) return;
    const dark = matchMedia('(prefers-color-scheme: dark)').matches;
    g.fillStyle = dark ? '#b9b7ae' : '#6b6a64'; g.font = `${.62 * this.s}px system-ui, sans-serif`; g.textAlign = 'center';
    for (const [t, p] of [['left', [-7.1, 3.1, -.6]], ['back', [-.6, 3.1, -7.1]], ['front', [-3.7, -4.2, 2.5]], ['right', [2.5, -4.2, -3.7]], ['bottom', [3.2, -7.1, 3.2]]]) g.fillText(show(t), ...this.at(p));
  }
  stop() { this.run++; }
  rate = 1;                                                           // 3: everything that moves goes three times as fast, also what has begun (pace.js)
  /** How much of ms is over, 0 to 1. */
  clock(ms) { let f = 0, t = performance.now(); return () => { const now = performance.now(); f = Math.min(1, f + (now - t) * this.rate / ms); t = now; return f; }; }

  /** Arrows (the kinds in arrows.js) grow on the cube; they stay until this.arrows is emptied. */
  async grow(cube, marks, list, ms) {
    const run = ++this.run, over = this.clock(ms), all = drawn(list);
    for (let f = 0; f < 1;) {
      f = over(); const e = 1 - (1 - f) ** 3;
      this.arrows = all.map(pts => Object.assign(part(pts, Math.max(6, Math.round(pts.length * e))), { both: pts.both, dash: pts.dash })); this.show(cube, marks);
      await new Promise(r => setTimeout(r, 30));
      if (run !== this.run) return false;
    }
    return true;
  }

  /** From the outlines `old` to the outlines `now`: slowly, what is in both stays. Resolves true at the end. */
  async fade(cube, old, now, ms) {
    const run = ++this.run, over = this.clock(ms), not = l => { const has = new Set(l.map(m => m.place + m.colour)); return m => !has.has(m.place + m.colour); };
    const go = old.filter(not(now)), stay = old.filter(m => !go.includes(m)), come = now.filter(not(old));
    for (let f = 0; f < 1;) {
      f = over();
      this.show(cube, [...stay, ...go.map(m => ({ ...m, alpha: 1 - f })), ...come.map(m => ({ ...m, alpha: f }))]);
      await new Promise(r => setTimeout(r, 30));
      if (run !== this.run) return false;
    }
    return true;
  }

  /** The outlines of one colour flash, the others stay: three times at least, and until `until` is over. While still() they don't flash. */
  async flash(cube, marks, colour, until, still = () => false) {
    const run = ++this.run; let over = false;
    until.then(() => { over = true; });
    this.show(cube, marks);
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) { await until; return run === this.run; }
    for (let k = 0; k < 3 || !over; k++) for (let f = 0, t0 = performance.now(); f < 1;) {
      f = Math.min(1, (performance.now() - t0) * this.rate / PACE.flash);
      const alpha = still() ? 1 : .5 + .5 * Math.cos(f * 2 * Math.PI);
      this.show(cube, marks.map(m => (m.colour === colour ? { ...m, alpha } : m)));
      await new Promise(r => setTimeout(r, 30));
      if (run !== this.run) return false;
    }
    return true;
  }

  /** The outlines of this colour flash, softly, until over() says that the sentence is done; then they stand still again. While held() they wait (#202). */
  async glow(cube, marks, colour, over, held) {
    const run = ++this.run; let ms = 0, t = performance.now();
    while (!over()) {
      const now = performance.now(); if (!held()) ms += now - t; t = now;
      const alpha = .58 + .42 * Math.cos(ms / PACE.flashNamed * 2 * Math.PI); this.show(cube, marks.map(m => (m.colour === colour ? { ...m, alpha } : m)));
      await new Promise(r => setTimeout(r, 30)); if (run !== this.run) return false;
    }
    this.show(cube, marks); return true;
  }

  /** Plays moves one after the other from `cube`; the marks go with their tiles. Resolves true when it reached the end. */
  async play(cube, moves, marks = []) {
    const run = ++this.run;
    let c = cube.copy();
    for (const m of moves) {
      const [axis, layers, k] = spec(m), angle = (k === 3 ? -1 : k) * Math.PI / 2, over = this.clock(k === 2 ? PACE.halfTurn : PACE.turn);
      while (true) {
        const f = over();
        if (run !== this.run) return false;
        this.show(c, marks, { axis, layers, angle: angle * (f * f * (3 - 2 * f)) });
        if (f === 1) break;
        await new Promise(r => setTimeout(r, 16));
      }
      c = c.copy().turn(m); marks = marks.map(x => (x.still ? x : { ...x, place: moved(x.place, m) }));
      this.show(c, marks);
      await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate));
      if (run !== this.run) return false;
    }
    return true;
  }
}
