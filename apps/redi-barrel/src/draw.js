// Shows the barrel in a canvas of the page: the barrel (render.js), what is hidden beside it, outlines that go with their piece, and the turns.
// marks: [{at: 'UF', colour: 'orange'}]: the outline of the piece in this place; 'cyan': of the place itself.
import { PACE } from './pace.js';
import { COLOUR, PLACE, isWhole, moved, spec, words } from './barrel.js';
import { flat, hidden, ids, scene, solid } from './render.js';
import { CLICK_AT } from '../../shared/click.js';
import { Moving } from '../../shared/drawing.js';

/** How a turn is shown: {corner, axis, angle}: round which axis, and how far, the shorter way; the way of a clock for somebody who looks at the corner. */
export function motion(move) {
  const { corner } = spec(move); if (corner) { const n = Math.sqrt(3); return { corner, axis: PLACE[corner].map(v => v / n), angle: (move.endsWith('i') ? 1 : -1) * 2 * Math.PI / 3 }; }
  return { corner: null, ...{ y: { axis: [0, 1, 0], angle: Math.PI / 2 }, yi: { axis: [0, 1, 0], angle: -Math.PI / 2 }, y2: { axis: [0, 1, 0], angle: Math.PI }, flip: { axis: [0, 0, 1], angle: Math.PI } }[move] };
}
/** The outlines after a turn: orange goes with its piece; cyan is a place, and goes only with the whole barrel. */
export const carried = (marks, move) => marks.map(m => (m.colour === 'orange' || isWhole(move) ? { ...m, at: moved(m.at, move) } : m));

/** Where the hidden sides stand beside the barrel, in radii, across and up; and how wide and high the picture is with them: [left, right, bottom, top] from the middle of the barrel. */
export const ASIDE = { B: [2.25, -.5], D: [0, -1.55] }, ROOM = { '': [-1.45, 1.45, -1.47, 1.47], D: [-1.45, 1.45, -3.0, 1.47], B: [-1.45, 3.33, -1.47, 1.47], BD: [-1.45, 3.33, -3.0, 1.47] };

export class Drawing extends Moving {
  /** small: only the barrel, without the hidden sides (the pictures in the lists) */
  constructor(canvas, small = false) { super(canvas, small, PACE.flash); this.matters = null; }
  sides = '';                                                         // the hidden sides that are drawn: '', 'B', 'D' or 'BD'
  sound = null;                                                       // only the big barrel of the guiding has one
  size() {
    const r = window.devicePixelRatio || 1, w = this.el.clientWidth || 360, h = this.el.clientHeight || 360, W = Math.round(w * r), H = Math.round(h * r);
    if (this.el.width !== W || this.el.height !== H) { this.el.width = W; this.el.height = H; }
    const [a, b, c, d] = ROOM[this.small ? '' : this.sides], s = this.s = Math.min(W / (b - a), H / (d - c)); this.ox = W / 2 - s * (a + b) / 2; this.oy = H / 2 + s * (c + d) / 2;
  }
  /** A point in space on the picture. */
  at(p) { const [x, y] = flat(p); return [this.ox + x * this.s, this.oy - y * this.s]; }
  /** this.matters(piece) = false: it is drawn grey. A piece keeps its colour or its grey when it moves. */
  show(barrel, marks = [], turning = null) {
    this.last = [barrel, marks, turning]; const S = scene(); if (!S) return;          // no picture to be had now: what was drawn last stays
    this.size(); const { width: w, height: h } = this.el, g = this.g, shown = p => (this.matters && !this.matters(p) ? 'grey' : COLOUR[p]);
    const layer = (x, y, draw) => { S.start(w, h, this.s, this.ox + x * this.s, this.oy - y * this.s); draw(); g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h); };
    g.clearRect(0, 0, w, h);
    if (!this.small) { g.globalAlpha = turning ? .3 : 1; for (const side of this.sides) layer(...ASIDE[side], () => hidden(S, side, barrel, shown, turning ? [] : marks)); g.globalAlpha = 1; }      // while something turns they wait, pale
    layer(0, 0, () => solid(S, barrel, shown, marks, turning));
  }
  /** The piece at a point of the canvas, in its own CSS pixels: {piece, part}, or null. Only the barrel itself, not the hidden sides. */
  pieceAt(x, y) {
    const S = scene(); if (!S || !this.last) return null; const k = this.el.width / this.el.clientWidth, { width: w, height: h } = this.el;
    S.start(w, h, this.s, this.ox, this.oy); return ids(S, w, h, this.last[0], this.last[2])(x * k, y * k);
  }
  /** Plays turns one after the other from `barrel`. Resolves true when it reached the end. */
  async play(barrel, moves, marks = [], speed = 1) {
    const run = ++this.run; let b = barrel.copy();
    for (const m of Array.isArray(moves) ? moves : words(moves)) {
      const { corner, axis, angle } = motion(m), ms = (Math.abs(angle) > 2.2 ? PACE.halfTurn : PACE.turn) / speed, over = this.clock(ms); let sound = corner ? this.sound : null;      // a click for each turn of a corner, none for the whole barrel
      sound?.slide(ms / this.rate);
      for (;;) {
        const f = over(); if (run !== this.run) { sound?.stop(); return false; }
        if (sound && f >= CLICK_AT) { sound.click(this.rate >= PACE.fast); sound = null; }
        this.show(b, marks, { corner, axis, angle: angle * (f * f * (3 - 2 * f)) }); if (f === 1) break; await this.next();
      }
      b = b.copy().turn(m); marks = carried(marks, m); this.show(b, marks);
      await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate)); if (run !== this.run) return false;
    }
    return true;
  }
}
