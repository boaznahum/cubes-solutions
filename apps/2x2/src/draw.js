// Shows the cube in a canvas of the page: the realistic cube (render.js), the hidden faces floating next to it, outlines that fade, flash and
// turn with their piece. marks: [{at: 'UFR', colour: 'orange'}]: the outline of the piece at this place; {ids}: only of these squares.
import { PACE } from './pace.js';
import { T } from './words.js';
import { drawn } from './arrows.js';
import { CELLS, PLACE, PLACES, SPIN, carry, quarters, spec, square, squares } from './cube.js';
import { C30, HALF, OUT, floating, outlines, scene, solid } from './render.js';
import { LOOK } from './look.js';
const CORE = LOOK.middle.corner.map(c => c[0].toUpperCase()).sort().join('');                  // the piece that the middle is fixed to, by name
const K = HALF / 1.5;                                              // the numbers below are those of the 3x3 app, so that both cubes are as big on the screen
import { arrow } from '../../shared/arrow.js';
import { solid as body } from '../../shared/solid.js';
import { Moving, inside } from '../../shared/drawing.js';

const PLACE_OF = Object.fromEntries(PLACES.flatMap(p => squares(p).map(id => [id, p])));
/** The piece that a square is on. */
export const placeOf = id => PLACE_OF[id];
/** Where a piece is after this move. */
export const movedTo = (at, move) => PLACE_OF[carry(move)[square(at, at[0])]];

const goes = (m, move) => m.colour === 'orange' || 'xyz'.includes(move[0]) || m.trip && (m.away ? m.away === move[0] : m.at.includes(move[0]));
/** The outlines after a move: orange goes with its piece; cyan is a place, and goes only with the whole cube. One that makes a `trip` goes with
 *  the turn that takes its place away, stands still while other layers turn, and comes back with the next turn of that face (home, away: from where, with which face). */
export const carried = (marks, move) => marks.map(m => {
  if (!goes(m, move)) return m;
  const at = movedTo(m.at, move);
  if (!m.trip || 'xyz'.includes(move[0])) return { ...m, at };
  return m.away ? { ...m, at: m.home, home: null, away: null } : { ...m, at, home: m.at, away: move[0] };
});

export class Drawing extends Moving {
  /** small: only the cube, without the hidden faces (the pictures in the list) */
  constructor(canvas, small = false) { super(canvas, small, PACE.flash); this.matters = null; this.stays = null; }
  room = 1;                                                           // a small picture: so much larger than the puzzle, for arrows that stand out from it (the list of moves)
  again() { if (this.el.clientWidth) { this.kept = null; super.again(); } }
  size() {
    const w = this.el.clientWidth || 360, r = window.devicePixelRatio || 1, h = w * (this.small ? 1.12 : 1.02);
    if (this.el.width !== Math.round(w * r) || this.el.height !== Math.round(h * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    this.s = this.el.width / ((this.small ? 5.5 * this.room : 10.44) * K); this.ox = this.el.width / 2; this.oy = this.el.height * (this.small ? .5 : .445);
  }
  at([x, y, z]) { return [this.ox + (x - z) * C30 * this.s, this.oy + ((x + z) / 2 - y) * this.s]; }

  /** The square under a tap (x, y in the canvas's own CSS pixels), or null. The cube itself is in front of the floating faces. */
  squareAt(x, y) {
    const k = this.el.width / this.el.clientWidth, P = [x * k, y * k];
    for (const float of [false, true]) for (const id of CELLS) {
      const n = SPIN[id], back = n.some(v => v < 0);
      if (back !== float || float && this.small) continue;
      const mid = PLACE[id].map((v, i) => (n[i] ? n[i] * (float ? HALF + OUT : HALF) : v)), [i, j] = [0, 1, 2].filter(a => !n[a]);
      const q = [[-.5, -.5], [.5, -.5], [.5, .5], [-.5, .5]].map(([a, b]) => { const c = [...mid]; c[i] += a; c[j] += b; return this.at(c); });
      if (inside(q, P)) return id;
    }
    return null;
  }

  /** this.matters(piece, colour, square) = false: that square is drawn grey. A piece keeps its colour or its grey when it moves. */
  show(cube, marks = [], turning) {
    this.last = [cube, marks, turning];
    const S = scene(); if (!S) return;                                // no picture to be had now: what was drawn last stays
    this.size();
    const { width: w, height: h } = this.el, g = this.g;
    const grey = {};
    if (this.matters) for (const p of PLACES) { const name = cube.piece(p); for (const id of squares(p)) grey[id] = !this.matters(name, cube.colours[id], id); }
    const shown = id => (grey[id] || this.stays?.(id) ? 'grey' : cube.colours[id]);      // stays(square): it doesn't go with the move (the list of moves)
    const M = marks.filter(m => m.colour !== 'cyan' || !marks.some(o => o.colour === 'orange' && o.at && o.at === m.at)).sort((a, b) => (a.colour === 'orange') - (b.colour === 'orange')).map(m => ({ ...m, ids: m.ids || squares(m.at) }));      // the orange one on top
    const layer = draw => { S.start(w, h, this.s, this.ox, this.oy); draw(); g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h); };
    g.clearRect(0, 0, w, h);
    if (!this.small) {                                                // the floating faces are drawn once and kept, only their outlines come anew; while a layer turns they wait, pale and without outlines
      const key = [w, h, ...CELLS.map(shown)].join();
      if (this.kept?.key !== key) { const el = this.kept?.el || document.createElement('canvas'); el.width = w; el.height = h; S.start(w, h, this.s, this.ox, this.oy); floating(S, shown); el.getContext('2d').drawImage(S.el, 0, 0, w, h, 0, 0, w, h); this.kept = { key, el }; }
      g.globalAlpha = turning ? .3 : 1; g.drawImage(this.kept.el, 0, 0); g.globalAlpha = 1;
      if (!turning && M.length) layer(() => outlines(S, M));
    }
    layer(() => solid(S, shown, M, turning, turning && PLACES.find(p => cube.piece(p) === CORE)));
    if (!turning) for (const a of this.arrows) if (a.axis) body(g, p => this.at(p), a); else arrow(g, a.pts.map(p => this.at(p)), this.s, { ...a, most: a.both ? .33 : .42 });
    if (this.small) return;
    this.names([['left', [-4.25, 1.86, -.36]], ['back', [-.36, 1.86, -4.25]], ['front', [-2.2, -2.52, 1.5]], ['right', [1.5, -2.52, -2.2]], ['bottom', [2.75, -4.25, .55]]].map(([t, p]) => [T(t), p.map(v => v * K)]), .37 * K * this.s);
  }

  /** Arrows that say what the algorithm will do (the kinds in arrows.js) grow on the cube; they stay until this.arrows is emptied. */
  grow(cube, marks, list, ms) { return this.growing(cube, marks, drawn(list), ms); }

  /** Plays moves one after the other from `cube`; the outlines go as in carried(); one that stays stands still while its layer turns. Resolves true when it reached the end. */
  async play(cube, moves, marks = [], speed = 1) {
    const run = ++this.run;
    let c = cube.copy();
    for (const m of moves) {
      const [axis, layers, k] = spec(m), angle = quarters(m) * Math.PI / 2, over = this.clock((k === 2 ? PACE.halfTurn : PACE.turn) / speed);
      while (true) {
        const f = over();
        if (run !== this.run) return false;
        this.show(c, marks.map(x => (goes(x, m) ? x : { ...x, still: true })), { axis, layers, angle: angle * (f * f * (3 - 2 * f)) });
        if (f === 1) break;
        await this.next();
      }
      c = c.copy().turn(m); marks = carried(marks, m);
      this.show(c, marks);
      await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate));
      if (run !== this.run) return false;
    }
    return true;
  }
}
