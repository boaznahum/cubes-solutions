// Shows the barrel in a canvas of the page: the barrel (render.js), what is hidden beside it, outlines that go with their piece, and the turns.
// marks: [{at: 'UF', colour: 'orange'}]: the outline of the piece in this place; 'cyan': of the place itself.
import { PACE } from './pace.js';
import { COLOUR, PLACE, PLACES, goesWith, isWhole, moved, spec, words } from './barrel.js';
import { T } from './words.js';
import { drawn } from './arrows.js';
import { ridden } from './signs.js';
import { ASIDE, WORD, place } from './view.js';
import { middle } from './shape.js';
import { EYE, flat, hidden, ids, round, scene, solid } from './render.js';
import { CLICK_AT } from '../../shared/click.js';
import { arrow } from '../../shared/arrow.js';
import { solid as body } from '../../shared/solid.js';
import { badge } from '../../shared/signs.js';
import { Moving, quiet } from '../../shared/drawing.js';

/** How a turn is shown: {corner, axis, angle}: round which axis, and how far, the shorter way; the way of a clock for somebody who looks at the corner. */
export function motion(move) {
  const { corner } = spec(move); if (corner) { const n = Math.sqrt(3); return { corner, axis: PLACE[corner].map(v => v / n), angle: (move.endsWith("'") ? 1 : -1) * 2 * Math.PI / 3 }; }
  return { corner: null, ...{ y: { axis: [0, 1, 0], angle: Math.PI / 2 }, "y'": { axis: [0, 1, 0], angle: -Math.PI / 2 }, y2: { axis: [0, 1, 0], angle: Math.PI }, flip: { axis: [0, 0, 1], angle: Math.PI } }[move] };
}
/** The outlines after a turn: orange goes with its piece; cyan is a place, and goes only with the whole barrel. */
export const carried = (marks, move) => marks.map(m => (m.colour === 'orange' || isWhole(move) ? { ...m, at: moved(m.at, move) } : m));

const EYES = p => EYE[0] * p[0] + EYE[1] * p[1] + EYE[2] * p[2];
export class Drawing extends Moving {
  /** small: only the barrel, without the hidden sides (the pictures in the lists) */
  constructor(canvas, small = false) { super(canvas, small, PACE.flash); this.matters = null; }
  room = 1;                                                           // a small picture: so much larger than the barrel, for arrows that stand out from it (the list of moves)
  sides = '';                                                         // the hidden sides that are drawn: '', 'B', 'D' or 'BD'
  free = () => [];                                                    // the boxes of the buttons on the picture (view.js)
  sound = null;                                                       // only the big barrel of the guiding has one
  signs = []; signed = true;                                          // the small signs (signs.js), and whether the reader wants them
  size() {
    const r = window.devicePixelRatio || 1, w = this.wide = this.el.clientWidth || this.wide || 360, h = this.high = this.small ? w : this.el.clientHeight || this.high || 360, W = Math.round(w * r), H = Math.round(h * r), sides = this.small ? '' : this.sides;
    if (this.el.width !== W || this.el.height !== H) { this.el.width = W; this.el.height = H; }
    const key = [w, h, sides, document.documentElement.dir].join(); if (this.sat !== key) { this.sat = key; this.seat = place(w, h, sides, this.small ? [] : this.free()); }
    this.s = this.seat.s * r / this.room; this.ox = this.seat.ox * r; this.oy = this.seat.oy * r;
  }
  again() { if (this.el.clientWidth) { this.kept = null; super.again(); } }
  /** Other hidden sides from now on: the barrel grows or shrinks to its new size, those sides go and these come, softly (#271). True at the end; hurried(): the reader doesn't wait, so it is there at once.
   *  The barrel is drawn once, in its larger size; these pictures are then only made smaller and paler. */
  async look(sides, barrel, marks, ms, hurried = () => false) {
    const old = this.sides; if (old === sides && this.seat) return true;
    const was = this.seat && { ...this.seat }, run = ++this.run; this.sides = sides; if (!was || !ms) return true;
    const film = this.film(old, was, barrel, marks); if (!film) return true;
    for (const over = this.clock(ms); ;) { const f = over(); if (f === 1 || hurried()) break; film(f * f * (3 - 2 * f)); await this.next(); if (run !== this.run) return false; }
    this.show(barrel, marks); return true;
  }
  film(old, was, barrel, marks) {
    const S = scene(); if (!S) return null; this.size(); this.last = [barrel, marks, null];
    const { el, g, seat, sides } = this, { width: w, height: h } = el, r = window.devicePixelRatio || 1, px = o => ({ s: o.s * r, ox: o.ox * r, oy: o.oy * r }), from = px(was), to = px(seat), large = from.s > to.s ? from : to, shown = this.shown();
    const shots = [...'BD'].filter(k => old.includes(k) || sides.includes(k)).map(k => [k, old.includes(k) && sides.includes(k) ? [large, () => 1] : sides.includes(k) ? [to, f => f] : [from, f => 1 - f]]).concat([['', [large, () => 1]]]).map(([k, [at, alpha]], i) => {
      const c = (this.shots ||= [])[i] ||= document.createElement('canvas'), [x, y] = ASIDE[k] || [0, 0]; c.width = w; c.height = h; S.start(w, h, at.s, at.ox + x * at.s, at.oy - y * at.s); if (k) hidden(S, k, barrel, shown, marks); else solid(S, barrel, shown, marks); c.getContext('2d').drawImage(S.el, 0, 0, w, h, 0, 0, w, h); return { k, c, at, alpha };
    });
    return f => {
      if (el.width !== w || el.height !== h) return;                    // the phone was turned: the end of it comes at once
      for (const k of ['s', 'ox', 'oy']) this[k] = from[k] + (to[k] - from[k]) * f; g.clearRect(0, 0, w, h);
      for (const { k, c, at, alpha } of shots) { const z = this.s / at.s; g.globalAlpha = alpha(f); g.drawImage(c, this.ox - at.ox * z, this.oy - at.oy * z, w * z, h * z); if (k) this.words(k); } g.globalAlpha = 1; this.badges();
    };
  }
  /** A point in space on the picture. */
  at(p) { const [x, y] = flat(p); return [this.ox + x * this.s, this.oy - y * this.s]; }
  /** this.matters(piece) = false: it is drawn grey. A piece keeps its colour or its grey when it moves. */
  shown() { const { matters } = this; return p => (matters && !matters(p) ? 'grey' : COLOUR[p]); }
  show(barrel, marks = [], turning = null) {
    this.last = [barrel, marks, turning]; const S = scene(); if (!S) return;          // no picture to be had now: what was drawn last stays
    this.size(); const { width: w, height: h } = this.el, g = this.g, shown = this.shown(), sides = this.small ? '' : this.sides;
    g.clearRect(0, 0, w, h);
    if (sides) {                                                      // the hidden sides are drawn once and kept; while something turns they wait, pale and without outlines
      const on = turning ? [] : marks, key = [w, h, this.s, this.ox, this.oy, sides, barrel.key, ...PLACES.map(shown), JSON.stringify(on)].join();
      if (this.kept?.key !== key) { const el = this.kept?.el || document.createElement('canvas'), c = el.getContext('2d'); el.width = w; el.height = h; for (const k of sides) { const [x, y] = ASIDE[k]; S.start(w, h, this.s, this.ox + x * this.s, this.oy - y * this.s); hidden(S, k, barrel, shown, on); c.drawImage(S.el, 0, 0, w, h, 0, 0, w, h); } this.kept = { key, el }; }
      g.globalAlpha = turning ? .3 : 1; g.drawImage(this.kept.el, 0, 0); g.globalAlpha = 1;
    }
    S.start(w, h, this.s, this.ox, this.oy); solid(S, barrel, shown, marks, turning); g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h);
    if (!turning) for (const a of this.arrows) if (a.axis) body(g, p => this.at(p), a); else arrow(g, a.pts.map(p => this.at(p)), this.s * .62, a);
    this.badges(turning); for (const k of sides) this.words(k);
  }
  /** A corner turns, and the edges that come to another place settle there (barrel.js): halfway the one picture melts into the other. to: the barrel whose edges have settled when it has turned; much: 0 to 1. */
  melt(barrel, to, marks, turning, much) {
    if (!much || much === 1) return this.show(much ? to : barrel, marks, turning);
    this.show(barrel, marks, turning); const S = scene(); if (!S) return; const { width: w, height: h } = this.el, c = this.melted ||= document.createElement('canvas'), m = c.getContext('2d'), shown = this.shown(); if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
    m.globalCompositeOperation = 'copy'; m.globalAlpha = 1 - much; S.start(w, h, this.s, this.ox, this.oy); solid(S, barrel, shown, marks, turning); m.drawImage(S.el, 0, 0, w, h, 0, 0, w, h);
    m.globalCompositeOperation = 'lighter'; m.globalAlpha = much; S.start(w, h, this.s, this.ox, this.oy); solid(S, to, shown, marks, turning); m.drawImage(S.el, 0, 0, w, h, 0, 0, w, h);
    this.g.clearRect(0, 0, w, h); if (this.kept && !this.small && this.sides) { this.g.globalAlpha = .3; this.g.drawImage(this.kept.el, 0, 0); this.g.globalAlpha = 1; } this.g.drawImage(c, 0, 0); this.badges(turning); for (const k of this.small ? '' : this.sides) this.words(k);
  }
  /** The signs, also while something turns: where each piece is then, and how much of its sign is seen. What is only at the back has it there, while the back is drawn. */
  badges(turning = null) {
    if (!this.signed) return; const t = turning && round(turning.axis, turning.angle), by = (m, v) => [0, 1, 2].map(i => m[i] * v[0] + m[3 + i] * v[1] + m[6 + i] * v[2]);
    for (const { at, kind } of this.signs) {
      const on = t && (!turning.corner || goesWith(turning.corner, at)); let p = middle(at), n = at[0] === 'U' && at.length === 2 ? [0, 1, 0] : [p[0], 0, p[2]];
      if (!turning && EYES(n) <= 0) { if (kind !== 'safe' && !this.small && this.sides.includes('B')) { const [x, y] = this.at(p); badge(this.g, [x + ASIDE.B[0] * this.s, y - ASIDE.B[1] * this.s], kind, this.s * .13, 1); } continue; }
      if (on) { p = by(t, p); n = by(t, n); } let seen = Math.min(1, EYES(n) * 4); if (seen <= 0) continue;
      if (on && turning.corner) for (let k = .12; k < 2; k += .07) { const q = p.map((v, i) => v + k * EYE[i]); if (Math.hypot(q[0], q[2]) < .96 && Math.abs(q[1]) < .96) seen = 0; }      // something of the barrel is in front of it
      if (seen > 0) badge(this.g, this.at(p), kind, this.s * .13, seen);
    }
  }
  words(k) { const { g } = this, r = window.devicePixelRatio || 1; g.fillStyle = quiet(); g.font = `${Math.min(.2 * this.s, 15 * r)}px system-ui, sans-serif`; g.textAlign = 'center'; g.fillText(T({ B: 'back', D: 'bottom' }[k]), this.ox + WORD[k][0] * this.s, this.oy + WORD[k][1] * this.s); }
  /** Arrows that say what will happen (the kinds in arrows.js) grow on the barrel; they stay until this.arrows is emptied. */
  grow(barrel, marks, list, ms) { return this.growing(barrel, marks, drawn(list), ms); }
  /** One sentence can name both the piece and its place: colour may be a list. */
  flashed(barrel, marks, colour, alpha) { this.show(barrel, marks.map(m => (colour.includes(m.colour) ? { ...m, alpha } : m))); }
  /** The piece at a point of the canvas, in its own CSS pixels: {piece, part}, or null. Only the barrel itself, not the hidden sides. */
  pieceAt(x, y) {
    const S = scene(); if (!S || !this.last) return null; const k = this.el.width / this.el.clientWidth, { width: w, height: h } = this.el;
    S.start(w, h, this.s, this.ox, this.oy); return ids(S, w, h, this.last[0], this.last[2])(x * k, y * k);
  }
  /** The same for a barrel that is entered by hand and not whole yet (hand.js): only the whole of it turns. */
  async playing(entered, moves) {
    const run = ++this.run;
    for (const m of moves) for (const { axis, angle } = motion(m), over = this.clock(PACE.halfTurn); ;) { const f = over(); this.show(entered, [], { corner: null, axis, angle: angle * (f * f * (3 - 2 * f)) }); await this.next(); if (run !== this.run) return false; if (f === 1) break; }
    return true;
  }
  /** Plays turns one after the other from `barrel`. Resolves true when it reached the end. */
  async play(barrel, moves, marks = [], speed = 1) {
    const run = ++this.run; let b = barrel.copy();
    for (const m of Array.isArray(moves) ? moves : words(moves)) {
      const { corner, axis, angle } = motion(m), ms = (Math.abs(angle) > 2.2 ? PACE.halfTurn : PACE.turn) / speed, over = this.clock(ms); const to = corner && b.settling(m); let sound = corner ? this.sound : null;      // a click for each turn of a corner, none for the whole barrel
      sound?.slide(ms / this.rate);
      for (;;) {
        const f = over(); if (run !== this.run) { sound?.stop(); return false; }
        if (sound && f >= CLICK_AT) { sound.click(this.rate >= PACE.fast); sound = null; }
        const t = { corner, axis, angle: angle * (f * f * (3 - 2 * f)) }; if (to) this.melt(b, to, marks, t, Math.max(0, Math.min(1, (f - .25) / .5))); else this.show(b, marks, t); if (f === 1) break; await this.next();
      }
      b = b.copy().turn(m); marks = carried(marks, m); this.signs = ridden(this.signs, m); this.show(b, marks);
      await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate)); if (run !== this.run) return false;
    }
    return true;
  }
}
