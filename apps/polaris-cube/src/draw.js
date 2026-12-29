// The puzzle in a canvas of the page while guiding: the live drawing (render.js), outlines that fade and go with their piece, arrows, and beside it one corner as you look straight at it.
// The marks: script.js. The names of the methods are those of the other apps.
import { PACE } from './pace.js';
import { T } from './words.js';
import { arrows, FAR, RING } from './arrows.js';
import { AXIS, CORNERS, cap, corner, dot, nameOf, on, step as move } from './cube.js';
import { GUIDE } from './guide.js';
import { camera, draw } from './render.js';
import { NAMES } from './say.js';
import { carried, pieceAt } from './script.js';
import { arrow, row } from '../../shared/arrow.js';
import { Moving, quiet } from '../../shared/drawing.js';
import { PINK, RIM_WHITE } from '../../shared/marks.js';

export const VIEW = { yaw: 25, pitch: 27 };      // the reader's hold: the front, the top and the right side are seen, the front largest (#217); so are all corners but the one at the bottom back left
const INK = { orange: PINK, cyan: '#00c8ff' };
const SMALL = .5, NAME = { L: 'left', B: 'back', D: 'bottom' };      // the hidden faces float in a row below the cube: left, bottom, back (#217)
const sheet = () => document.createElement('canvas'), ends = f => Math.max(0, Math.min(1, Math.abs(f - .5) * 4 - 1));      // ends: 1 as a movement begins and ends, 0 in the middle
const COLOUR = { U: 'O', D: 'R', F: 'Y', B: 'W', R: 'G', L: 'B' };

export class Drawing extends Moving {
  /** small: only the puzzle, for the lists */
  constructor(canvas, small = false) { super(canvas, small, PACE.flash); Object.assign(this, { matters: null, close: null, faces: [], fine: 3, mask: sheet(), ring: sheet(), side: sheet() }); }
  patience = 500;                                                     // the phone took the picture away: so long until it is drawn anew
  again() { if (this.el.clientWidth) super.again(); }
  size() {
    const w = this.el.clientWidth || 300, h = this.small && !this.el.clientHeight ? w : this.el.clientHeight || w, k = this.small ? Math.min(2, devicePixelRatio || 1) : Math.min(Math.max(devicePixelRatio || 1, 2), this.moving ? this.fine : 3), W = Math.round(w * k), H = Math.round(h * k);
    if (this.el.width !== W || this.el.height !== H) { this.el.width = W; this.el.height = H; }
    this.s = Math.min(W / (this.small ? 4.6 : 5.2), H / (this.small ? 4.4 : 4.7)); this.x = W / 2; this.y = this.small ? H / 2 : Math.max(1.62 * this.s, (H - 1.5 * this.s) / 2);      // the hidden faces have their places, always: nothing moves when they come
  }
  at(p) { const [x, y] = on(this.cam, p); return [this.x + x * this.s, this.y - y * this.s]; }
  /** marks: outlines. turning: {pose, f, ends: marks after it} in the middle of a movement. */
  show(cube, marks = [], turning = null) {
    this.last = [cube, marks, turning]; this.moving = !!turning; this.size(); const view = this.view || VIEW; this.cam = camera(view.yaw, view.pitch); const pose = turning ? turning.pose : cube.pose, how = { ...view, scale: this.s, x: this.x, y: this.y }, grey = this.matters ? q => !this.matters(q) : undefined;
    if (!draw(this.el, pose, { ...how, grey, pale: this.stays, paint: this.paint })) return;                      // no picture to be had now: what was drawn last stays
    const over = marks.map(m => m.piece).filter(Boolean), all = [...marks].sort((a, b) => (a.colour === 'orange') - (b.colour === 'orange'));
    if (!this.small) this.float(cube, turning, how, grey, all, over);
    for (const m of all) {      // orange last: a place that is reached shows its piece
      const q = m.piece || pieceAt(cube, m.place), gone = m.place && turning && turning.moving.includes(q) && !turning.whole; if (m.place && over.includes(q)) continue;
      this.outline(pose, how, q, INK[m.colour], (m.alpha ?? 1) * (gone ? ends(turning.f) : 1));      // a place that is empty for a moment has no outline
    }
    for (const m of all) if (m.label && !turning) {      // the name of a place, on its corner
      const g = this.g, size = .23 * this.s, [x, y] = this.at(corner(m.place).map(v => v * .66)); g.save(); g.globalAlpha = m.alpha ?? 1; g.font = `700 ${size * 1.15}px ui-monospace, Menlo, 'DejaVu Sans Mono', monospace`; g.textAlign = 'center'; g.textBaseline = 'middle'; const wide = g.measureText(T(m.label)).width + .7 * size;
      g.fillStyle = '#fffffff0'; g.strokeStyle = '#1b1b1b'; g.lineWidth = .02 * this.s; g.beginPath(); g.roundRect(x - wide / 2, y - .75 * size, wide, 1.5 * size, .4 * size); g.fill(); g.stroke(); g.fillStyle = '#1b1b1b'; g.fillText(T(m.label), x, y + .04 * size); g.restore();
    }
    if (this.small) { if (!turning) for (const a of this.arrows) a.axis ? this.axis(a) : arrow(this.g, a.pts.map(p => this.at(p)), this.s * .75); return; }
    if (!turning?.whole) this.front();
    if (this.close && !turning) this.straight(cube);
    if (this.close) { const g = this.g; g.save(); g.globalAlpha = this.near ?? 1;      // a little smaller where there is little height: it stays clear of the cube
      const k = this.s / this.side.s * Math.max(.86, Math.min(1, .86 + .3 * (this.el.height / this.s - 4.5))); g.drawImage(this.side, 0, this.el.height - this.side.height * k, this.side.width * k, this.side.height * k); g.restore(); }
    if (!turning) for (const a of this.arrows) a.axis ? this.axis(a) : arrow(this.g, a.pts.map(p => this.at(p)), this.s * .62);
  }
  /** A corner's axis straight out of it, and the ring round it that shows the way: behind the axis first, then the axis, then what is in front (#217).  */
  axis({ pts, axis: c }) {
    const g = this.g, s = this.s * (this.small ? 1.1 : 1), S = this.s, PURPLE = '#7a2fdc', to = p => { const [x, y, z] = on(this.cam, p); return [this.x + x * S, this.y - y * S, z]; }, middle = to(c.map(v => v * RING))[2], q = pts.map(to), wide = .075 * s;
    const line = (l, w) => { if (l.length < 2) return; for (const [ink, more] of [['#fff', .06 * s], [PURPLE, 0]]) { g.strokeStyle = ink; g.lineWidth = w + more; g.beginPath(); l.forEach((p, i) => (i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]))); g.stroke(); } };
    const head = ([X, Y], [x, y], h) => { const l = Math.hypot(X - x, Y - y) || 1, u = (X - x) / l * h, v = (Y - y) / l * h; g.beginPath(); g.moveTo(X + u * .75, Y + v * .75); g.lineTo(X - u * .35 - v * .55, Y - v * .35 + u * .55); g.lineTo(X - u * .35 + v * .55, Y - v * .35 - u * .55); g.closePath(); g.strokeStyle = '#fff'; g.lineWidth = .06 * s; g.stroke(); g.fillStyle = PURPLE; g.fill(); };
    const parts = [[], []]; q.forEach((p, i) => { const k = +(p[2] >= middle), l = parts[k]; if (!i || +(q[i - 1][2] >= middle) !== k) l.push(i ? [q[i - 1]] : []); l[l.length - 1].push(p); });
    g.save(); g.lineJoin = g.lineCap = 'round'; parts[0].forEach(l => line(l, wide)); const [a, b] = [c.map(v => v * .97), c.map(v => v * FAR)].map(to); line([a, b], wide * 1.25); head(b, a, .27 * s); parts[1].forEach(l => line(l, wide)); head(q[q.length - 1], q[q.length - 3], .25 * s); g.restore();
  }
  /** The word "Front" below the front side: two sides look alike, and every name of a move counts from this one (#217). */
  front() {
    const g = this.g, size = .21 * this.s, [x, y] = this.at([-.5, -1.02, 1]), word = T('Front'); g.save(); g.font = `600 ${size}px system-ui, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; const wide = g.measureText(word).width + .8 * size, mid = y + 1.05 * size;
    g.fillStyle = '#1b1b1b'; g.strokeStyle = '#fff'; g.lineWidth = .02 * this.s; g.beginPath(); g.roundRect(x - wide / 2, mid - .7 * size, wide, 1.4 * size, .4 * size); g.fill(); g.stroke(); g.fillStyle = '#fff'; g.fillText(word, x, mid + .05 * size); g.restore();
  }
  /** The hidden faces in question, small, beside the cube, as if you saw them through the puzzle: the star and its four corners. They go as a movement begins and come with their new colours as it ends; in a row of moves only after the last one. */
  float(cube, turning, how, grey, marks, over) {
    const come = turning?.f > .5, faces = come ? turning.faces || this.faces : this.faces, alpha = turning ? (come ? !turning.more : !this.away) * ends(turning.f) : +!this.away; if (!faces.length || !alpha) return;
    this.floats = []; const from = come ? turning.next : cube, s = this.s * SMALL, { width: w, height: h } = this.el, c = this.apart ||= sheet(); if (c.width !== w || c.height !== h) { c.width = w; c.height = h; } this.g.save(); this.g.globalAlpha = alpha;
    for (const f of faces) {
      const mid = on(this.cam, AXIS[f].map(v => -v)), px = 1.72 * { L: -1, D: 0, B: 1 }[f], py = -((h - this.y) / this.s - .98), x = this.x + px * this.s - mid[0] * s, y = this.y - py * this.s + mid[1] * s, mine = new Set([pieceAt(from, f), ...CORNERS.map(nameOf).filter(n => n.includes(f)).map(n => pieceAt(from, n)), ...(this.leaves ? CORNERS.map(nameOf).filter(n => n.includes(f)).map(n => pieceAt(from, `${n}:${f}`)) : [])]), view = { ...how, scale: s, x, y, mirror: f, only: q => mine.has(q) };
      if (!draw(c, from.pose, { ...view, grey })) break; this.g.drawImage(c, 0, 0); this.floats.push({ f, x: this.x + px * this.s, y: this.y - py * this.s, star: NAMES[COLOUR[pieceAt(from, f).slice(5)]] });
      for (const m of marks) { const q = m.piece || pieceAt(from, m.place); if ((q === pieceAt(from, f) || (mine.has(q) && (this.leaves || (q.startsWith('corner') && nameOf(cap(from.pose[q], q)) === 'DLB')))) && !(m.place && over.includes(q))) this.outline(from.pose, view, q, INK[m.colour], alpha * (m.alpha ?? 1), .8); }
      this.g.fillStyle = quiet(); this.g.font = `${.2 * this.s}px system-ui, sans-serif`; this.g.textAlign = 'center'; this.g.fillText(T(NAME[f]), this.x + px * this.s, this.y - py * this.s + 0.86 * this.s);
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
      arrow(g, row(f => { const t = from + 1.75 * f; return [x + R * Math.cos(t), y - R * Math.sin(t)]; }), s * .42);
    }
    g.fillStyle = quiet(); g.font = `${.2 * s}px system-ui, sans-serif`; g.textAlign = 'center'; g.fillText(T('straight on'), x, 2 * r + .29 * s);
  }
  rest() {}
  /** The arrows of a movement grow; they stay until this.arrows is emptied. */
  grow(cube, marks, m, ms) { return this.growing(cube, marks, arrows(m, camera(VIEW.yaw, VIEW.pitch).slice(6)).map(pts => ({ pts, axis: pts.axis })), ms); }
  /** The outlines of this colour flash, softly, until over() says that the sentence is done; then they stand still again. While held() they wait (#202).
   *  The cube is drawn only twice, without these outlines and with them; each frame mixes the two pictures, so that a phone has little to do. */
  async flash(cube, marks, colour, over, held) {
    const run = ++this.run, without = sheet(), whole = sheet(), keep = (c, l) => { this.show(cube, l); c.width = this.el.width; c.height = this.el.height; c.getContext('2d').drawImage(this.el, 0, 0); }; let ms = 0, t = performance.now(), last = null;
    while (!over()) {
      if (this.last !== last) { keep(without, marks.map(m => (m.colour === colour ? { ...m, alpha: 0 } : m))); keep(whole, marks); last = this.last; t = performance.now(); }      // at the start, and when the page has drawn the cube anew: another size, back from the background
      const now = performance.now(); if (!held()) ms += now - t; t = now;
      this.mix(without, whole, .58 + .42 * Math.cos(ms / PACE.flash * 2 * Math.PI)); await this.next(); if (run !== this.run) return false;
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
      f = over(); const t = performance.now(); this.show(cube, marks, { pose: at(f), f, moving, whole, next, faces, more }); await this.next(); if (run !== this.run) return false;
      const took = performance.now() - t, both = Math.min(took, before); before = document.hidden ? 0 : took; if (both > PACE.slowFrame) { this.fine = Math.max(1, Math.min(this.fine, 3) * Math.max(.5, Math.sqrt(PACE.slowFrame / both))); before = 0; }      // a slow phone: coarser pictures while it moves
    }
    this.faces = faces; this.away = more; this.show(next, then); await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate)); return run === this.run;
  }
}
