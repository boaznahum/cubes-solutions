// Shows the cube in a canvas of the page: the realistic cube (render.js), the hidden faces floating next to it, outlines that fade, flash and
// turn with their piece. marks: [{at: 'UF', colour: 'orange'}]: the outline of the pair or the corner at this place; {ids}: only of these squares, for a single piece; pink ones go where their squares go.
// From the 3x3 app's draw.js; where things are in the picture: spot.js.
import { badge } from '../../shared/signs.js';
import { hidden, ridden } from './signs.js';
import { PACE } from './pace.js';
import { T } from './text.js';
import { drawn, grown, turnsOver } from './arrows.js';
import { CELLS, MIDDLE, PIECES, PLACE, SPIN, carry, quarters, spec } from './cube.js';
import { PLACE_OF, SPOT, STEP, layerOf, movedTo, squares } from './spot.js';
import { C30, OUT, floating, outlines, scene, solid } from './render.js';
import { arrow } from '../../shared/arrow.js';
import { solid as body } from '../../shared/solid.js';
import { place } from './view.js';
import { CLICK_AT } from '../../shared/click.js';
import { Moving, inside } from '../../shared/drawing.js';

const goes = (m, move) => m.colour === 'orange' || 'xyz'.includes(move[0]) || m.rides && move[0] === 'U' || m.sets || m.trip && (m.away ? m.away === move[0] : m.at.includes(move[0]));
/** The outlines after a move: orange goes with its piece; cyan is a place, and goes only with the whole cube, or if it `rides` also with the top. One that makes a `trip` goes with
 *  the turn that takes its place away, stands still while other layers turn, and comes back with the next turn of that face (home, away: from where, with which face). One that `sets` goes with every turn: the turns that only bring pieces to their places for a case. */
export const carried = (marks, move) => marks.map(m => {
  if (!goes(m, move)) return m;
  if (m.ids) return { ...m, ids: m.ids.map(id => carry(move)[id]) };
  const at = movedTo(m.at, move);
  if (!m.trip || 'xyz'.includes(move[0])) return { ...m, at };
  return m.away ? { ...m, at: m.home, home: null, away: null } : { ...m, at, home: m.at, away: move[0] };
});

export class Drawing extends Moving {
  sound = null;                                                       // only the big cube of the guiding has one (app.js)
  /** small: only the cube, without the hidden faces (the pictures in the list) */
  constructor(canvas, small = false) { super(canvas, small, PACE.flash); this.matters = null; this.stays = null; }
  room = 1;                                                           // a small picture: so much larger than the cube, for an arrow that stands out from it (the list of moves)
  /** The guiding (view.js, #258): the picture fills its room, and only these hidden faces are drawn. free(): the boxes of the buttons on it. null: all faces, in the shape of the picture. */
  faces = null; free = () => [];
  signs = []; signed = true;                                          // the signs on the pieces (signs.js, #266), and whether the reader wants them (#272)
  /** Other faces from now on: the cube grows or shrinks to its new size, those faces go and these come, softly. True at the end.
   *  A phone must not draw the whole cube anew sixty times a second: it is drawn once, in its larger size, and these pictures are then only made smaller and paler (#258). */
  async look(faces, cube, marks, ms) {
    const old = this.faces; if (old === faces) return true;
    const was = old !== null && this.seat && { ...this.seat }, run = ++this.run; this.faces = faces; if (!was || !ms) return true;
    const film = this.film(old, was, cube, marks); if (!film) return true;
    for (const over = this.clock(ms); ;) { const f = over(); if (f === 1) break; film(f * f * (3 - 2 * f)); await this.next(); if (run !== this.run) return false; }
    this.show(cube, marks); return true;
  }
  /** The pictures on the way from the faces `old`, with the cube at `was`, to those of now: f => draws it, 0 to 1. */
  film(old, was, cube, marks) {
    const S = scene(); if (!S) return null; this.size(); this.last = [cube, marks];
    const { el, g, seat, faces } = this, { width: w, height: h } = el, r = window.devicePixelRatio || 1, px = o => ({ s: o.s * r, ox: o.ox * r, oy: o.oy * r }), from = px(was), to = px(seat), large = from.s > to.s ? from : to, { shown, M } = this.seen(cube, marks);
    const only = (a, b) => [...a].filter(f => !b.includes(f)).join(''), stay = [...old].filter(f => faces.includes(f)).join('');
    const shots = [[only(old, faces), from, f => 1 - f], [only(faces, old), to, f => f], [stay, large, () => 1], [null, large, () => 1]].filter(([l]) => l !== '').map(([l, at, alpha], i) => {
      const c = (this.shots ||= [])[i] ||= document.createElement('canvas'); c.width = w; c.height = h; S.start(w, h, at.s, at.ox, at.oy); if (l) { floating(S, shown, l); outlines(S, M, l); } else solid(S, shown, M); c.getContext('2d').drawImage(S.el, 0, 0, w, h, 0, 0, w, h); return { c, at, alpha };
    });
    return f => {
      if (el.width !== w || el.height !== h) return;                  // the phone was turned: the end of it comes at once
      for (const k of ['s', 'ox', 'oy']) this[k] = from[k] + (to[k] - from[k]) * f; g.clearRect(0, 0, w, h);
      for (const { c, at, alpha } of shots) { const k = this.s / at.s; g.globalAlpha = alpha(f); g.drawImage(c, this.ox - at.ox * k, this.oy - at.oy * k, w * k, h * k); }
      this.badges(); for (const [l, a] of [[old, 1 - f], [faces, f]]) this.words(l, a, l === old ? faces : old); g.globalAlpha = 1;
    };
  }
  again() { if (this.kept) this.kept.key = null; super.again(); }      // the phone may have emptied what is kept too
  size() {
    const w = this.wide = this.el.clientWidth || this.wide || 360, r = window.devicePixelRatio || 1, h = this.faces === null ? w * (this.small ? 1.12 : 1.02) : this.high = this.el.clientHeight || this.high || 365;
    if (this.el.width !== Math.round(w * r) || this.el.height !== Math.round(h * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    if (this.faces !== null) {
      const key = [w, h, this.faces, document.documentElement.dir].join(); if (this.sat !== key) { this.sat = key; this.seat = place(w, h, this.faces, this.free()); }
      const { seat } = this; this.s = seat.s * r; this.ox = seat.ox * r; this.oy = seat.oy * r; return;
    }
    this.s = this.el.width / (this.small ? 5.5 * this.room : 10.44); this.ox = this.el.width / 2; this.oy = this.el.height * (this.small ? .5 : .445);
  }
  at([x, y, z]) { return [this.ox + (x - z) * C30 * this.s, this.oy + ((x + z) / 2 - y) * this.s]; }

  /** The square under a tap (x, y in the canvas's own CSS pixels), or null. The cube itself is in front of the floating faces. */
  squareAt(x, y) {
    const k = this.el.width / this.el.clientWidth, P = [x * k, y * k];
    for (const float of [false, true]) for (const id of CELLS) {
      const n = SPIN[id], back = n.some(v => v < 0);
      if (back !== float || float && this.small) continue;
      const mid = SPOT[id].map((v, i) => (n[i] ? n[i] * (float ? 1.5 + OUT : 1.5) : v)), [i, j] = [0, 1, 2].filter(a => !n[a]);
      const q = [[-STEP, -STEP], [STEP, -STEP], [STEP, STEP], [-STEP, STEP]].map(([a, b]) => { const c = [...mid]; c[i] += a; c[j] += b; return this.at(c); });
      if (inside(q, P)) return id;
    }
    return null;
  }

  /** What the squares show, and the outlines in the order in which they are drawn. */
  seen(cube, marks) {
    const grey = {};
    if (this.matters) for (const p of [...PIECES, ...Object.values(MIDDLE).flat().map(id => [id])]) { const name = p.map(id => cube.colours[id]).sort().join(''); for (const id of p) grey[id] = !this.matters(name, cube.colours[id], id); }      // every single piece, a centre piece too
    const shown = id => (grey[id] || this.stays?.(id) ? 'grey' : cube.colours[id]);
    const M = marks.filter(m => m.colour !== 'cyan' || !marks.some(o => o.colour === 'orange' && o.at && o.at === m.at)).sort((a, b) => (a.colour === 'orange') - (b.colour === 'orange')).map(m => ({ ...m, ids: m.ids || squares(m.at) }));      // the orange one on top
    return { shown, M };
  }

  /** this.stays(square): grey too, also a centre (the list of moves). this.matters(piece, colour, square) = false: that square is drawn grey. A piece keeps its colour or its grey when it moves. */
  show(cube, marks = [], turning) {
    this.last = [cube, marks, turning];
    const S = scene(); if (!S) return;                                // no picture to be had now: what was drawn last stays
    this.size();
    const { width: w, height: h } = this.el, g = this.g;
    const { shown, M } = this.seen(cube, marks);
    const layer = draw => { S.start(w, h, this.s, this.ox, this.oy); draw(); g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h); };
    g.clearRect(0, 0, w, h);
    const faces = this.faces ?? 'LBD';
    if (!this.small && faces) {                                    // the floating faces are drawn once and kept, only their outlines come anew; while a layer turns they wait, pale and without outlines
      const key = [w, h, this.s, this.ox, this.oy, faces, ...CELLS.map(shown)].join();
      if (this.kept?.key !== key) { const el = this.kept?.el || document.createElement('canvas'); el.width = w; el.height = h; S.start(w, h, this.s, this.ox, this.oy); floating(S, shown, faces); el.getContext('2d').drawImage(S.el, 0, 0, w, h, 0, 0, w, h); this.kept = { key: S.g.isContextLost() ? null : key, el }; }
      g.globalAlpha = turning ? .3 : 1; g.drawImage(this.kept.el, 0, 0); g.globalAlpha = 1;
      if (!turning && M.length) layer(() => outlines(S, M, faces));
    }
    layer(() => solid(S, shown, M, turning));
    this.badges(turning);
    if (!turning) for (const a of this.arrows) if (a.axis) body(g, p => this.at(p), a); else arrow(g, a.pts.map(p => this.at(p)), this.s * .85, a);
    if (!turning) for (const a of this.arrows) if (grown(a)) turnsOver(g, this.at(a.over), this.s);
    if (!this.small) this.words(faces);
  }
  /** The signs, also while a layer turns (#276): where each square is then, and how much of it is seen. */
  badges(turning) {
    if (this.signed) for (const { ids, kind } of this.signs) { const { p, alpha } = this.riding(ids, turning); if (alpha > 0) badge(this.g, this.at(p), kind, this.s * .13, alpha); }
  }
  /** Where the sign of these squares stands, and how much of it is seen: less the more it looks away, nothing behind another part of the cube. */
  riding(ids, t) {
    const id = ids[0], at = SPOT[id].map((_, i) => (SPIN[id][i] ? SPIN[id][i] * 1.5 : ids.reduce((s, x) => s + SPOT[x][i], 0) / ids.length)); if (!t) return { p: at, alpha: hidden(id) ? 0 : 1 };
    const { axis, layers, angle } = t, [a, b] = [(axis + 1) % 3, (axis + 2) % 3], turn = ([...v], by) => { const c = Math.cos(by), s = Math.sin(by), x = v[a], y = v[b]; v[a] = x * c - y * s; v[b] = x * s + y * c; return v; };
    const on = layers.includes(PLACE[id][axis]), n = on ? turn(SPIN[id], angle) : SPIN[id], p = on ? turn(at, angle) : at, looks = (n[0] + n[1] + n[2]) / Math.sqrt(3); if (looks <= 0) return { p, alpha: 0 };
    const within = q => q.every(v => Math.abs(v) < 1.47), among = q => layers.includes(layerOf(q[axis]));      // is something of the cube in front of it?
    for (let k = .07; k < 3; k += .07) { const q = p.map(v => v + k), r = turn(q, -angle); if (within(q) && !among(q) || within(r) && among(r)) return { p, alpha: 0 }; }
    return { p, alpha: Math.min(1, looks * 4) };
  }
  /** The words beside the faces that are drawn; "front" and "right" only where all stand round the cube. alpha: how much of them is seen; other: on the way to or from these faces, a word that is there too is there all the time. */
  words(faces, alpha = 1, other = null) {
    const named = { left: 'L', back: 'B', bottom: 'D' }, has = (l, t) => (named[t] ? l.includes(named[t]) : l === 'LBD');
    for (const [both, a] of other === null ? [[false, alpha]] : [[false, alpha], [true, alpha < .5 ? 0 : 1]]) { if (!a) continue; this.g.globalAlpha = a; this.names([['left', [-1.5 - OUT, 1.86, -.36]], ['back', [-.36, 1.86, -1.5 - OUT]], ['front', [-2.2, -2.52, 1.5]], ['right', [1.5, -2.52, -2.2]], ['bottom', [2.75, -1.5 - OUT, .55]]].filter(([t]) => has(faces, t) && (other === null || has(other, t) === both)).map(([t, p]) => [T(t), p]), Math.min(.37 * this.s, 15 * (window.devicePixelRatio || 1))); }
    this.g.globalAlpha = 1;
  }

  /** Arrows that say what the algorithm will do (the kinds in arrows.js) grow on the cube; they stay until this.arrows is emptied. */
  grow(cube, marks, list, ms) { return this.growing(cube, marks, drawn(list), ms); }

  /** Plays moves one after the other from `cube`; the outlines go as in carried(); one that stays stands still while its layer turns. Resolves true when it reached the end. */
  async play(cube, moves, marks = [], speed = 1) {
    const run = ++this.run;
    let c = cube.copy();
    for (const m of moves) {
      const [axis, layers, k] = spec(m), angle = quarters(m) * Math.PI / 2, ms = (k === 2 ? PACE.halfTurn : PACE.turn) / speed, over = this.clock(ms);
      let sound = 'xyz'.includes(m[0]) ? null : this.sound;                // a click for each turn of a layer, none when the whole cube is turned (#274)
      sound?.slide(ms / this.rate);
      const signs = ridden(this.signs, m); if (!signs.length) this.signs = signs;      // an inner layer: the pairs come apart, so the signs go at once
      while (true) {
        const f = over();
        if (run !== this.run) { sound?.stop(); return false; }
        if (sound && f >= CLICK_AT) { sound.click(this.rate >= PACE.fast); sound = null; }      // the layer looks closed before f is 1
        this.show(c, marks.map(x => (goes(x, m) ? x : { ...x, still: true })), { axis, layers, angle: angle * (f * f * (3 - 2 * f)) });
        if (f === 1) break;
        await this.next();
      }
      c = c.copy().turn(m); marks = carried(marks, m); this.signs = signs;
      this.show(c, marks);
      await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate));
      if (run !== this.run) return false;
    }
    return true;
  }
}
