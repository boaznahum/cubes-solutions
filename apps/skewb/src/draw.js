// Shows the Skewb in a canvas of the page: the realistic Skewb (render.js), the hidden faces floating next to it, outlines that fade and
// turn with their piece. marks: [{at: 'URF', colour: 'orange'}]: the outline of the piece at this place; {ids}: only of these squares.
import { PACE } from './pace.js';
import { T } from './words.js';
import { drawn } from './arrows.js';
import { CELLS, PLACE, PLACES, SPIN, inTurn, movedTo, placeOf, spec, spun, squares, whole } from './cube.js';
import { EYE, floating, onPicture, scene, solid } from './render.js';
import { NAMED, place } from './view.js';
import { faceOf, ridden } from './signs.js';
import { CLICK_AT } from '../../shared/click.js';
import { badge } from '../../shared/signs.js';
import { arrow } from '../../shared/arrow.js';
import { solid as body } from '../../shared/solid.js';
import { Moving, inside, quiet } from '../../shared/drawing.js';
export { movedTo };
const goes = (m, move) => m.colour === 'orange' || whole(move);
/** The outlines after a move: orange goes with its piece; cyan is a place, and goes only with the whole Skewb. */
export const carried = (marks, move) => marks.map(m => (goes(m, move) ? { ...m, at: movedTo(m.at, move) } : m));

/** 1 as a turn begins and ends, 0 in the middle. */
const SIGN = .17;                                                    // the radius of a sign
const ends = f => Math.max(0, Math.min(1, Math.abs(f - .5) * 4 - 1));
/** The outlines in the order in which they are drawn. */
const ordered = marks => marks.filter(m => m.colour !== 'cyan' || m.leaves || !marks.some(o => o.colour === 'orange' && !o.along && o.at && o.at === m.at)).sort((a, b) => (b.colour === 'orange') - (a.colour === 'orange'))
      .map(m => ({ ...m, ids: m.ids || squares(m.at), inner: m.colour === 'cyan' && marks.some(o => o.along && o.at === m.at) }));      // the orange one first: what comes later at the same height is not seen. A place that is not reached yet, under a piece that is only `along`: cyan inside the orange
/** Is this small word there, beside these faces? "front" and "right" only where all three stand round the Skewb. */
const has = (faces, t) => (NAMED[t][1] ? faces.includes(NAMED[t][1]) : faces === 'LBD');
export class Drawing extends Moving {
  /** small: only the Skewb, without the hidden faces (the pictures in the list) */
  constructor(canvas, small = false) { super(canvas, small, PACE.flash); this.matters = null; this.stays = null; }
  room = 1;                                                           // a small picture: so much larger than the puzzle, for arrows that stand out from it (the list of moves)
  /** The guiding (view.js, #258): the picture fills its room, and only these hidden faces are drawn. free(): the boxes of the buttons on it. null: all three, in the shape of the picture. */
  faces = null; free = () => [];
  sound = null;                                                       // only the big Skewb of the guiding has one (app.js)
  signs = []; signed = true;                                          // the signs on the pieces (signs.js, #266), and whether the reader wants them (#272)
  /** Other faces from now on: the Skewb grows or shrinks to its new size, those faces go and these come, softly (#271). True at the end; hurried(): the reader doesn't wait, so it is there at once.
   *  A phone must not draw it all anew sixty times a second: it is drawn once, in its larger size, and these pictures are then only made smaller and paler. */
  async look(faces, cube, marks, ms, hurried = () => false) {
    const old = this.faces; if (old === faces) return true;
    const was = old !== null && this.seat && { ...this.seat }, run = ++this.run; this.faces = faces; if (!was || !ms) return true;
    const film = this.film(old, was, cube, marks); if (!film) return true;
    for (const over = this.clock(ms); ;) { const f = over(); if (f === 1 || hurried()) break; film(f * f * (3 - 2 * f)); await this.next(); if (run !== this.run) return false; }
    this.show(cube, marks); return true;
  }
  /** The pictures on the way from the faces `old`, with the Skewb at `was`, to those of now: f => draws it, 0 to 1. */
  film(old, was, cube, marks) {
    const S = scene(); if (!S) return null; this.size(); this.last = [cube, marks];
    const { el, g, seat, faces } = this, { width: w, height: h } = el, r = window.devicePixelRatio || 1, px = o => ({ s: o.s * r, ox: o.ox * r, oy: o.oy * r }), from = px(was), to = px(seat), large = from.s > to.s ? from : to, shown = this.colours(cube), M = ordered(marks);
    const only = (a, b) => [...a].filter(f => !b.includes(f)).join(''), stay = [...old].filter(f => faces.includes(f)).join('');
    const shots = [[only(old, faces), from, f => 1 - f], [only(faces, old), to, f => f], [stay, large, () => 1], [null, large, () => 1]].filter(([l]) => l !== '').map(([l, at, alpha], i) => {
      const c = (this.shots ||= [])[i] ||= document.createElement('canvas'); c.width = w; c.height = h; S.start(w, h, at.s, at.ox, at.oy); if (l) floating(S, shown, M, l); else solid(S, shown, M); c.getContext('2d').drawImage(S.el, 0, 0, w, h, 0, 0, w, h); return { c, at, alpha };
    });
    return f => {
      if (el.width !== w || el.height !== h) return;                  // the phone was turned: the end of it comes at once
      for (const k of ['s', 'ox', 'oy']) this[k] = from[k] + (to[k] - from[k]) * f; g.clearRect(0, 0, w, h);
      for (const { c, at, alpha } of shots) { const k = this.s / at.s; g.globalAlpha = alpha(f); g.drawImage(c, this.ox - at.ox * k, this.oy - at.oy * k, w * k, h * k); }
      this.badges(null, 0); for (const [l, a] of [[old, 1 - f], [faces, f]]) this.afloat(this.signs, l, l === old ? faces : old, a); for (const t in NAMED) this.word(t, (has(old, t) ? 1 - f : 0) + (has(faces, t) ? f : 0)); g.globalAlpha = 1;
    };
  }
  size() {
    if (!this.el.clientWidth && this.s) return;      // on a hidden screen: as large as it was
    if (this.faces !== null) {
      const w = this.el.clientWidth || 360, h = this.el.clientHeight || 300, r = window.devicePixelRatio || 1, free = this.free(), key = [w, h, this.faces, free].join(); if (this.el.width !== Math.round(w * r) || this.el.height !== Math.round(h * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
      if (this.sat !== key) { this.sat = key; this.seat = place(w, h, this.faces, free); } const { s, ox, oy } = this.seat; this.s = s * r; this.ox = ox * r; this.oy = oy * r; return;
    }
    const w = this.el.clientWidth || 360, r = window.devicePixelRatio || 1, h = w * (this.small ? 1.06 : 1.02);
    if (this.el.width !== Math.round(w * r) || this.el.height !== Math.round(h * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    this.s = this.el.width / (this.small ? 2.9 * this.room : 6.2); this.ox = this.el.width * (this.small ? .5 : .44); this.oy = this.el.height * (this.small ? .5 : .418);
  }
  at(p) { const [x, y] = p.length === 2 ? p : onPicture(p); return [this.ox + x * this.s, this.oy - y * this.s]; }

  /** The square under a tap (x, y in the canvas's own CSS pixels), or null. */
  squareAt(x, y) {
    const k = this.el.width / this.el.clientWidth, P = [x * k, y * k];
    return CELLS.find(id => {
      const n = SPIN[id], float = 'LBD'.includes(id[0]); if (float && this.small) return false;
      const [i, j] = [0, 1, 2].filter(a => !n[a]), p = PLACE[id], flat = id.length === 1 ? [[1, 0], [0, 1], [-1, 0], [0, -1]] : [[p[i], p[j]], [p[i], 0], [0, p[j]]];
      const q = flat.map(([a, b]) => { const c = [...n]; c[i] = a; c[j] = b; return this.at(onPicture(c, float ? id[0] : undefined)); });
      return inside(q, P);
    }) || null;
  }

  /** What each square shows: id => the letter of its colour or 'grey'. */
  colours(cube) { const grey = {}; if (this.matters) for (const p of PLACES) { const name = cube.piece(p); for (const id of squares(p)) grey[id] = !this.matters(name, cube.colours[id], id); } return id => (grey[id] || this.stays?.(id) ? 'grey' : cube.colours[id]); };      // stays(square): it doesn't go with the move (the list of moves)
  /** A small word on the picture, so much of it seen. */
  word(t, alpha) { const { g } = this; if (!alpha) return; g.fillStyle = quiet(); g.font = `${Math.min(.215 * this.s, 15 * (window.devicePixelRatio || 1))}px system-ui, sans-serif`; g.textAlign = 'center'; g.globalAlpha = alpha; g.fillText(T(t), ...this.at(NAMED[t][0])); g.globalAlpha = 1; }

  /** The signs on the Skewb itself, also while it turns (#276): where each is then, and how much of it is seen: less the more it looks away, nothing behind the Skewb. */
  badges(t) { if (this.signed) for (const s of this.signs) { const { p, alpha } = this.riding(s, t); if (alpha > 0) badge(this.g, this.at(p), s.kind, this.s * SIGN, alpha); } }
  /** The signs on the hidden faces that are drawn. other: on the way to or from these faces, a sign that is on both is there all the time. */
  afloat(signs, faces, other, alpha) { if (this.signed && alpha) for (const s of signs) { const f = faceOf(s), both = other?.includes(f); if (faces.includes(f) && !(both && alpha < .5)) badge(this.g, this.at(onPicture(s.p, f)), s.kind, this.s * SIGN, both ? 1 : alpha); } }
  riding({ at, p, n }, t) {
    if (!t) return { p, alpha: 'URF'.includes(faceOf({ n })) ? 1 : 0 };
    const on = inTurn(t.move, at); if (on) [p, n] = [spun(t.move, p, t.f), spun(t.move, n, t.f)]; const dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0), looks = dot(n, EYE); if (looks <= 0) return { p, alpha: 0 };
    const within = q => q.every(v => Math.abs(v) < .97), { half, axis } = t.move;
    for (let k = .08; half && k < 2.6; k += .08) { const q = p.map((v, i) => v + EYE[i] * k), r = spun(t.move, q, -t.f); if (within(q) && dot(q, axis) < 0 || within(r) && dot(r, axis) > 0) return { p, alpha: 0 }; }      // is something of the Skewb in front of it?
    return { p, alpha: Math.min(1, looks * 4) };
  }

  /** this.matters(piece, colour, square) = false: that square is drawn grey. A piece keeps its colour or its grey when it moves. */
  show(cube, marks = [], turning) {
    this.last = [cube, marks, turning];
    const S = scene(); if (!S) return;                                // no picture to be had now: what was drawn last stays
    this.size();
    const { width: w, height: h } = this.el, g = this.g;
    const order = ordered, M = order(marks), shown = this.colours(cube), faces = this.faces ?? 'LBD';
    const layer = (draw, alpha) => { S.start(w, h, this.s, this.ox, this.oy); draw(); g.save(); g.globalAlpha = alpha; g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h); g.restore(); };
    g.clearRect(0, 0, w, h);
    // the floating faces don't turn: they go as a turn begins and come with their new colours as it ends, so that no old colour stands beside a Skewb that has turned
    const { part = 0, next, then, more } = turning || {}, come = part > .5, there = turning ? (come ? !more() : !this.away) * ends(part) : +!this.away;      // in a row of turns they stay away until the last one
    if (!this.small && there && faces) layer(() => (come ? floating(S, this.colours(next), order(then), faces) : floating(S, shown, M, faces)), there);
    layer(() => solid(S, shown, M, turning), 1);
    if (!turning) for (const a of this.arrows) if (a.axis) body(g, p => this.at(p), a); else arrow(g, a.pts.map(p => this.at(p)), this.s * .62, a);
    if (this.small) return;
    this.badges(turning); this.afloat(come ? ridden(this.signs, turning.name) : this.signs, faces, null, there);
    for (const t in NAMED) if (has(faces, t)) this.word(t, NAMED[t][1] ? there : 1);      // the name of a hidden face goes and comes with it
  }
  stop() { super.stop(); this.away = false; }
  /** The page waits between two turns of a row: the hidden faces come back. */
  rest() { if (this.away && !this.last[2]) { this.away = false; this.show(...this.last); } }
  away = false;                                                       // the hidden faces are away, between two turns of a row

  /** Arrows (the kinds in arrows.js) grow on the Skewb; they stay until this.arrows is emptied. */
  grow(cube, marks, list, ms) { return this.growing(cube, marks, drawn(list), ms); }

  /** Plays moves one after the other from `cube`; the outlines go as in carried(), and one of a place stays still while the layer under it turns, also when the piece leaves it (leaves, #280). follows(): another turn comes right after these. Resolves true when it reached the end. */
  async play(cube, moves, marks = [], follows = () => false) {
    const run = ++this.run;
    let c = cube.copy();
    for (const [i, m] of moves.entries()) {
      const more = () => i < moves.length - 1 || follows();
      const move = spec(m), next = c.copy().turn(m), then = carried(marks, m), ms = m === 'y2' ? PACE.halfTurn : whole(m) ? PACE.wholeTurn : PACE.turn, over = this.clock(ms);
      let sound = whole(m) ? null : this.sound;                          // a click for each turn of a half, none when the whole Skewb is turned (#274)
      sound?.slide(ms / this.rate);
      while (true) {
        const f = over();
        if (run !== this.run) { sound?.stop(); return false; }
        if (sound && f >= CLICK_AT) { sound.click(this.rate >= PACE.fast); sound = null; }      // the half looks closed before f is 1
        this.show(c, marks.map(x => (goes(x, m) ? x : { ...x, still: true, leaves: inTurn(move, placeOf(squares(x.at)[0])) })), { move, name: m, f: f * f * (3 - 2 * f), part: f, next, then, more });
        if (f === 1) break;
        await this.next();
      }
      c = next; marks = then; this.signs = ridden(this.signs, m); this.away = more();
      this.show(c, marks);
      await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate));
      if (run !== this.run) return false;
    }
    return true;
  }
}
