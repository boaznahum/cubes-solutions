// The puzzle in a canvas of the page while guiding: the live drawing (render.js), outlines that fade and go with their piece, arrows, and beside it one corner as you look straight at it.
// The marks: script.js. The names of the methods are those of the other apps.
import { PACE } from './pace.js';
import { T } from './words.js';
import { arrow, arrows } from './arrows.js';
import { AXIS, CORNERS, cap, corner, dot, nameOf, on, step as move } from './cube.js';
import { GUIDE } from './guide.js';
import { camera, draw } from './render.js';
import { NAMES } from './say.js';
import { carried, pieceAt } from './script.js';
import { look } from './see.js';
import { PINK, RIM_WHITE } from '../../shared/marks.js';

export const VIEW = { yaw: 32, pitch: 27 };      // the reader's hold: the front, the top and the right side are seen; so are all corners but the one at the bottom back left
const INK = { orange: PINK, cyan: '#00c8ff' }, frame = () => new Promise(r => { let done = false; const go = () => { if (!done) { done = true; r(); } }; requestAnimationFrame(go); setTimeout(go, 100); });      // (a hidden page gets no frames)
const SMALL = .625, NAME = { L: 'left', B: 'back', D: 'bottom' };      // the hidden faces float at the bottom, left and right of the cube
const sheet = () => document.createElement('canvas'), ends = f => Math.max(0, Math.min(1, Math.abs(f - .5) * 4 - 1));      // ends: 1 as a movement begins and ends, 0 in the middle
const COLOUR = { U: 'O', D: 'R', F: 'Y', B: 'W', R: 'G', L: 'B' };
const drawn = new Map(), again = () => { if (!document.hidden) for (const [el, d] of drawn) if (!el.isConnected) drawn.delete(el); else if (el.clientWidth && d.last) d.show(...d.last); };      // every picture of the page, the small ones too (#196)
document.addEventListener('picturelost', () => setTimeout(again, 500)); document.addEventListener('visibilitychange', again); addEventListener('pageshow', again);      // the phone may take the picture away in the background (issue 100)

export class Drawing {
  /** small: only the puzzle, for the lists */
  constructor(canvas, small = false) { Object.assign(this, { el: canvas, g: canvas.getContext('2d'), small, run: 0, rate: 1, matters: null, arrows: [], close: null, faces: [],  fine: 3, mask: sheet(), ring: sheet(), side: sheet() }); drawn.set(canvas, this); }
  size() {
    const w = this.el.clientWidth || 300, h = this.small && !this.el.clientHeight ? w : this.el.clientHeight || w, k = this.small ? Math.min(2, devicePixelRatio || 1) : Math.min(Math.max(devicePixelRatio || 1, 2), this.moving ? this.fine : 3), W = Math.round(w * k), H = Math.round(h * k);
    if (this.el.width !== W || this.el.height !== H) { this.el.width = W; this.el.height = H; }
    this.s = Math.min(W / (this.small ? 3.6 : 5.2), H / 3.6); this.x = W / 2; this.y = this.small ? H / 2 : Math.max(1.72 * this.s, H / 2 - .55 * this.s);      // the corner and the hidden faces beside it have their places, always: nothing moves when they come
  }
  at(p) { const [x, y] = on(this.cam, p); return [this.x + x * this.s, this.y - y * this.s]; }
  /** marks: outlines. turning: {pose, f, ends: marks after it} in the middle of a movement. */
  show(cube, marks = [], turning = null) {
    this.last = [cube, marks, turning]; this.moving = !!turning; this.size(); this.cam = camera(VIEW.yaw, VIEW.pitch); const pose = turning ? turning.pose : cube.pose, how = { ...VIEW, scale: this.s, x: this.x, y: this.y }, grey = this.matters ? q => !this.matters(q) : undefined;
    if (!draw(this.el, pose, { ...how, grey, paint: this.paint })) return;                      // no picture to be had now: what was drawn last stays
    const over = marks.map(m => m.piece).filter(Boolean), all = [...marks].sort((a, b) => (a.colour === 'orange') - (b.colour === 'orange'));
    if (!this.small) this.float(cube, turning, how, grey, all, over);
    for (const m of all) {      // orange last: a place that is reached shows its piece
      const q = m.piece || pieceAt(cube, m.place), gone = m.place && turning && turning.moving.includes(q) && !turning.whole; if (m.place && over.includes(q)) continue;
      this.outline(pose, how, q, INK[m.colour], (m.alpha ?? 1) * (gone ? ends(turning.f) : 1));      // a place that is empty for a moment has no outline
    }
    for (const m of all) if (m.label && !turning) {      // the name of a place, on its corner
      const g = this.g, size = .23 * this.s, [x, y] = this.at(corner(m.place).map(v => v * .66)); g.save(); g.globalAlpha = m.alpha ?? 1; g.font = `600 ${size}px system-ui, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; const wide = g.measureText(T(m.label)).width + .7 * size;
      g.fillStyle = '#fffffff0'; g.strokeStyle = '#1b1b1b'; g.lineWidth = .02 * this.s; g.beginPath(); g.roundRect(x - wide / 2, y - .75 * size, wide, 1.5 * size, .4 * size); g.fill(); g.stroke(); g.fillStyle = '#1b1b1b'; g.fillText(T(m.label), x, y + .04 * size); g.restore();
    }
    if (this.small) return;
    if (this.close && !turning) this.straight(cube);
    if (this.close) { const g = this.g; g.save(); g.globalAlpha = this.near ?? 1;      // a little smaller where there is little height: it stays clear of the cube
      const k = this.s / this.side.s * Math.max(.86, Math.min(1, .86 + .3 * (this.el.height / this.s - 4.5))); g.drawImage(this.side, 0, this.el.height - this.side.height * k, this.side.width * k, this.side.height * k); g.restore(); }
    if (!turning) for (const a of this.arrows) arrow(this.g, a.map(p => this.at(p)), this.s * .62);
  }
  /** The hidden faces in question, small, beside the cube, as if you saw them through the puzzle: the star and its four corners. They go as a movement begins and come with their new colours as it ends; in a row of moves only after the last one. */
  float(cube, turning, how, grey, marks, over) {
    const come = turning?.f > .5, faces = come ? turning.faces || this.faces : this.faces, alpha = turning ? (come ? !turning.more : !this.away) * ends(turning.f) : +!this.away; if (!faces.length || !alpha) return;
    this.floats = []; const from = come ? turning.next : cube, s = this.s * SMALL, { width: w, height: h } = this.el, c = this.apart ||= sheet(); if (c.width !== w || c.height !== h) { c.width = w; c.height = h; } this.g.save(); this.g.globalAlpha = alpha;
    for (const f of faces) {
      const mid = on(this.cam, AXIS[f].map(v => -v)), px = Math.min(w / 2 / this.s - .88, 2.3) * (f === 'L' || (f === 'D' && faces.includes('B')) ? -1 : 1), py = -Math.min(1.72, (h - this.y) / this.s - .98) + (f === 'D' ? .12 : 0), x = this.x + px * this.s - mid[0] * s, y = this.y - py * this.s + mid[1] * s, mine = new Set([pieceAt(from, f), ...CORNERS.map(nameOf).filter(n => n.includes(f)).map(n => pieceAt(from, n)), ...(this.leaves ? CORNERS.map(nameOf).filter(n => n.includes(f)).map(n => pieceAt(from, `${n}:${f}`)) : [])]), view = { ...how, scale: s, x, y, mirror: f, only: q => mine.has(q) };
      if (!draw(c, from.pose, { ...view, grey })) break; this.g.drawImage(c, 0, 0); this.floats.push({ f, x: this.x + px * this.s, y: this.y - py * this.s, star: NAMES[look(from)[f]] });
      for (const m of marks) { const q = m.piece || pieceAt(from, m.place); if ((q === pieceAt(from, f) || (mine.has(q) && this.leaves)) && !(m.place && over.includes(q))) this.outline(from.pose, view, q, INK[m.colour], alpha * (m.alpha ?? 1), .8); }
      this.g.fillStyle = matchMedia('(prefers-color-scheme: dark)').matches ? '#b9b7ae' : '#6b6a64'; this.g.font = `${.2 * this.s}px system-ui, sans-serif`; this.g.textAlign = 'center'; this.g.fillText(T(NAME[f]), this.x + px * this.s, this.y - py * this.s + (f === 'D' ? 1.02 : .9) * this.s);
    }
    this.g.restore();
  }
  /** Round the outer faces of a piece that look our way; the piece alone, so that no tip of a star before it makes a dent. */
  outline(pose, how, piece, ink, alpha, wide = 1) {
    if (!alpha || (piece.startsWith('star') && !how.mirror && dot(on(pose[piece], AXIS[piece.slice(5)]), this.cam.slice(6)) <= 0)) return; const { width: w, height: h } = this.el, { mask, ring } = this; for (const c of [mask, ring]) if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
    draw(mask, pose, { ...how, keep: false, only: q => q === piece, mask: () => true }); const g = ring.getContext('2d');
    for (const [colour, r] of ink === PINK ? [[RIM_WHITE, .088], [ink, .07], [RIM_WHITE, .018]] : [['#1a1a1a', .072], [ink, .056]]) {
      g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, w, h); for (let i = 0; i < 20; i++) g.drawImage(mask, Math.cos(i * Math.PI / 10) * r * wide * this.s, Math.sin(i * Math.PI / 10) * r * wide * this.s);
      g.globalCompositeOperation = 'source-in'; g.fillStyle = colour; g.fillRect(0, 0, w, h); g.globalCompositeOperation = 'destination-out'; g.drawImage(mask, 0, 0);
      this.g.save(); this.g.globalAlpha = alpha; this.g.drawImage(ring, 0, 0); this.g.restore();
    }
  }
  /** One corner alone, as you look straight at it: {place, piece, round}. round: from its white anticlockwise to the next colour. */
  straight(cube) {
    const s = this.s, c = this.side, r = .74 * s, w = Math.ceil(2 * r + .1 * s), high = .34 * s; c.width = w; c.height = Math.ceil(2 * r + high + .1 * s); c.s = s;
    const piece = this.close.piece, m = cube.pose[piece], axis = cap(m, piece), yaw = Math.atan2(axis[0], axis[2]) * 180 / Math.PI, pitch = Math.sign(axis[1]) * Math.atan(Math.SQRT1_2) * 180 / Math.PI, x = w / 2, y = r + .05 * s, g = c.getContext('2d');
    draw(c, cube.pose, { yaw, pitch, scale: s * .92, x, y, only: q => q === piece });
    g.globalCompositeOperation = 'destination-over'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fillStyle = 'rgba(128,128,128,.38)'; g.fill(); g.globalCompositeOperation = 'source-over'; g.lineWidth = .03 * s; g.strokeStyle = 'rgba(128,128,128,.6)'; g.stroke();
    if (this.close.round) {
      const cam = camera(yaw, pitch), white = Object.keys(AXIS).find(f => COLOUR[f] === 'W' && GUIDE.pieces[piece].colours.includes(f)), [a, b] = on(cam, on(m, AXIS[white])), from = Math.atan2(b, a) + .3, R = .47 * s;
      arrow(g, Array.from({ length: 33 }, (_, i) => { const t = from + 1.75 * i / 32; return [x + R * Math.cos(t), y - R * Math.sin(t)]; }), s * .42);
    }
    g.fillStyle = matchMedia('(prefers-color-scheme: dark)').matches ? '#b9b7ae' : '#6b6a64'; g.font = `${.2 * s}px system-ui, sans-serif`; g.textAlign = 'center'; g.fillText(T('straight on'), x, 2 * r + .29 * s);
  }
  stop() { this.run++; }
  rest() {}
  /** How much of ms is over, 0 to 1. rate: 3 = everything goes three times as fast, also what has begun. */
  clock(ms) { let f = 0, t = performance.now(); return () => { const now = performance.now(); f = Math.min(1, f + (now - t) * this.rate / ms); t = now; return f; }; }
  /** The arrows of a movement grow; they stay until this.arrows is emptied. */
  async grow(cube, marks, m, ms) {
    const run = ++this.run, over = this.clock(ms), all = arrows(m, camera(VIEW.yaw, VIEW.pitch).slice(6));
    for (let f = 0; f < 1;) { f = over(); const e = 1 - (1 - f) ** 3; this.arrows = all.map(a => a.slice(0, Math.max(6, Math.round(a.length * e)))); this.show(cube, marks); await frame(); if (run !== this.run) return false; }
    return true;
  }
  /** From the outlines `old` to the outlines `now`: slowly, what is in both stays. True at the end. */
  async fade(cube, old, now, ms) {
    const run = ++this.run, over = this.clock(ms), id = m => (m.piece || m.place) + m.colour, not = l => { const has = new Set(l.map(id)); return m => !has.has(id(m)); }, go = old.filter(not(now)), stay = old.filter(m => !go.includes(m)), come = now.filter(not(old));
    for (let f = 0; f < 1;) { f = over(); this.show(cube, [...stay, ...go.map(m => ({ ...m, alpha: 1 - f })), ...come.map(m => ({ ...m, alpha: f }))]); await frame(); if (run !== this.run) return false; }
    return true;
  }
  /** The outlines of this colour flash, softly, until over() says that the sentence is done; then they stand still again. While held() they wait (#202).
   *  The cube is drawn only twice, without these outlines and with them; each frame mixes the two pictures, so that a phone has little to do. */
  async flash(cube, marks, colour, over, held) {
    const run = ++this.run, without = sheet(), whole = sheet(), keep = (c, l) => { this.show(cube, l); c.width = this.el.width; c.height = this.el.height; c.getContext('2d').drawImage(this.el, 0, 0); }; let ms = 0, t = performance.now(), last = null;
    while (!over()) {
      if (this.last !== last) { keep(without, marks.map(m => (m.colour === colour ? { ...m, alpha: 0 } : m))); keep(whole, marks); last = this.last; t = performance.now(); }      // at the start, and when the page has drawn the cube anew: another size, back from the background
      const now = performance.now(); if (!held()) ms += now - t; t = now;
      this.mix(without, whole, .58 + .42 * Math.cos(ms / PACE.flash * 2 * Math.PI)); await frame(); if (run !== this.run) return false;
    }
    this.show(cube, marks); return true;
  }
  /** Between two pictures: f = 0 the first, 1 the second. */
  mix(one, two, f) {
    const g = this.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'copy'; g.globalAlpha = 1 - f; g.drawImage(one, 0, 0); g.globalCompositeOperation = 'lighter'; g.globalAlpha = f; g.drawImage(two, 0, 0); g.restore();
  }
  /** Plays one movement; the outlines go with it. True when it reached its end. */
  async play(cube, m, marks = [], faces = this.faces, more = false) {
    const run = ++this.run, { at, next, moving } = move(cube, m), then = carried(marks, m), whole = m.kind === 'hold' || m.kind === 'cube', over = this.clock(PACE[whole ? 'wholeTurn' : m.kind === 'all' ? 'openTurn' : 'turn']); let before = 0;
    for (let f = 0; f < 1;) {
      f = over(); const t = performance.now(); this.show(cube, marks, { pose: at(f), f, moving, whole, next, faces, more }); await frame(); if (run !== this.run) return false;
      const took = performance.now() - t, both = Math.min(took, before); before = document.hidden ? 0 : took; if (both > PACE.slowFrame) { this.fine = Math.max(1, Math.min(this.fine, 3) * Math.max(.5, Math.sqrt(PACE.slowFrame / both))); before = 0; }      // a slow phone: coarser pictures while it moves
    }
    this.faces = faces; this.away = more; this.show(next, then); await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate)); return run === this.run;
  }
}
