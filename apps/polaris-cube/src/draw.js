// The puzzle in a canvas of the page while guiding: the live drawing (render.js), outlines that fade and go with their piece, arrows, and beside it one corner as you look straight at it.
// The marks: script.js. The names of the methods are those of the other apps.
import { PACE } from './pace.js';
import { T, cornerName } from './words.js';
import { bodies, flights } from './arrows.js';
import { AXIS, cap, corner, dot, nameOf, on, step as move } from './cube.js';
import { GUIDE } from './guide.js';
import { camera, draw } from './render.js';
import { NAMES } from './say.js';
import { FRONT, FRONT_D, HIDDEN, UNSEEN, called, disc, face, layout, onFace, placed, places, plain, room, word, lookFrom } from './flat.js';
import { carried, pieceAt } from './script.js';
import { arrow, row } from '../../shared/arrow.js';
import { Moving, quiet } from '../../shared/drawing.js';
import { PINK, RIM_WHITE } from '../../shared/marks.js';
import { badge } from '../../shared/signs.js';
import { CLICK_AT } from '../../shared/click.js';

/** The view before it, everywhere else still so: GUIDE.view (yaw -25, pitch 22). To go back to it in Step 3: `drawing.view = null` in app.js extras(). Boaz, 31 December: the new one is good, "but remember also the previous view". */
export const VIEW3 = { ...GUIDE.view, yaw: -10 };      // Step 3: from a little more to the right, so that all three leaves at Right are seen on the puzzle, and the left star still is (measured: tools/polaris-cube/step3_view.cjs, #227)
export const VIEW = GUIDE.view;      // the reader's hold, the one point of view of the guide, the videos and the app (view D, #217): the front looks at the reader; the top and the left side are seen too, and all corners but the one at the bottom back right
const wordOf = s => Math.max(.24 * s, 11.5);      // how large the small words are when half an edge is s: always to be read, also on a small phone
const SEEN = new Set('DRF:F URF:F DLF:F ULF:F DLF:L URF:U ULB:L ULB:U DLB:L URB:U ULF:L ULF:U DRF:D DRF:R'.split(' '));      // the leaf places that we see well enough on the cube, measured with test/leaf_seen.cjs; an arrow goes there, for the others to the floating face
const INK = { orange: PINK, cyan: '#00c8ff' };
const sheet = () => document.createElement('canvas'), ends = f => Math.max(0, Math.min(1, Math.abs(f - .5) * 4 - 1));      // ends: 1 as a movement begins and ends, 0 in the middle
const COLOUR = { U: 'O', D: 'R', F: 'Y', B: 'W', R: 'G', L: 'B' };

export class Drawing extends Moving {
  /** small: only the puzzle, for the lists. closed (a property): it is always in the cube shape, which needs less room */
  constructor(canvas, small = false) { super(canvas, small, PACE.flash); Object.assign(this, { matters: null, close: null, faces: [], fine: 3, mask: sheet(), ring: sheet(), side: sheet() }); }
  stand = places(); out = ''; only = null; page = ''; boxes = () => [];      // where the floating faces are, which of them further out, which there are at all (null: every one), and the buttons over the drawing on this kind of page
  onWay = null;                                                       // {view, s, x, y}: between two views (look)
  sound = null; seen = null;                                          // the click of a turn, given by app.js to the large puzzle only; where the puzzle stood on the page before (look)
  signed = true;                                                      // the small signs on the stars: the reader can turn them off (#272)
  patience = 500;                                                     // the phone took the picture away: so long until it is drawn anew
  /** Also on a screen that isn't open now, in the size it had there: nobody draws it again when that screen comes back (#196). */
  size() {
    const open = this.el.clientWidth, w = this.wide = open || this.wide || 300, h = this.high = open ? this.el.clientHeight || w : this.high || w, k = this.small ? Math.min(2, devicePixelRatio || 1) : Math.min(Math.max(devicePixelRatio || 1, 2), this.moving ? this.fine : 3), W = Math.round(w * k), H = Math.round(h * k);
    if (this.el.width !== W || this.el.height !== H) { this.el.width = W; this.el.height = H; }
    const from = this.onWay?.view || this.view || VIEW; lookFrom(from); this.stand = places(this.out);
    if (this.small && !this.simple) { Object.assign(this, { s: this.closed ? Math.min(W, H) / 3.8 : Math.min(W / 4.6, H / 4.4), x: W / 2, y: H / 2 }); if (this.aside) { const [x, y] = this.arrows[0].axis; this.x -= x * .04 * W; this.y += y * .06 * H; } return; }      // aside: the puzzle makes room for its arrow
    if (this.onWay) { for (const i of 'sxy') this[i] = this.onWay[i]; return; }
    const faces = this.only || HIDDEN, key = [w, h, faces, this.out, this.page, from.yaw, from.pitch].join(); if (this.fitted !== key) { this.fitted = key; this.fit = room(w, h, faces, this.stand, this.small ? { pad: 1 } : { boxes: this.boxes(), size: wordOf, front: this.forward }); }
    for (const i of 'sxy') this[i] = this.fit[i] * W / w;
  }
  /** The first picture of a page: other hidden faces, or other room, and the puzzle has another size. Then it grows or shrinks to it in ms, and the old picture goes softly into the new one (#271). True at the end.
   *  A phone has little to do: only one new picture is drawn, and on the way the two are made larger or smaller. */
  async look(cube, marks, ms) {
    const el = this.el, now = () => ({ s: this.s, x: this.x, y: this.y, w: el.width, h: el.height }), faces = () => [this.only || HIDDEN, this.out, !!this.simple, this.view || VIEW].map(x => JSON.stringify(x)).join(), before = this.seen, old = ms > 0 && before && this.last && el.width ? sheet() : null, was = before?.seat;
    if (old) { old.width = el.width; old.height = el.height; old.getContext('2d').drawImage(el, 0, 0); }
    const run = ++this.run; this.show(cube, marks); const seat = now(), key = faces(); this.seen = { seat, key, view: this.view || VIEW, simple: this.simple };
    if (!old || was.w !== old.width || was.h !== old.height || key === before.key && Math.abs(was.s - seat.s) < .01 * seat.s && Math.hypot(was.x - seat.x, was.y - seat.y) < .02 * seat.s) return true;
    const turns = before.view !== this.seen.view && !before.simple && !this.simple, a = before.view, b = this.seen.view, mid = (p, q, f) => p + (q - p) * f;
    if (turns) {      // another point of view (Step 3): the puzzle really turns there; two pictures of it, one over the other, would be a double one
      for (const over = this.clock(ms); ;) {
        const t = over(), f = t * t * (3 - 2 * t); if (t === 1) break;
        this.onWay = { view: { ...b, yaw: mid(a.yaw, b.yaw, f), pitch: mid(a.pitch, b.pitch, f) }, s: mid(was.s, seat.s, f), x: mid(was.x, seat.x, f), y: mid(was.y, seat.y, f) };
        try { this.show(cube, marks); } finally { this.onWay = null; } await this.next(); if (run !== this.run) return false;
      }
      this.show(cube, marks); return true;
    }
    const fresh = sheet(); fresh.width = el.width; fresh.height = el.height; fresh.getContext('2d').drawImage(el, 0, 0);
    for (const over = this.clock(ms), last = this.last; ;) {
      const t = over(); if (t === 1 || el.width !== seat.w || el.height !== seat.h || this.last !== last) break;      // the phone was turned, or the page has drawn the cube anew: the end of it comes at once
      const f = t * t * (3 - 2 * t), at = { s: was.s + (seat.s - was.s) * f, x: was.x + (seat.x - was.x) * f, y: was.y + (seat.y - was.y) * f }, g = this.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
      for (const [c, o, alpha, how] of [[old, was, 1 - f, 'copy'], [fresh, seat, f, 'lighter']]) { const k = at.s / o.s; g.globalCompositeOperation = how; g.globalAlpha = alpha; g.drawImage(c, at.x - o.x * k, at.y - o.y * k, c.width * k, c.height * k); }
      g.restore(); await this.next(); if (run !== this.run) return false;
    }
    this.show(cube, marks); return true;
  }
  at(p) { const [x, y] = on(this.cam, p); return [this.x + x * this.s, this.y - y * this.s]; }
  /** marks: outlines. turning: {pose, f, ends: marks after it} in the middle of a movement. */
  show(cube, marks = [], turning = null) {
    this.last = [cube, marks, turning]; this.moving = !!turning; this.size(); const view = this.onWay?.view || this.view || VIEW; this.cam = camera(view.yaw, view.pitch); if (this.simple) return this.map(); const pose = turning ? turning.pose : cube.pose, how = { ...view, scale: this.s, x: this.x, y: this.y }, grey = this.matters ? q => !this.matters(q) : undefined;
    if (!draw(this.el, pose, { ...how, grey, pale: this.stays, paint: this.paint, solids: turning ? [] : this.arrows.filter(a => a.axis) })) return;                      // no picture to be had now: what was drawn last stays
    const over = marks.map(m => m.piece).filter(Boolean), all = [...marks].sort((a, b) => (a.colour === 'orange') - (b.colour === 'orange'));
    if (!this.small) this.float(cube, turning, grey, all, over);
    for (const m of all) {      // orange last: a place that is reached shows its piece
      if (!m.colour) continue; const q = m.piece || pieceAt(cube, m.place), gone = m.place && turning && turning.moving.includes(q) && !turning.whole; if (m.place && over.includes(q)) continue;
      this.outline(pose, how, q, INK[m.colour], (m.alpha ?? 1) * (gone ? ends(turning.f) : 1));      // a place that is empty for a moment has no outline
    }
    for (const m of all) if (m.label && !turning) {      // the name of a place, on its corner
      const g = this.g, size = .23 * this.s, [x, y] = this.at(corner(m.place).map(v => v * .66)); g.save(); g.globalAlpha = m.alpha ?? 1; g.font = `700 ${size * 1.15}px ui-monospace, Menlo, 'DejaVu Sans Mono', monospace`; g.textAlign = 'center'; g.textBaseline = 'middle'; const wide = g.measureText(cornerName(m.label)).width + .7 * size;
      g.fillStyle = '#fffffff0'; g.strokeStyle = '#1b1b1b'; g.lineWidth = .02 * this.s; g.beginPath(); g.roundRect(x - wide / 2, y - .75 * size, wide, 1.5 * size, .4 * size); g.fill(); g.stroke(); g.fillStyle = '#1b1b1b'; g.fillText(cornerName(m.label), x, y + .04 * size); g.restore();
    }
    if (this.small) { if (!turning) for (const a of this.arrows) if (!a.axis) arrow(this.g, a.pts.map(p => this.at(p)), this.s * .75); return; }
    this.numbered(pose); if (!turning?.whole) this.front();
    if (this.close && !turning) this.straight(cube);
    if (this.close) { const g = this.g; g.save(); g.globalAlpha = this.near ?? 1;      // a little smaller where there is little height: it stays clear of the cube
      const k = this.s / this.side.s * Math.max(.86, Math.min(1, .86 + .3 * (this.el.height / this.s - 4.5))); g.drawImage(this.side, 0, this.el.height - this.side.height * k, this.side.width * k, this.side.height * k); g.restore(); }
    if (!turning) for (const a of this.arrows) if (!a.axis) arrow(this.g, a.pts.map(p => this.at(p)), this.s * (a.small ? .42 : .62), a);
    this.signs(pose, marks);      // over the arrows
  }
  get words() { const k = this.el.width / (this.el.clientWidth || this.wide || this.el.width); return wordOf(this.s / k) * k; }
  /** The word "front" beside the front side: every name of a move counts from this one (#217). The arrow of the lower right corner stands there: then the word is below it, or it waits. */
  get forward() { return this.out.includes('D') ? FRONT_D : FRONT; }
  front() { if (!this.out.includes('D') && this.arrows.some(a => a.axis && nameOf(a.axis) === 'DRF')) return; const [x, y] = this.forward; word(this.g, T('front'), this.x + x * this.s, this.y - y * this.s, { colour: quiet(), size: this.words * 1.1, bold: 700 }); }
  /** The small signs on the stars that we see: they go with their stars. */
  signs(pose, marks) { if (this.signed) for (const m of marks) if (m.badge) { const v = on(pose[m.star], AXIS[m.star.slice(5)]), f = Math.min(1, (dot(v, this.cam.slice(6)) - .15) * 8); if (f > 0) badge(this.g, this.at(v.map(x => x * 1.04)), m.badge, .19 * this.s, f * (m.alpha ?? 1)); } }
  /** The numbers of the corners in Step 1: they go with their pieces. this.numbers: {piece: number}. */
  numbered(pose) {
    for (const [q, n] of Object.entries(this.numbers || {})) { const v = on(pose[q], GUIDE.pieces[q].middle), l = Math.hypot(...v), out = v.map(x => x / l * 1.7); if (dot(out, this.cam.slice(6)) > -1) disc(this.g, this.at(out), n, Math.max(.19 * this.s, .72 * this.words)); }
  }
  /** The hidden faces, flat, each near its own side, as in the guide, behind the puzzle and its arrow. They go as a movement begins and come with their new colours as it ends; in a row of moves only after the last one. */
  float(cube, turning, grey, marks, over) {
    const come = turning?.f > .5, faces = come ? turning.faces || this.faces : this.faces, alpha = this.inSight ? (turning ? Math.max(.4, ends(turning.f)) : 1) : turning ? (come ? !turning.more : !this.away) * ends(turning.f) : +!this.away; if (!faces.length || !alpha) return;      // inSight: they stay during a sequence, only paler, because the piece in question is on one of them
    const g = this.g, s = this.s, at = p => this.at(p), lay = layout(come ? turning.next : cube), c = this.apart ||= sheet(), G = c.getContext('2d'), l = marks.filter(m => m.colour).map(m => [m.piece ? lay.of[m.piece] : m.place, INK[m.colour], m.alpha, m.place && over.includes(lay.at[m.place])]).filter(m => !m[3]); this.floats = [];
    if (c.width !== this.el.width || c.height !== this.el.height) { c.width = this.el.width; c.height = this.el.height; } else G.clearRect(0, 0, c.width, c.height);
    for (const f of faces) {
      face(G, at, lay, f, { place: this.stand[f], s, grey, pale: this.stays, marks: l }); called(G, at, f, T, { place: this.stand[f], s, colour: quiet(), size: this.words }); const [x, y] = at(this.stand[f].at); this.floats.push({ f, x, y, star: NAMES[lay.see[f]] }); if (this.signed) for (const m of this.last[1]) if (m.badge && pieceAt(come ? turning.next : cube, f) === m.star) badge(G, [x, y], m.badge, .19 * s, m.alpha);
      for (const [q, n] of Object.entries(this.numbers || {})) if (lay.of[q].includes(f)) disc(G, at(onFace(corner(lay.of[q]), f, .64, this.stand[f])), n, Math.max(.17 * s, .66 * this.words) * (f === 'B' ? .9 : 1));
    }
    g.save(); g.globalCompositeOperation = 'destination-over'; g.globalAlpha = alpha; g.drawImage(c, 0, 0); g.restore();
  }
  /** The simple 2x2 cube of Step 1 instead of the puzzle: this.simple = {cube, numbers: {place: number} or null: all in colour}. */
  map() {
    const g = this.g, s = this.s, { cube, numbers } = this.simple, at = p => this.at(p), lay = layout(cube), only = numbers && Object.keys(numbers);
    g.clearRect(0, 0, this.el.width, this.el.height); for (const f of 'UFL') plain(g, at, lay, f, { only });
    for (const f of HIDDEN) { plain(g, at, lay, f, { place: this.stand[f], only }); if (!this.small) called(g, at, f, T, { place: this.stand[f], s, colour: quiet(), size: this.words }); }
    if (!this.small) this.front(); const r = this.small ? .36 * s : Math.max(.2 * s, .72 * this.words);
    for (const [c, n] of Object.entries(numbers || {})) { const v = corner(c); if (c !== UNSEEN) disc(g, at(v), n, r); if (!this.small) for (const f of HIDDEN) if (c.includes(f)) disc(g, at(onFace(v, f, .5, this.stand[f])), n, r); }
  }
  /** Round the outer faces of a piece that look our way; the piece alone, so that no tip of a star before it makes a dent. */
  outline(pose, how, piece, ink, alpha, wide = 1) {
    if (!alpha || (!piece.startsWith('star') && nameOf(cap(pose[piece], piece)) === UNSEEN) || (piece.startsWith('star') && !how.mirror && dot(on(pose[piece], AXIS[piece.slice(5)]), this.cam.slice(6)) <= 0)) return; const { width: w, height: h } = this.el, { mask, ring } = this; for (const c of [mask, ring]) if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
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
  /** The arrows from star to star or from leaf to leaf: what the moves will do (arrows.js, flights). A leaf is named by its piece: the arrow goes to the one that is in its place now. */
  flown(list, cube) {
    if (!list) return []; const cam = this.eye(), at = p => {
      if (p.length === 1) return HIDDEN.includes(p) ? this.stand[p].at : AXIS[p].map(v => v * 1.1);
      const place = layout(cube).of[p]; return SEEN.has(place) || this.view && place === 'URF:R' ? on(cube.pose[p], GUIDE.pieces[p].middle).map(x => x * 1.06) : placed(place, this.stand); };
    return flights(list.map(([a, b, along]) => [at(a), at(b), along]), cam, list[0]?.[0].length > 1 ? .13 : undefined).map((a, i) => ({ ...a, small: list[i][0].length > 1 }));
  }
  fly(cube, marks, list, ms) { return this.growing(cube, marks, this.flown(list, cube), ms); }
  /** The arrows of a movement grow; they stay until this.arrows is emptied. */
  /** From where we look now: this.view, or the one of all pages. */
  eye() { const v = this.view || VIEW; return camera(v.yaw, v.pitch); }
  grow(cube, marks, m, ms) { return this.growing(cube, marks, bodies(m, this.eye().slice(6)), ms); }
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
    const run = ++this.run, { at, next, moving } = move(cube, m), then = carried(marks, m), whole = m.kind === 'hold' || m.kind === 'cube', ms = PACE[whole ? 'wholeTurn' : m.kind === 'all' ? 'openTurn' : 'turn'], over = this.clock(ms); let before = 0, sound = whole ? null : this.sound;      // sound: the click of a turn (#274), not for the whole puzzle
    sound?.slide(ms / this.rate);
    for (let f = 0; f < 1;) {
      f = over(); const t = performance.now(); this.show(cube, marks, { pose: at(f), f, moving, whole, next, faces, more }); await this.next(); if (run !== this.run) { sound?.stop(); return false; }
      if (sound && f >= CLICK_AT) { sound.click(this.rate >= PACE.fast); sound = null; }      // it looks closed before f is 1
      const took = performance.now() - t, both = Math.min(took, before); before = document.hidden ? 0 : took; if (both > PACE.slowFrame) { this.fine = Math.max(1, Math.min(this.fine, 3) * Math.max(.5, Math.sqrt(PACE.slowFrame / both))); before = 0; }      // a slow phone: coarser pictures while it moves
    }
    this.faces = faces; this.away = more; this.show(next, then); await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate)); return run === this.run;
  }
}
