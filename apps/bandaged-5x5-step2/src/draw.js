// Draws the cube as the guide does: from the front and right, the hidden faces floating next to it, and the guide's outlines.
import { PACE } from './pace.js';
import { arrows, grown, turnsOver } from './arrows.js';
import { CELLS, PLACE, SPIN, beside, moved, pieceOf, spec } from './cube.js';
import { isPale } from './guide5.js';
import { pale6 } from './guide6.js';
import { plain } from './plain.js';
import { C30, floating, scene, solid } from './render.js';
import { show } from './words.js';
import { place } from './view.js';
import { ridden } from './signs.js';
import { badge } from '../../shared/signs.js';
import { CLICK_AT } from '../../shared/click.js';
import { arrow } from '../../shared/arrow.js';
import { solid as body } from '../../shared/solid.js';
import { Moving, inside, keepDrawn, kept } from '../../shared/drawing.js';

export const HEX = { Y: '#f2d21b', W: '#f4f4f0', B: '#2f7fd0', G: '#2fa35f', R: '#d8312c', O: '#f08236' };
const FLOAT = { L: [-4.6, 0, 0], B: [0, 0, -4.6], D: [0, -4.6, 0] };     // the hidden faces float this far out
const AX = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
const add = (a, b, k = 1) => a.map((v, i) => v + b[i] * k);
/** The squares that the outline of a mark goes round, in pairs: the tile (or one square: a centre piece), and the other squares of its piece. only: not those. */
const outlined = ({ place, colour, only }) => { const [a, b = a] = place.split(' '); return [[a, b], ...(colour !== 'red' && !only ? pieceOf(a).filter(x => x !== a).map(x => [x, x]) : [])]; };

/** One face, seen straight: row 1 at the top. Around it the colours of the four faces next to it: their middle squares. The tiles that touch it can have any colours (#64). */
export function flat(canvas, cube, f) {
  const w = canvas.clientWidth || kept(canvas)?.w || 150, r = window.devicePixelRatio || 1, g = canvas.getContext('2d'), long = cube.long(), at = id => [+id[2], +id[1]]; canvas.width = canvas.height = Math.round(w * r); keepDrawn(canvas, { w, again: () => flat(canvas, cube, f) });
  const u = canvas.width / 7, box = (x, y, X, Y, colour) => { g.fillStyle = '#1f1f1c'; g.fillRect(x * u, y * u, (X - x) * u, (Y - y) * u); g.fillStyle = colour; const e = u * .05; g.fillRect(x * u + e, y * u + e, (X - x) * u - 2 * e, (Y - y) * u - 2 * e); };
  for (const id of CELLS) if (id[0] === f && !(long[id]?.[0] === f && long[id] < id)) { const [x, y] = at(id), [X, Y] = at(long[id]?.[0] === f ? long[id] : id); box(x, y, X + 1, Y + 1, HEX[cube.colours[id]]); }
  for (const [side, x, y, X, Y] of [['top', 1, .35, 6, .75], ['bottom', 1, 6.25, 6, 6.65], ['left', .35, 1, .75, 6], ['right', 6.25, 1, 6.65, 6]]) box(x, y, X, Y, HEX[cube.colours[beside(f, side)[0][0] + '33']]);
}
export class Drawing extends Moving {
  /** small: only the cube, without the hidden faces */
  constructor(canvas, small = false) { super(canvas, small, PACE.flashNamed); this.pale = null; this.stays = null; }      // stays(square): it doesn't go with the move (the list of moves); pale: guide5.js, guide6.js
  room = 1;                                                           // a small picture: so much larger than the puzzle, for arrows that stand out from it (the list of moves)
  /** The guiding (view.js, #258): the picture fills its room, and only these hidden faces are drawn. free(): the boxes of the buttons on it. null: all faces, in the shape of the picture. */
  faces = null; free = () => [];
  signs = []; signed = true; sound = null;                            // the signs on the pieces (signs.js, #266), and whether the reader wants them (#272); sound: only the big cube of the guiding has one (app.js, #274)
  /** Other faces from now on, or another room for the cube: the cube grows or shrinks to its new size, those faces go and these come, softly (#271); drawn at once if nothing changes, or without ms. True at the end.
   *  A phone must not draw the whole cube anew sixty times a second: it is drawn once, in its larger size, and these pictures are then only made smaller and paler. */
  async look(faces, cube, marks, ms) {
    const old = this.faces, there = () => { this.show(cube, marks); return true; };
    const was = old !== null && this.seat && { ...this.seat }, run = ++this.run; this.faces = faces; if (!was || !ms) return there(); this.size(); if (old === faces && was.s === this.seat.s && was.ox === this.seat.ox && was.oy === this.seat.oy) return there();
    const film = this.film(old, was, cube, marks); if (!film) return there();
    for (const over = this.clock(ms); ;) { const f = over(); if (f === 1) break; film(f * f * (3 - 2 * f)); await this.next(); if (run !== this.run) return false; }
    this.show(cube, marks); return true;
  }
  /** The pictures on the way from the faces `old`, with the cube at `was`, to those of now: f => draws it, 0 to 1. */
  film(old, was, cube, marks) {
    const S = scene(); if (!S) return null; this.size(); this.last = [cube, marks];
    const { el, g, seat, faces } = this, { width: w, height: h } = el, d = window.devicePixelRatio || 1, px = o => ({ s: o.s * d, ox: o.ox * d, oy: o.oy * d }), from = px(was), to = px(seat), large = from.s > to.s ? from : to, { tiles, M } = this.seen(cube, marks);
    const only = (a, b) => [...a].filter(f => !b.includes(f)).join(''), stay = [...old].filter(f => faces.includes(f)).join('');
    const shots = [[only(old, faces), from, f => 1 - f], [only(faces, old), to, f => f], [stay, large, () => 1], [null, large, () => 1]].filter(([l]) => l !== '').map(([l, at, alpha], i) => {
      const c = (this.shots ||= [])[i] ||= document.createElement('canvas'); c.width = w; c.height = h; S.start(w, h, at.s, at.ox, at.oy); if (l) floating(S, tiles, M, l); else solid(S, tiles, cube.tiles, M); c.getContext('2d').drawImage(S.el, 0, 0, w, h, 0, 0, w, h); return { c, at, alpha };
    });
    return f => {
      if (el.width !== w || el.height !== h) return;                  // the phone was turned: the end of it comes at once
      for (const k of ['s', 'ox', 'oy']) this[k] = from[k] + (to[k] - from[k]) * f; g.clearRect(0, 0, w, h);
      for (const { c, at, alpha } of shots) { const k = this.s / at.s; g.globalAlpha = alpha(f); g.drawImage(c, this.ox - at.ox * k, this.oy - at.oy * k, w * k, h * k); }
      this.badges(stay); for (const [l, a] of [[old, 1 - f], [faces, f]]) this.words(l, a, l === old ? faces : old); g.globalAlpha = 1;
    };
  }
  again() { this.behind = null; super.again(); }                      // the phone may have emptied the kept floating faces too
  next() { return new Promise(r => setTimeout(r, 30)); }

  size() {
    const w = this.wide = this.el.clientWidth || this.wide || 360, r = window.devicePixelRatio || 1, h = this.faces === null ? w * (this.small ? 1.12 : 1.02) : this.high = this.el.clientHeight || this.high || 365;
    if (this.el.width !== Math.round(w * r) || this.el.height !== Math.round(h * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    if (this.faces !== null) {
      const key = [w, h, this.faces, document.documentElement.dir].join(); if (this.sat !== key) { this.sat = key; const one = place(w, h, this.faces, this.free()); this.seat = { ...one, s: one.s * .6 }; }      // (place() counts in cubies of the big 3x3)
      const { seat } = this; this.s = seat.s * r; this.ox = seat.ox * r; this.oy = seat.oy * r; return;
    }
    this.s = this.el.width / (this.small ? 9.1 * this.room : 17.4); this.ox = this.el.width / 2; this.oy = this.el.height * (this.small ? .5 : .445);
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
      if (inside(q, P)) return id;
    }
    return null;
  }
  /** The tiles with their colours, and the outlines with their tiles. */
  seen(cube, marks) {
    const long = cube.long(), six = this.pale === 'side' || this.pale === 'white', isGrey = id => this.stays ? this.stays(id) : (six ? pale6(cube, id, this.pale, long) : isPale(cube, id, this.pale, long));
    const tiles = CELLS.filter(id => !(long[id] && long[id] < id)).map(id => [id, long[id] || id, cube.colours[id] + (isGrey(id) && (!long[id] || isGrey(long[id])) ? 'pale' : '')]), M = marks.map(m => ({ ...m, tiles: outlined(m) }));
    return { tiles, M };
  }
  /** marks: [{place: 'F14 F24', colour: 'orange'}]; turning: {axis, layers, angle} while a move goes on: the outlines turn with their layer (still: a place that its layer doesn't take along, #75) */
  show(cube, marks = [], turning) {
    this.last = [cube, marks, turning]; this.size();
    const g = this.g, { width: w, height: h } = this.el, S = scene(), faces = this.faces ?? 'LBD', { tiles, M } = this.seen(cube, marks);
    const start = () => S.start(w, h, this.s, this.ox, this.oy), put = (from, on = g) => { on.clearRect(0, 0, w, h); on.drawImage(from, 0, 0, w, h, 0, 0, w, h); };
    if (!S) { g.clearRect(0, 0, w, h); plain(this, tiles, M, turning, faces); }
    else if (this.small) { start(); solid(S, tiles, cube.tiles, M, turning); put(S.el); }
    else if (turning) {                                             // the floating faces wait until the turn is over: their picture is made once
      const key = JSON.stringify([w, h, tiles, M, faces, this.s, this.ox, this.oy]), b = this.back = this.back || document.createElement('canvas');
      if (this.behind !== key) { this.behind = key; b.width = w; b.height = h; start(); floating(S, tiles, M, faces); const on = b.getContext('2d'); on.globalAlpha = .3; put(S.el, on); }
      start(); solid(S, tiles, cube.tiles, M, turning); put(b); g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h);
    } else { start(); floating(S, tiles, M, faces); solid(S, tiles, cube.tiles, M); put(S.el); }
    if (!turning) for (const a of this.arrows) if (a.axis) body(g, p => this.at(p), a); else arrow(g, a.pts.map(p => this.at(p)), 1.6 * this.s, a);
    if (!turning) for (const a of this.arrows) if (grown(a)) turnsOver(g, this.at(a.over), 1.6 * this.s);
    this.badges(faces, turning); if (this.small) return;
    this.words(faces);
  }
  /** The signs: on the cube, and on the hidden faces that are drawn; while a layer turns only those on the cube, each where its piece is now. */
  badges(faces, turning) {
    if (!this.signed) return; const { g } = this;
    for (const { ids, kind } of this.signs) {
      const f = ids[0][0], float = FLOAT[f], at = ids.reduce((s, id) => add(s, PLACE[id], 1 / ids.length), [0, 0, 0]).map((v, i) => v + SPIN[ids[0]][i] * .5), r = this.s * .25;
      if (turning) { const { p, alpha } = this.riding(ids[0], at, turning); if (alpha) badge(g, this.at(p), kind, r, alpha); } else if (!float || faces.includes(f)) badge(g, this.at(float ? add(at, float) : at), kind, r);
    }
  }
  /** A sign while its layer turns (#276): where its piece is now, and how much of it is seen: less the more its square looks away, nothing behind the cube. (As in the Bandaged 3x3 app.) */
  riding(id, at, { axis, layers, angle }) {
    const on = layers.includes(PLACE[id][axis]), [a, b] = [(axis + 1) % 3, (axis + 2) % 3], turn = ([...v], by) => { const c = Math.cos(by), s = Math.sin(by), x = v[a], y = v[b]; v[a] = x * c - y * s; v[b] = x * s + y * c; return v; };
    const n = on ? turn(SPIN[id], angle) : SPIN[id], p = on ? turn(at, angle) : at, looks = (n[0] + n[1] + n[2]) / Math.sqrt(3); if (looks <= 0) return { p, alpha: 0 };
    const inside = q => q.every(v => Math.abs(v) < 2.47), among = q => layers.includes(Math.max(-2, Math.min(2, Math.round(q[axis]))));
    for (let t = .1; t < 5; t += .1) { const q = p.map(v => v + t), r = turn(q, -angle); if (inside(q) && !among(q) || inside(r) && among(r)) return { p, alpha: 0 }; }
    return { p, alpha: Math.min(1, looks * 4) };
  }

  /** The words beside the faces that are drawn; "front" and "right" only where all stand round the cube. alpha: how much of them is seen; other: on the way to or from these faces, a word that is there too is there all the time. */
  words(faces, alpha = 1, other = null) {
    const named = { left: 'L', back: 'B', bottom: 'D' }, has = (l, t) => (named[t] ? l.includes(named[t]) : l === 'LBD');
    for (const [both, a] of other === null ? [[false, alpha]] : [[false, alpha], [true, alpha < .5 ? 0 : 1]]) { if (!a) continue; this.g.globalAlpha = a; this.names([['left', [-7.1, 3.1, -.6]], ['back', [-.6, 3.1, -7.1]], ['front', [-3.7, -4.2, 2.5]], ['right', [2.5, -4.2, -3.7]], ['bottom', [4.58, -7.1, .92]]].filter(([t]) => has(faces, t) && (other === null || has(other, t) === both)).map(([t, p]) => [show(t), p]), Math.min(.62 * this.s, 15 * (window.devicePixelRatio || 1))); }
    this.g.globalAlpha = 1;
  }

  /** Arrows (the kinds in arrows.js) grow on the cube; they stay until this.arrows is emptied. */
  grow(cube, marks, list, ms) { return this.growing(cube, marks, arrows(list), ms); }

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
      await this.next();
      if (run !== this.run) return false;
    }
    return true;
  }

  /** One soft flash after the other, while a sentence names these outlines (#202): the flash of the other apps. */
  glow(...what) { return super.flash(...what); }

  /** Plays moves one after the other from `cube`; the marks go with their tiles. Resolves true when it reached the end. */
  async play(cube, moves, marks = []) {
    const run = ++this.run;
    let c = cube.copy();
    for (const m of moves) {
      const [axis, layers, k] = spec(m), angle = (k === 3 ? -1 : k) * Math.PI / 2, ms = k === 2 ? PACE.halfTurn : PACE.turn, over = this.clock(ms);
      let sound = 'xyz'.includes(m[0]) ? null : this.sound; sound?.slide(ms / this.rate);      // a click for each turn of a layer, none when the whole cube is turned (#274)
      while (true) {
        const f = over();
        if (run !== this.run) { sound?.stop(); return false; }
        if (sound && f >= CLICK_AT) { sound.click(this.rate >= PACE.fast); sound = null; }      // the layer looks closed before f is 1
        this.show(c, marks, { axis, layers, angle: angle * (f * f * (3 - 2 * f)) });
        if (f === 1) break;
        await new Promise(r => setTimeout(r, 16));
      }
      c = c.copy().turn(m); this.signs = ridden(this.signs, m); marks = marks.map(x => (x.still ? x : { ...x, place: moved(x.place, m) }));
      this.show(c, marks);
      await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate));
      if (run !== this.run) return false;
    }
    return true;
  }
}
