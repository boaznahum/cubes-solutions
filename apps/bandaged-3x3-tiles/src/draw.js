// Shows the cube in a canvas of the page: the realistic cube (render.js), the hidden faces floating beside it, and outlines. marks: [{ids, colour: 'orange' (it is pink) or 'cyan', alpha}]; the two squares of a long tile get one outline. tiles: an outline with tiles of its own; still: it stays where it is while its layer turns (slot.js)
import { PACE } from './pace.js';
import { T } from './words.js';
import { CELLS, Cube, PLACE, SPIN, carry, quarters, spec } from './cube.js';
import { C30, OUT, floating, hidden, outlines, scene, solid } from './render.js';
import { turning as arrowsOf } from './arrows.js';
import { arrow } from '../../shared/arrow.js';
import { solid as body } from '../../shared/solid.js';
import { badge } from '../../shared/signs.js';
import { Moving, inside } from '../../shared/drawing.js';

export class Drawing extends Moving {
  /** small: only the cube, without the hidden faces (the pictures in the lists, and by hand) */
  constructor(canvas, small = false) { super(canvas, small, PACE.flash); }
  signs = []; signed = true;                                          // the signs on the corners (guide.js, #266), and whether the reader wants them (#272)
  again() { if (this.el.clientWidth) { this.kept = null; super.again(); } }
  size() {
    const w = this.el.clientWidth || 360, r = window.devicePixelRatio || 1, h = w * (this.small ? 1.12 : 1.02);
    if (this.el.width !== Math.round(w * r) || this.el.height !== Math.round(h * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    this.s = this.el.width / (this.small ? 5.5 : 10.44); this.ox = this.el.width / 2; this.oy = this.el.height * (this.small ? .5 : .445);
  }
  at([x, y, z]) { return [this.ox + (x - z) * C30 * this.s, this.oy + ((x + z) / 2 - y) * this.s]; }
  /** The middle of a tile, in space; a hidden one's: on its floating face */
  middle(ids) { const n = SPIN[ids[0]], far = hidden(ids[0]) ? 1.5 + OUT : 1.5; return [0, 1, 2].map(i => (n[i] ? n[i] * far : ids.reduce((v, id) => v + PLACE[id][i], 0) / ids.length)); }
  /** The square under a tap (x, y in the canvas's own CSS pixels), or null. The cube itself is in front of the floating faces. */
  squareAt(x, y) {
    const k = this.el.width / this.el.clientWidth;
    for (const float of [false, true]) for (const id of CELLS) {
      if (hidden(id) !== float || float && this.small) continue;
      const n = SPIN[id], mid = PLACE[id].map((v, i) => (n[i] ? n[i] * (float ? 1.5 + OUT : 1.5) : v)), [i, j] = [0, 1, 2].filter(a => !n[a]);
      if (inside([[-.5, -.5], [.5, -.5], [.5, .5], [-.5, .5]].map(([a, b]) => { const c = [...mid]; c[i] += a; c[j] += b; return this.at(c); }), [x * k, y * k])) return id;
    }
    return null;
  }
  /** turning: {axis, layers, angle} while a layer turns */
  show(cube, marks = [], turning) {
    this.last = [cube, marks, turning];
    const S = scene(); if (!S) return;                                // no picture to be had now: what was drawn last stays
    this.size();
    const { width: w, height: h } = this.el, g = this.g, long = cube.long(), tiles = CELLS.filter(id => !(long[id] < id)).map(id => ({ ids: long[id] ? [id, long[id]] : [id], colour: cube.colours[id] || 'grey' }));
    const M = [...marks].sort((a, b) => (b.colour === 'orange') - (a.colour === 'orange')).map(m => ({ ...m, tiles: m.tiles || tiles.map(t => t.ids).filter(ids => ids.some(id => m.ids.includes(id))) }));      // the pink one first: where two lie in the same place, the first one is seen
    const layer = draw => { S.start(w, h, this.s, this.ox, this.oy); draw(); g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h); };
    g.clearRect(0, 0, w, h);
    if (!this.small) {                                                // the floating faces are drawn once and kept, only their outlines come anew; while a layer turns they wait, pale and without outlines
      const key = JSON.stringify([w, h, tiles]);
      if (this.kept?.key !== key) { const el = this.kept?.el || document.createElement('canvas'); el.width = w; el.height = h; S.start(w, h, this.s, this.ox, this.oy); floating(S, tiles); el.getContext('2d').drawImage(S.el, 0, 0, w, h, 0, 0, w, h); this.kept = { key, el }; }
      g.globalAlpha = turning ? .3 : 1; g.drawImage(this.kept.el, 0, 0); g.globalAlpha = 1;
      if (!turning && M.length) layer(() => outlines(S, M));
    }
    layer(() => solid(S, tiles, M, turning));
    if (!turning) for (const a of this.arrows) if (a.axis) body(g, p => this.at(p), a); else arrow(g, a.pts.map(p => this.at(p)), this.s, a);
    if (!turning && this.signed) for (const { ids, kind } of this.signs) badge(g, this.at(this.middle(ids)), kind, this.s * .25);
    if (!this.small) this.names([['left', [-1.5 - OUT, 2.1, 0]], ['back', [0, 2.1, -1.5 - OUT]], ['front', [-2.2, -2.52, 1.5]], ['right', [1.5, -2.52, -2.2]], ['bottom', [2.75, -1.5 - OUT, .55]]].map(([t, p]) => [T(t), p]), .37 * this.s);
  }
  /** The arrow of this move, or these arrows, grow on the cube; they stay until this.arrows is emptied. */
  grow(cube, marks, move, ms) { return this.growing(cube, marks, Array.isArray(move) ? move : arrowsOf(move), ms); }
  /** Plays moves one after the other from `cube`; the outlines go with their tiles, but not one that is still. Resolves true when it reached the end. */
  async play(cube, moves, marks = [], speed = 1) {
    const run = ++this.run; let c = cube.copy();
    for (const m of moves) {
      const [axis, layers, k] = spec(m), angle = quarters(m) * Math.PI / 2, over = this.clock((k === 2 ? PACE.halfTurn : PACE.turn) / speed);
      for (let f = 0; f < 1;) { f = over(); if (run !== this.run) return false; this.show(c, marks, { axis, layers, angle: angle * (f * f * (3 - 2 * f)) }); if (f < 1) await this.next(); }
      c = c.copy().turn(m); marks = marks.map(x => (x.still ? x : { ...x, ids: x.ids.map(id => carry(m)[id]), tiles: x.tiles?.map(t => t.map(id => carry(m)[id])) })); this.show(c, marks); await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate)); if (run !== this.run) return false;
    }
    return true;
  }
}
/** Any 54 colours, not a real cube yet: for the drawing */
export const painted = (colours, tiles = []) => new Cube(colours, tiles);
