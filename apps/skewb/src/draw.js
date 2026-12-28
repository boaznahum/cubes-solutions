// Shows the Skewb in a canvas of the page: the realistic Skewb (render.js), the hidden faces floating next to it, outlines that fade and
// turn with their piece. marks: [{at: 'URF', colour: 'orange'}]: the outline of the piece at this place; {ids}: only of these squares.
import { PACE } from './pace.js';
import { T } from './words.js';
import { arrow, drawn } from './arrows.js';
import { CELLS, PLACE, PLACES, SPIN, inTurn, movedTo, placeOf, spec, squares, whole } from './cube.js';
import { floating, onPicture, scene, solid } from './render.js';
export { movedTo };
/** The first n points of an arrow that grows. */
const part = (a, n) => a.pts.slice(0, n), frameTime = () => new Promise(r => { let done = false; const go = () => { if (!done) { done = true; r(); } }; requestAnimationFrame(go); setTimeout(go, 100); });      // (a hidden page gets no frames)
const goes = (m, move) => m.colour === 'orange' || whole(move);
/** The outlines after a move: orange goes with its piece; cyan is a place, and goes only with the whole Skewb. */
export const carried = (marks, move) => marks.map(m => (goes(m, move) ? { ...m, at: movedTo(m.at, move) } : m));

/** The pictures of the page, the small ones too, also on a screen that is hidden now: drawn again when the phone took the picture away, and when the page comes back from the background: it may have emptied every canvas (issues 100, 196). */
const drawings = new Map(), tidy = () => { for (const el of drawings.keys()) if (!el.isConnected) drawings.delete(el); }, again = () => { if (document.hidden) return; tidy(); for (const d of drawings.values()) if (d.last) d.show(...d.last); };
const listen = () => { document.addEventListener('picturelost', again); document.addEventListener('visibilitychange', again); addEventListener('pageshow', again); };      // with the first one: guide.js is also used without a page
const NAMED = [['left', [-2.13, 1.86]], ['back', [2.42, 2.3]], ['front', [-1.02, -1.62]], ['right', [1.3, -1.36]], ['bottom', [1.3, -3.2]]];

/** 1 as a turn begins and ends, 0 in the middle. */
const ends = f => Math.max(0, Math.min(1, Math.abs(f - .5) * 4 - 1));
export class Drawing {
  /** small: only the Skewb, without the hidden faces (the pictures in the list) */
  constructor(canvas, small = false) { this.el = canvas; this.g = canvas.getContext('2d'); this.run = 0; this.small = small; this.matters = null; this.arrows = []; listen(); tidy(); drawings.set(canvas, this); }
  size() {
    if (!this.el.clientWidth && this.s) return;      // on a hidden screen: as large as it was
    const w = this.el.clientWidth || 360, r = window.devicePixelRatio || 1, h = w * (this.small ? 1.06 : 1.02);
    if (this.el.width !== Math.round(w * r) || this.el.height !== Math.round(h * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    this.s = this.el.width / (this.small ? 2.9 : 6.2); this.ox = this.el.width * (this.small ? .5 : .44); this.oy = this.el.height * (this.small ? .5 : .418);
  }
  at(p) { const [x, y] = p.length === 2 ? p : onPicture(p); return [this.ox + x * this.s, this.oy - y * this.s]; }

  /** The square under a tap (x, y in the canvas's own CSS pixels), or null. */
  squareAt(x, y) {
    const k = this.el.width / this.el.clientWidth, P = [x * k, y * k];
    return CELLS.find(id => {
      const n = SPIN[id], float = 'LBD'.includes(id[0]); if (float && this.small) return false;
      const [i, j] = [0, 1, 2].filter(a => !n[a]), p = PLACE[id], flat = id.length === 1 ? [[1, 0], [0, 1], [-1, 0], [0, -1]] : [[p[i], p[j]], [p[i], 0], [0, p[j]]];
      const q = flat.map(([a, b]) => { const c = [...n]; c[i] = a; c[j] = b; return this.at(onPicture(c, float ? id[0] : undefined)); }), side = q.map((a, m) => { const b = q[(m + 1) % q.length]; return (b[0] - a[0]) * (P[1] - a[1]) - (b[1] - a[1]) * (P[0] - a[0]) > 0; });
      return side.every(v => v === side[0]);
    }) || null;
  }

  /** this.matters(piece, colour, square) = false: that square is drawn grey. A piece keeps its colour or its grey when it moves. */
  show(cube, marks = [], turning) {
    this.last = [cube, marks, turning];
    const S = scene(); if (!S) return;                                // no picture to be had now: what was drawn last stays
    this.size();
    const { width: w, height: h } = this.el, g = this.g;
    const colours = cube => { const grey = {}; if (this.matters) for (const p of PLACES) { const name = cube.piece(p); for (const id of squares(p)) grey[id] = !this.matters(name, cube.colours[id], id); } return id => (grey[id] ? 'grey' : cube.colours[id]); };
    const order = marks => marks.filter(m => m.colour !== 'cyan' || !marks.some(o => o.colour === 'orange' && !o.along && o.at && o.at === m.at)).sort((a, b) => (b.colour === 'orange') - (a.colour === 'orange'))
      .map(m => ({ ...m, ids: m.ids || squares(m.at), inner: m.colour === 'cyan' && marks.some(o => o.along && o.at === m.at) })), M = order(marks), shown = colours(cube);      // the orange one first: what comes later at the same height is not seen. A place that is not reached yet, under a piece that is only `along`: cyan inside the orange
    const layer = (draw, alpha) => { S.start(w, h, this.s, this.ox, this.oy); draw(); g.save(); g.globalAlpha = alpha; g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h); g.restore(); };
    g.clearRect(0, 0, w, h);
    // the floating faces don't turn: they go as a turn begins and come with their new colours as it ends, so that no old colour stands beside a Skewb that has turned
    const { part = 0, next, then, more } = turning || {}, come = part > .5, there = turning ? (come ? !more() : !this.away) * ends(part) : +!this.away;      // in a row of turns they stay away until the last one
    if (!this.small && there) layer(() => (come ? floating(S, colours(next), order(then)) : floating(S, shown, M)), there);
    layer(() => solid(S, shown, M, turning), 1);
    if (this.small) return;
    if (!turning) for (const a of this.arrows) arrow(g, a.pts.map(p => this.at(p)), this.s * .62, a);
    g.fillStyle = matchMedia('(prefers-color-scheme: dark)').matches ? '#b9b7ae' : '#6b6a64'; g.font = `${.215 * this.s}px system-ui, sans-serif`; g.textAlign = 'center';
    for (const [t, p] of NAMED) { g.globalAlpha = ['left', 'back', 'bottom'].includes(t) ? there : 1; g.fillText(T(t), ...this.at(p)); }      // the name of a hidden face goes and comes with it
    g.globalAlpha = 1;
  }
  stop() { this.run++; this.away = false; }
  /** The page waits between two turns of a row: the hidden faces come back. */
  rest() { if (this.away && !this.last[2]) { this.away = false; this.show(...this.last); } }
  away = false;                                                       // the hidden faces are away, between two turns of a row
  rate = 1;                                                           // 3: everything that moves goes three times as fast, also what has begun (pace.js)
  /** How much of ms is over, 0 to 1. */
  clock(ms) { let f = 0, t = performance.now(); return () => { const now = performance.now(); f = Math.min(1, f + (now - t) * this.rate / ms); t = now; return f; }; }

  /** Arrows (the kinds in arrows.js) grow on the Skewb; they stay until this.arrows is emptied. */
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
    const run = ++this.run, over = this.clock(ms), not = l => { const has = new Set(l.map(m => m.at + m.colour)); return m => !has.has(m.at + m.colour); };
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
  /** Plays moves one after the other from `cube`; the outlines go as in carried(), and one of a place fades while the place is empty. follows(): another turn comes right after these. Resolves true when it reached the end. */
  async play(cube, moves, marks = [], follows = () => false) {
    const run = ++this.run;
    let c = cube.copy();
    for (const [i, m] of moves.entries()) {
      const more = () => i < moves.length - 1 || follows();
      const move = spec(m), next = c.copy().turn(m), then = carried(marks, m), over = this.clock(m === 'y2' ? PACE.halfTurn : whole(m) ? PACE.wholeTurn : PACE.turn);
      while (true) {
        const f = over();
        if (run !== this.run) return false;
        this.show(c, marks.map(x => (goes(x, m) ? x : { ...x, still: true, ...(inTurn(move, placeOf(squares(x.at)[0])) ? { alpha: ends(f) } : {}) })), { move, f: f * f * (3 - 2 * f), part: f, next, then, more });
        if (f === 1) break;
        await frameTime();
      }
      c = next; marks = then; this.away = more();
      this.show(c, marks);
      await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate));
      if (run !== this.run) return false;
    }
    return true;
  }
}
