// Shows the cube in a canvas of the page: the realistic cube (render.js), the hidden faces floating next to it, outlines that fade, flash and
// turn with their piece. marks: [{at: 'UFR', colour: 'orange'}]: the outline of the piece at this place; {ids}: only of these squares (a pair).
import { PACE } from './pace.js';
import { T } from './words.js';
import { drawn } from './arrows.js';
import { CELLS, HALVES, PLACE, PLACES, SPIN, carry, quarters, spec, square, squares } from './cube.js';
import { C30, FAR, floating, hidden, middle, outlines, scene, solid } from './render.js';
import { place } from './view.js';
import { ridden } from './signs.js';
import { badge } from '../../shared/signs.js';
import { CLICK_AT } from '../../shared/click.js';
import { arrow } from '../../shared/arrow.js';
import { solid as body } from '../../shared/solid.js';
import { Moving, inside } from '../../shared/drawing.js';

const PLACE_OF = Object.fromEntries(PLACES.flatMap(p => squares(p).map(id => [id, p])));
/** The piece that a square is on. */
export const placeOf = id => PLACE_OF[id];
/** Where a piece is after this move. */
export const movedTo = (at, move) => PLACE_OF[carry(move)[square(at, at[0])]];

const goes = (m, move) => m.colour === 'orange' || 'xyz'.includes(move[0]) || m.trip && !m.ids && (m.away ? m.away === move[0] : m.at.includes(move[0]));
/** The outlines after a move: orange goes with its piece; cyan is a place, and goes only with the whole cube. One that makes a `trip` goes with
 *  the turn that takes its place away, stands still while other layers turn, and comes back with the next turn of that face (home, away: from where, with which face). */
export const carried = (marks, move) => marks.map(m => {
  if (!goes(m, move)) return m;
  if (m.ids) return { ...m, ids: m.ids.map(id => carry(move)[id]) };
  const at = movedTo(m.at, move);
  if (!m.trip || 'xyz'.includes(move[0])) return { ...m, at };
  return m.away ? { ...m, at: m.home, home: null, away: null } : { ...m, at, home: m.at, away: move[0] };
});

/** How high a picture is, for its width: the cube with all its hidden faces; the cube alone. */
export const TALL = { big: 1.13, small: 1.34 };

export class Drawing extends Moving {
  /** small: only the cube, without the hidden faces (the pictures in the list) */
  constructor(canvas, small = false) { super(canvas, small, PACE.flash); this.matters = null; this.stays = null; }
  room = 1;                                                           // a small picture: so much larger than the puzzle, for arrows that stand out from it (the list of moves)
  sound = null;                                                       // only the big cube of the guiding has one (app.js)
  signs = []; signed = true;                                          // the signs on the corners (signs.js, #266), and whether the reader wants them (#272)
  /** The guiding (view.js, #258): the picture fills its room, and only these hidden faces are drawn. free(): the boxes of the buttons on it. null: all faces, in the shape of the picture. */
  faces = null; free = () => [];
  /** Other faces from now on: the cube grows or shrinks to its new size, those faces go and these come, softly. True at the end; hurried(): the reader doesn't wait, so it is there at once.
   *  A phone must not draw the whole cube anew sixty times a second: it is drawn once, in its larger size, and these pictures are then only made smaller and paler (#258). */
  async look(faces, cube, marks, ms, hurried = () => false) {
    const old = this.faces; if (old === faces) return true;
    const was = old !== null && this.seat && { ...this.seat }, run = ++this.run; this.faces = faces; if (!was || !ms) return true;
    const film = this.film(old, was, cube, marks); if (!film) return true;
    for (const over = this.clock(ms); ;) { const f = over(); if (f === 1 || hurried()) break; film(f * f * (3 - 2 * f)); await this.next(); if (run !== this.run) return false; }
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
      this.badges(null, face => (stay.includes(face) ? 1 : faces.includes(face) ? f : 1 - f)); for (const [l, a] of [[old, 1 - f], [faces, f]]) this.words(l, a, l === old ? faces : old); g.globalAlpha = 1;
    };
  }
  again() { if (this.el.clientWidth) { this.kept = null; super.again(); } }
  size() {
    const w = this.wide = this.el.clientWidth || this.wide || 360, r = window.devicePixelRatio || 1, h = this.faces === null ? w * (this.small ? TALL.small : TALL.big) : this.high = this.el.clientHeight || this.high || 365;
    if (this.el.width !== Math.round(w * r) || this.el.height !== Math.round(h * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    if (this.faces !== null) {
      const key = [w, h, this.faces, document.documentElement.dir].join(); if (this.sat !== key) { this.sat = key; this.seat = place(w, h, this.faces, this.free()); }
      const { seat } = this; this.s = seat.s * r; this.ox = seat.ox * r; this.oy = seat.oy * r; return;
    }
    this.s = this.el.width / (this.small ? 3.9 * this.room : 7.6); this.ox = this.el.width / 2; this.oy = this.el.height * (this.small ? .5 : .441);
  }
  at([x, y, z]) { return [this.ox + (x - z) * C30 * this.s, this.oy + ((x + z) / 2 - y) * this.s]; }

  /** The square under a tap (x, y in the canvas's own CSS pixels), or null. The cube itself is in front of the floating faces. */
  squareAt(x, y) {
    const k = this.el.width / this.el.clientWidth, P = [x * k, y * k];
    for (const float of [false, true]) for (const id of CELLS) {
      const n = SPIN[id], back = n.some(v => v < 0);
      if (back !== float || float && this.small) continue;
      const mid = middle(id, 0, float), [i, j] = [0, 1, 2].filter(a => !n[a]);
      const q = [[-.5, -.5], [.5, -.5], [.5, .5], [-.5, .5]].map(([a, b]) => { const c = [...mid]; c[i] += a; c[j] += b; return this.at(c); });
      if (inside(q, P)) return id;
    }
    return null;
  }

  /** What the squares show, and the outlines in the order in which they are drawn. */
  seen(cube, marks) {
    const grey = {};
    if (this.matters) for (const p of PLACES) { const name = cube.piece(p); for (const id of squares(p)) grey[id] = !this.matters(name, cube.colours[id], id); }
    const shown = id => (grey[id] || this.stays?.(id) ? 'grey' : cube.colours[id]);      // stays(square): it doesn't go with the move (the list of moves)
    const M = marks.filter(m => m.colour !== 'cyan' || !marks.some(o => o.colour === 'orange' && (o.at && o.at === m.at || o.ids && o.ids.join() === m.ids?.join()))).sort((a, b) => (a.colour === 'orange') - (b.colour === 'orange')).map(m => ({ ...m, ids: m.ids || squares(m.at) }));      // the orange one on top
    return { shown, M };
  }

  /** this.matters(piece, colour, square) = false: that square is drawn grey. A piece keeps its colour or its grey when it moves. */
  show(cube, marks = [], turning) {
    this.last = [cube, marks, turning];
    const S = scene(); if (!S) return;                                // no picture to be had now: what was drawn last stays
    this.size();
    const { width: w, height: h } = this.el, g = this.g, faces = this.faces ?? 'LBD', { shown, M } = this.seen(cube, marks);
    const layer = draw => { S.start(w, h, this.s, this.ox, this.oy); draw(); g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h); };
    g.clearRect(0, 0, w, h);
    if (!this.small && faces) {                                       // the floating faces are drawn once and kept, only their outlines come anew; while a layer turns they wait, pale and without outlines
      const key = [w, h, this.s, this.ox, this.oy, faces, ...CELLS.map(shown)].join();
      if (this.kept?.key !== key) { const el = this.kept?.el || document.createElement('canvas'); el.width = w; el.height = h; S.start(w, h, this.s, this.ox, this.oy); floating(S, shown, faces); el.getContext('2d').drawImage(S.el, 0, 0, w, h, 0, 0, w, h); this.kept = { key, el }; }
      g.globalAlpha = turning ? .3 : 1; g.drawImage(this.kept.el, 0, 0); g.globalAlpha = 1;
      if (!turning && M.length) layer(() => outlines(S, M, faces));
    }
    layer(() => solid(S, shown, M, turning));
    if (!turning) for (const a of this.arrows) if (a.axis) body(g, p => this.at(p), a); else arrow(g, a.pts.map(p => this.at(p)), this.s, { ...a, most: a.both ? .33 : .42 });
    this.badges(turning); if (!this.small) this.words(faces);
  }
  /** The signs, also while a layer turns (#276): where each square is then, and how much of it is seen. Of a piece that is all behind the cube the sign stands on its floating face, while that is there; alpha(face): how much of that face is seen. */
  badges(turning, alpha = () => 1) {
    if (!this.signed) return; const faces = this.small ? '' : this.faces ?? 'LBD';
    for (const { id, kind } of this.signs) {
      if (!turning && hidden(id)) { if (alpha(id[0]) > 0 && (faces.includes(id[0]) || alpha(id[0]) < 1)) badge(this.g, this.at(middle(id, 0, true)), kind, this.s * .19, alpha(id[0])); continue; }
      const { p, alpha: seen } = this.riding(id, turning); if (seen > 0) badge(this.g, this.at(p), kind, this.s * .19, seen);
    }
  }
  /** Where the sign of a square stands, on a corner nearer to the corner of the cube than its middle, so that no arrow lies under it; and how much of it is seen: less the more it looks away, nothing behind the cube. */
  riding(id, t) {
    const far = SPIN[id], at = middle(id).map((v, i) => (far[i] || !PLACE[id][1] ? v : v + Math.sign(PLACE[id][i]) * .2)); if (!t) return { p: at, alpha: hidden(id) ? 0 : 1 };
    const { axis, layers, angle } = t, [a, b] = [(axis + 1) % 3, (axis + 2) % 3], turn = ([...v], by) => { const c = Math.cos(by), s = Math.sin(by), x = v[a], y = v[b]; v[a] = x * c - y * s; v[b] = x * s + y * c; return v; };
    const on = layers.includes(PLACE[id][axis]), n = on ? turn(far, angle) : far, p = on ? turn(at, angle) : at, looks = (n[0] + n[1] + n[2]) / Math.sqrt(3); if (looks <= 0) return { p, alpha: 0 };
    const within = q => q.every((v, i) => Math.abs(v) < HALVES[i] - .03), among = q => layers.includes(axis === 1 ? Math.max(-1, Math.min(1, Math.round(q[1]))) || 0 : Math.sign(q[axis]) * .5);      // is something of the cube in front of it?
    for (let k = .07; k < 2.6; k += .07) { const q = p.map(v => v + k), r = turn(q, -angle); if (within(q) && !among(q) || within(r) && among(r)) return { p, alpha: 0 }; }
    return { p, alpha: Math.min(1, looks * 4) };
  }
  /** The words beside the faces that are drawn; "front" and "right" only where all stand round the cube. alpha: how much of them is seen; other: on the way to or from these faces, a word that is there too is there all the time. */
  words(faces, alpha = 1, other = null) {
    const named = { left: 'L', back: 'B', bottom: 'D' }, has = (l, t) => (named[t] ? l.includes(named[t]) : l === 'LBD');
    for (const [both, a] of other === null ? [[false, alpha]] : [[false, alpha], [true, alpha < .5 ? 0 : 1]]) { if (!a) continue; this.g.globalAlpha = a; this.names([['left', [-1 - FAR.L, -1.98, 0]], ['back', [0, -1.98, -1 - FAR.B]], ['front', [-.75, -2.02, 1]], ['right', [1, -2.02, -.75]], ['bottom', [1.56, -1.5 - FAR.D, 0]]].filter(([t]) => has(faces, t) && (other === null || has(other, t) === both)).map(([t, p]) => [T(t), p]), Math.min(.25 * this.s, 15 * (window.devicePixelRatio || 1))); }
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
      while (true) {
        const f = over();
        if (run !== this.run) { sound?.stop(); return false; }
        if (sound && f >= CLICK_AT) { sound.click(this.rate >= PACE.fast); sound = null; }      // the layer looks closed before f is 1
        this.show(c, marks.map(x => (goes(x, m) ? x : { ...x, still: true })), { axis, layers, angle: angle * (f * f * (3 - 2 * f)) });
        if (f === 1) break;
        await this.next();
      }
      c = c.copy().turn(m); marks = carried(marks, m); this.signs = ridden(this.signs, m);
      this.show(c, marks);
      await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate));
      if (run !== this.run) return false;
    }
    return true;
  }
}
