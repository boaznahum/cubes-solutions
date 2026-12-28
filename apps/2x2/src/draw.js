// Shows the cube in a canvas of the page: the realistic cube (render.js), the hidden faces floating next to it, outlines that fade, flash and
// turn with their piece. marks: [{at: 'UFR', colour: 'orange'}]: the outline of the piece at this place; {ids}: only of these squares.
import { PACE } from './pace.js';
import { T } from './words.js';
import { arrow, drawn } from './arrows.js';
/** The first n points of an arrow that grows; with two heads it grows from its middle to both sides. */
const part = (a, n) => { const from = a.both ? Math.floor((a.pts.length - n) / 2) : 0; return a.pts.slice(from, from + n); };
import { CELLS, PLACE, PLACES, SPIN, carry, quarters, spec, square, squares } from './cube.js';
import { C30, HALF, OUT, floating, outlines, scene, solid } from './render.js';
import { LOOK } from './look.js';
const CORE = LOOK.middle.corner.map(c => c[0].toUpperCase()).sort().join('');                  // the piece that the middle is fixed to, by name
const K = HALF / 1.5;                                              // the numbers below are those of the 3x3 app, so that both cubes are as big on the screen

const frameTime = () => new Promise(r => { let done = false; const go = () => { if (!done) { done = true; r(); } }; requestAnimationFrame(go); setTimeout(go, 100); });      // (a hidden page gets no frames)
const PLACE_OF = Object.fromEntries(PLACES.flatMap(p => squares(p).map(id => [id, p])));
/** The piece that a square is on. */
export const placeOf = id => PLACE_OF[id];
/** Where a piece is after this move. */
export const movedTo = (at, move) => PLACE_OF[carry(move)[square(at, at[0])]];

const goes = (m, move) => m.colour === 'orange' || 'xyz'.includes(move[0]) || m.trip && (m.away ? m.away === move[0] : m.at.includes(move[0]));
/** The outlines after a move: orange goes with its piece; cyan is a place, and goes only with the whole cube. One that makes a `trip` goes with
 *  the turn that takes its place away, stands still while other layers turn, and comes back with the next turn of that face (home, away: from where, with which face). */
export const carried = (marks, move) => marks.map(m => {
  if (!goes(m, move)) return m;
  const at = movedTo(m.at, move);
  if (!m.trip || 'xyz'.includes(move[0])) return { ...m, at };
  return m.away ? { ...m, at: m.home, home: null, away: null } : { ...m, at, home: m.at, away: move[0] };
});

/** The cubes of the page, the small ones of the lists too: drawn again when the phone took the picture away, and when the page comes back from the background (issue 100). The phone may have emptied every canvas, so what was kept for the floating faces is forgotten. */
const shownOn = new Map(), again = () => { if (!document.hidden) for (const [el, d] of shownOn) if (!el.isConnected) shownOn.delete(el); else if (d.last && el.clientWidth) { d.kept = null; d.show(...d.last); } };
const listen = () => { document.addEventListener('picturelost', again); document.addEventListener('visibilitychange', again); addEventListener('pageshow', again); };      // with the first cube: guide.js is also used without a page

export class Drawing {
  /** small: only the cube, without the hidden faces (the pictures in the list) */
  constructor(canvas, small = false) { this.el = canvas; this.g = canvas.getContext('2d'); this.run = 0; this.small = small; this.matters = null; this.arrows = []; listen(); shownOn.set(canvas, this); }
  size() {
    const w = this.el.clientWidth || 360, r = window.devicePixelRatio || 1, h = w * (this.small ? 1.12 : 1.02);
    if (this.el.width !== Math.round(w * r) || this.el.height !== Math.round(h * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    this.s = this.el.width / ((this.small ? 5.5 : 10.44) * K); this.ox = this.el.width / 2; this.oy = this.el.height * (this.small ? .5 : .445);
  }
  at([x, y, z]) { return [this.ox + (x - z) * C30 * this.s, this.oy + ((x + z) / 2 - y) * this.s]; }

  /** The square under a tap (x, y in the canvas's own CSS pixels), or null. The cube itself is in front of the floating faces. */
  squareAt(x, y) {
    const k = this.el.width / this.el.clientWidth, P = [x * k, y * k];
    for (const float of [false, true]) for (const id of CELLS) {
      const n = SPIN[id], back = n.some(v => v < 0);
      if (back !== float || float && this.small) continue;
      const mid = PLACE[id].map((v, i) => (n[i] ? n[i] * (float ? HALF + OUT : HALF) : v)), [i, j] = [0, 1, 2].filter(a => !n[a]);
      const q = [[-.5, -.5], [.5, -.5], [.5, .5], [-.5, .5]].map(([a, b]) => { const c = [...mid]; c[i] += a; c[j] += b; return this.at(c); });
      const side = q.map((a, m) => { const b = q[(m + 1) % 4]; return (b[0] - a[0]) * (P[1] - a[1]) - (b[1] - a[1]) * (P[0] - a[0]) > 0; });
      if (side.every(v => v === side[0])) return id;
    }
    return null;
  }

  /** this.matters(piece, colour, square) = false: that square is drawn grey. A piece keeps its colour or its grey when it moves. */
  show(cube, marks = [], turning) {
    this.last = [cube, marks, turning];
    const S = scene(); if (!S) return;                                // no picture to be had now: what was drawn last stays
    this.size();
    const { width: w, height: h } = this.el, g = this.g;
    const grey = {};
    if (this.matters) for (const p of PLACES) { const name = cube.piece(p); for (const id of squares(p)) grey[id] = !this.matters(name, cube.colours[id], id); }
    const shown = id => (grey[id] ? 'grey' : cube.colours[id]);
    const M = marks.filter(m => m.colour !== 'cyan' || !marks.some(o => o.colour === 'orange' && o.at && o.at === m.at)).sort((a, b) => (a.colour === 'orange') - (b.colour === 'orange')).map(m => ({ ...m, ids: m.ids || squares(m.at) }));      // the orange one on top
    const layer = draw => { S.start(w, h, this.s, this.ox, this.oy); draw(); g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h); };
    g.clearRect(0, 0, w, h);
    if (!this.small) {                                                // the floating faces are drawn once and kept, only their outlines come anew; while a layer turns they wait, pale and without outlines
      const key = [w, h, ...CELLS.map(shown)].join();
      if (this.kept?.key !== key) { const el = this.kept?.el || document.createElement('canvas'); el.width = w; el.height = h; S.start(w, h, this.s, this.ox, this.oy); floating(S, shown); el.getContext('2d').drawImage(S.el, 0, 0, w, h, 0, 0, w, h); this.kept = { key, el }; }
      g.globalAlpha = turning ? .3 : 1; g.drawImage(this.kept.el, 0, 0); g.globalAlpha = 1;
      if (!turning && M.length) layer(() => outlines(S, M));
    }
    layer(() => solid(S, shown, M, turning, turning && PLACES.find(p => cube.piece(p) === CORE)));
    if (this.small) return;
    if (!turning) for (const a of this.arrows) arrow(g, a.pts.map(p => this.at(p)), this.s, a);
    const dark = matchMedia('(prefers-color-scheme: dark)').matches;
    g.fillStyle = dark ? '#b9b7ae' : '#6b6a64'; g.font = `${.37 * K * this.s}px system-ui, sans-serif`; g.textAlign = 'center';
    for (const [t, p] of [['left', [-4.25, 1.86, -.36]], ['back', [-.36, 1.86, -4.25]], ['front', [-2.2, -2.52, 1.5]], ['right', [1.5, -2.52, -2.2]], ['bottom', [2.75, -4.25, .55]]]) g.fillText(T(t), ...this.at(p.map(v => v * K)));
  }
  stop() { this.run++; }
  rate = 1;                                                           // 3: everything that moves goes three times as fast, also what has begun (pace.js)
  /** How much of ms is over, 0 to 1. */
  clock(ms) { let f = 0, t = performance.now(); return () => { const now = performance.now(); f = Math.min(1, f + (now - t) * this.rate / ms); t = now; return f; }; }

  /** Arrows that say what the algorithm will do (the kinds in arrows.js) grow on the cube; they stay until this.arrows is emptied. */
  async grow(cube, marks, list, ms) {
    const run = ++this.run, over = this.clock(ms), all = drawn(list);
    for (let f = 0; f < 1;) {
      f = over(); const e = 1 - (1 - f) ** 3;
      this.arrows = all.map(a => ({ ...a, pts: part(a, Math.max(6, Math.round(a.pts.length * e))) }));
      this.show(cube, marks); await frameTime(); if (run !== this.run) return false;
    }
    return true;
  }

  /** From the outlines `old` to the outlines `now`: slowly, what is in both stays. Resolves true at the end. */
  async fade(cube, old, now, ms) {
    const run = ++this.run, over = this.clock(ms), not = l => { const key = m => (m.at || m.ids) + m.colour, has = new Set(l.map(key)); return m => !has.has(key(m)); };
    const go = old.filter(not(now)), stay = old.filter(m => !go.includes(m)), come = now.filter(not(old));
    for (let f = 0; f < 1;) {
      f = over();
      this.show(cube, [...stay, ...go.map(m => ({ ...m, alpha: 1 - f })), ...come.map(m => ({ ...m, alpha: f }))]);
      await frameTime();
      if (run !== this.run) return false;
    }
    return true;
  }

  /** The outlines of this colour flash, softly, until over() says that the sentence is done; then they stand still again. While held() they wait (#202). */
  async flash(cube, marks, colour, over, held) {
    const run = ++this.run; let ms = 0, t = performance.now();
    while (!over()) {
      const now = performance.now(); if (!held()) ms += now - t; t = now;
      const alpha = .58 + .42 * Math.cos(ms / PACE.flash * 2 * Math.PI); this.show(cube, marks.map(m => (m.colour === colour ? { ...m, alpha } : m)));
      await frameTime(); if (run !== this.run) return false;
    }
    this.show(cube, marks); return true;
  }

  /** Plays moves one after the other from `cube`; the outlines go as in carried(); one that stays stands still while its layer turns. Resolves true when it reached the end. */
  async play(cube, moves, marks = [], speed = 1) {
    const run = ++this.run;
    let c = cube.copy();
    for (const m of moves) {
      const [axis, layers, k] = spec(m), angle = quarters(m) * Math.PI / 2, over = this.clock((k === 2 ? PACE.halfTurn : PACE.turn) / speed);
      while (true) {
        const f = over();
        if (run !== this.run) return false;
        this.show(c, marks.map(x => (goes(x, m) ? x : { ...x, still: true })), { axis, layers, angle: angle * (f * f * (3 - 2 * f)) });
        if (f === 1) break;
        await frameTime();
      }
      c = c.copy().turn(m); marks = carried(marks, m);
      this.show(c, marks);
      await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate));
      if (run !== this.run) return false;
    }
    return true;
  }
}
