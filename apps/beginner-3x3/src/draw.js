// Shows the cube in a canvas of the page: the realistic cube (render.js), the hidden faces floating next to it, outlines that fade, flash and
// turn with their piece. marks: [{at: 'UF', colour: 'orange'}]: the outline of the piece at this place.
import { PLACES, carry, spec, square, squares } from './cube.js';
import { C30, OUT, floating, scene, solid } from './render.js';

const frameTime = () => new Promise(r => { let done = false; const go = () => { if (!done) { done = true; r(); } }; requestAnimationFrame(go); setTimeout(go, 100); });      // (a hidden page gets no frames)
const PLACE_OF = Object.fromEntries(PLACES.flatMap(p => squares(p).map(id => [id, p])));
/** Where a piece is after this move. */
export const movedTo = (at, move) => PLACE_OF[carry(move)[square(at, at[0])]];

export class Drawing {
  /** small: only the cube, without the hidden faces (the pictures in the list) */
  constructor(canvas, small = false) { this.el = canvas; this.g = canvas.getContext('2d'); this.run = 0; this.small = small; this.matters = null; }
  size() {
    const w = this.el.clientWidth || 360, r = window.devicePixelRatio || 1, h = w * (this.small ? 1.12 : 1.02);
    if (this.el.width !== Math.round(w * r) || this.el.height !== Math.round(h * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    this.s = this.el.width / (this.small ? 5.5 : 10.44); this.ox = this.el.width / 2; this.oy = this.el.height * (this.small ? .5 : .445);
  }
  at([x, y, z]) { return [this.ox + (x - z) * C30 * this.s, this.oy + ((x + z) / 2 - y) * this.s]; }

  /** this.matters(piece, colour, square) = false: that square is drawn grey. A piece keeps its colour or its grey when it moves. */
  show(cube, marks = [], turning) {
    this.size();
    const { width: w, height: h } = this.el, g = this.g, S = scene();
    const grey = {};
    if (this.matters) for (const p of PLACES) { const name = cube.piece(p); for (const id of squares(p)) grey[id] = !this.matters(name, cube.colours[id]); }
    const shown = id => (grey[id] ? 'grey' : cube.colours[id]);
    const M = [...marks].sort((a, b) => (a.colour === 'orange') - (b.colour === 'orange')).map(m => ({ ...m, ids: squares(m.at) }));      // the orange one on top
    const layer = (draw, alpha) => { S.start(w, h, this.s, this.ox, this.oy); draw(); g.globalAlpha = alpha; g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h); g.globalAlpha = 1; };
    g.clearRect(0, 0, w, h);
    if (!this.small) layer(() => floating(S, shown, turning ? [] : M), turning ? .3 : 1);          // the floating faces wait until the turn is over
    layer(() => solid(S, shown, M, turning), 1);
    if (this.small) return;
    const dark = matchMedia('(prefers-color-scheme: dark)').matches;
    g.fillStyle = dark ? '#b9b7ae' : '#6b6a64'; g.font = `${.37 * this.s}px system-ui, sans-serif`; g.textAlign = 'center';
    for (const [t, p] of [['left', [-1.5 - OUT, 1.86, -.36]], ['back', [-.36, 1.86, -1.5 - OUT]], ['front', [-2.2, -2.52, 1.5]], ['right', [1.5, -2.52, -2.2]], ['bottom', [2.75, -1.5 - OUT, .55]]]) g.fillText(t, ...this.at(p));
  }
  stop() { this.run++; }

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

  /** Plays moves one after the other from `cube`; the outlines `marks` go with their pieces, `stay` keeps its place. Resolves true when it reached the end. */
  async play(cube, moves, marks = [], speed = 1) {
    const run = ++this.run;
    let c = cube.copy();
    for (const m of moves) {
      const [axis, layers, k] = spec(m), angle = (k === 3 ? -1 : k) * Math.PI / 2, ms = (k === 2 ? 1300 : 850) / speed, t0 = performance.now();
      while (true) {
        const f = Math.min(1, (performance.now() - t0) / ms);
        if (run !== this.run) return false;
        this.show(c, marks, { axis, layers, angle: angle * (f * f * (3 - 2 * f)) });
        if (f === 1) break;
        await frameTime();
      }
      c = c.copy().turn(m); marks = marks.map(x => ({ ...x, at: movedTo(x.at, m) }));
      this.show(c, marks);
      await new Promise(r => setTimeout(r, 260));
      if (run !== this.run) return false;
    }
    return true;
  }
}
