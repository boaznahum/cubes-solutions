// Shows the cube in a canvas of the page: the realistic cube (render.js), the hidden faces floating next to it, outlines that fade, flash and
// turn with their piece. marks: [{at: 'UF', colour: 'orange'}]: the outline of the piece at this place; {ids}: only of these squares.
import { T } from './words.js';
import { arrow, drawn, glow } from './arrows.js';
/** The first n points of an arrow that grows; with two heads it grows from its middle to both sides. */
const part = (a, n) => { const from = a.both ? Math.floor((a.pts.length - n) / 2) : 0; return a.pts.slice(from, from + n); };
import { CELLS, PLACE, PLACES, SPIN, carry, spec, square, squares } from './cube.js';
import { C30, OUT, floating, scene, solid } from './render.js';

const frameTime = () => new Promise(r => { let done = false; const go = () => { if (!done) { done = true; r(); } }; requestAnimationFrame(go); setTimeout(go, 100); });      // (a hidden page gets no frames)
const PLACE_OF = Object.fromEntries(PLACES.flatMap(p => squares(p).map(id => [id, p])));
/** The piece that a square is on; none for a centre. */
export const placeOf = id => PLACE_OF[id];
/** Where a piece is after this move. */
export const movedTo = (at, move) => PLACE_OF[carry(move)[square(at, at[0])]];

const goes = (m, move) => m.colour === 'orange' || 'xyz'.includes(move[0]) || m.rides && move[0] === 'U';
/** The outlines after a move: orange goes with its piece; cyan is a place, and goes only with the whole cube, or if it `rides` also with the top. */
export const carried = (marks, move) => marks.map(m => (goes(m, move) ? { ...m, at: movedTo(m.at, move) } : m));

export class Drawing {
  /** small: only the cube, without the hidden faces (the pictures in the list) */
  constructor(canvas, small = false) { this.el = canvas; this.g = canvas.getContext('2d'); this.run = 0; this.small = small; this.matters = null; this.arrow = null; this.arrows = []; }
  size() {
    const w = this.el.clientWidth || 360, r = window.devicePixelRatio || 1, h = w * (this.small ? 1.12 : 1.02);
    if (this.el.width !== Math.round(w * r) || this.el.height !== Math.round(h * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    this.s = this.el.width / (this.small ? 5.5 : 10.44); this.ox = this.el.width / 2; this.oy = this.el.height * (this.small ? .5 : .445);
  }
  at([x, y, z]) { return [this.ox + (x - z) * C30 * this.s, this.oy + ((x + z) / 2 - y) * this.s]; }

  /** The square under a tap (x, y in the canvas's own CSS pixels), or null. The cube itself is in front of the floating faces. */
  squareAt(x, y) {
    const k = this.el.width / this.el.clientWidth, P = [x * k, y * k];
    for (const float of [false, true]) for (const id of CELLS) {
      const n = SPIN[id], back = n.some(v => v < 0);
      if (back !== float || float && this.small) continue;
      const mid = PLACE[id].map((v, i) => (n[i] ? n[i] * (float ? 1.5 + OUT : 1.5) : v)), [i, j] = [0, 1, 2].filter(a => !n[a]);
      const q = [[-.5, -.5], [.5, -.5], [.5, .5], [-.5, .5]].map(([a, b]) => { const c = [...mid]; c[i] += a; c[j] += b; return this.at(c); });
      const side = q.map((a, m) => { const b = q[(m + 1) % 4]; return (b[0] - a[0]) * (P[1] - a[1]) - (b[1] - a[1]) * (P[0] - a[0]) > 0; });
      if (side.every(v => v === side[0])) return id;
    }
    return null;
  }

  /** this.matters(piece, colour, square) = false: that square is drawn grey. A piece keeps its colour or its grey when it moves. */
  show(cube, marks = [], turning) {
    this.size();
    const { width: w, height: h } = this.el, g = this.g, S = scene();
    const grey = {};
    if (this.matters) for (const p of PLACES) { const name = cube.piece(p); for (const id of squares(p)) grey[id] = !this.matters(name, cube.colours[id]); }
    const shown = id => (grey[id] ? 'grey' : cube.colours[id]);
    const M = marks.filter(m => m.colour !== 'cyan' || !marks.some(o => o.colour === 'orange' && o.at && o.at === m.at)).sort((a, b) => (a.colour === 'orange') - (b.colour === 'orange')).map(m => ({ ...m, ids: m.ids || squares(m.at) }));      // the orange one on top
    const layer = (draw, alpha) => { S.start(w, h, this.s, this.ox, this.oy); draw(); g.globalAlpha = alpha; g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h); g.globalAlpha = 1; };
    g.clearRect(0, 0, w, h);
    if (!this.small) layer(() => floating(S, shown, turning ? [] : M), turning ? .3 : 1);          // the floating faces wait until the turn is over
    layer(() => solid(S, shown, M, turning), 1);
    if (this.small) return;
    if (this.arrow && !turning) this.arrowOf(this.arrow);
    if (!turning) for (const a of this.arrows) { const pts = (a.glow || a.pts).map(p => this.at(p)); if (a.glow) glow(g, pts, this.s, a); else arrow(g, pts, this.s, a); }
    const dark = matchMedia('(prefers-color-scheme: dark)').matches;
    g.fillStyle = dark ? '#b9b7ae' : '#6b6a64'; g.font = `${.37 * this.s}px system-ui, sans-serif`; g.textAlign = 'center';
    for (const [t, p] of [['left', [-1.5 - OUT, 1.86, -.36]], ['back', [-.36, 1.86, -1.5 - OUT]], ['front', [-2.2, -2.52, 1.5]], ['right', [1.5, -2.52, -2.2]], ['bottom', [2.75, -1.5 - OUT, .55]]]) g.fillText(T(t), ...this.at(p));
  }
  /** An arrow for a turn of the back layer, on the only side of it that is seen: the right one. B goes up there. It leaves the middle square free: the edge is there. */
  arrowOf(move) {
    const { g } = this, up = move.includes("'") ? -1 : 1, p = ([y, z]) => this.at([1.56, y * up, z - 1]), tail = [[-1.3, 0], [-.6, 0]].map(p), line = [[.6, 0], [.95, 0]].map(p), head = [[.8, -.3], [1.42, 0], [.8, .3]].map(p);
    const path = l => { g.beginPath(); l.forEach((q, i) => (i ? g.lineTo(...q) : g.moveTo(...q))); };
    g.lineCap = g.lineJoin = 'round';
    for (const [colour, w] of [['#fff', .3], ['#111', .15]]) {
      g.strokeStyle = g.fillStyle = colour; g.lineWidth = w * this.s;
      for (const l of [tail, line]) { path(l); g.stroke(); }
      g.lineWidth = (w - .1) * this.s; path(head); g.closePath(); g.fill(); g.stroke();
    }
  }
  stop() { this.run++; }

  /** Arrows that say what the algorithm will do (the kinds in arrows.js) grow on the cube; they stay until this.arrows is emptied. */
  async grow(cube, marks, list, ms) {
    const run = ++this.run, t0 = performance.now(), all = drawn(list);
    for (let f = 0; f < 1;) {
      f = Math.min(1, (performance.now() - t0) / ms); const e = 1 - (1 - f) ** 3;
      this.arrows = all.map(a => (a.glow ? { ...a, strength: e } : { ...a, pts: part(a, Math.max(6, Math.round(a.pts.length * e))) }));
      this.show(cube, marks); await frameTime(); if (run !== this.run) return false;
    }
    return true;
  }

  /** From the outlines `old` to the outlines `now`: slowly, what is in both stays. Resolves true at the end. */
  async fade(cube, old, now, ms) {
    const run = ++this.run, t0 = performance.now(), not = l => { const has = new Set(l.map(m => m.at + m.colour)); return m => !has.has(m.at + m.colour); };
    const go = old.filter(not(now)), stay = old.filter(m => !go.includes(m)), come = now.filter(not(old));
    for (let f = 0; f < 1;) {
      f = Math.min(1, (performance.now() - t0) / ms);
      this.show(cube, [...stay, ...go.map(m => ({ ...m, alpha: 1 - f })), ...come.map(m => ({ ...m, alpha: f }))]);
      await frameTime();
      if (run !== this.run) return false;
    }
    return true;
  }

  /** Plays moves one after the other from `cube`; the outlines go as in carried(); one that stays is not drawn while its layer turns. Resolves true when it reached the end. */
  async play(cube, moves, marks = [], speed = 1) {
    const run = ++this.run;
    let c = cube.copy();
    for (const m of moves) {
      const [axis, layers, k] = spec(m), angle = (k === 3 ? -1 : k) * Math.PI / 2, ms = (k === 2 ? 1300 : 850) / speed, t0 = performance.now();
      while (true) {
        const f = Math.min(1, (performance.now() - t0) / ms);
        if (run !== this.run) return false;
        this.show(c, marks.filter(x => goes(x, m) || !squares(x.at).some(id => layers.includes(PLACE[id][axis]))), { axis, layers, angle: angle * (f * f * (3 - 2 * f)) });
        if (f === 1) break;
        await frameTime();
      }
      c = c.copy().turn(m); marks = carried(marks, m);
      this.show(c, marks);
      await new Promise(r => setTimeout(r, 260));
      if (run !== this.run) return false;
    }
    return true;
  }
}
