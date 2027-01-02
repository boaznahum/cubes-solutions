// Shows the cube in a canvas of the page: the realistic cube (render.js), the hidden faces floating beside it, and outlines. marks: [{ids, colour: 'orange' (it is pink) or 'cyan', alpha}]; the two squares of a long tile get one outline. tiles: an outline with tiles of its own; still: it stays where it is while its layer turns (slot.js)
import { PACE } from './pace.js';
import { place } from './view.js';
import { carried } from './guide.js';
import { T } from './words.js';
import { CELLS, Cube, PLACE, SPIN, carry, quarters, spec } from './cube.js';
import { C30, OUT, floating, hidden, outlines, scene, solid } from './render.js';
import { turning as arrowsOf } from './arrows.js';
import { arrow } from '../../shared/arrow.js';
import { solid as body } from '../../shared/solid.js';
import { CLICK_AT } from '../../shared/click.js';
import { badge } from '../../shared/signs.js';
import { PINK } from '../../shared/marks.js';
import { Moving, inside } from '../../shared/drawing.js';

export class Drawing extends Moving {
  /** small: only the cube, without the hidden faces (the pictures in the lists, and by hand) */
  constructor(canvas, small = false) { super(canvas, small, PACE.flash); }
  sound = null;                                                       // only the big cube of the guiding has one (app.js)
  signs = []; signed = true;                                          // the signs on the corners (guide.js, #266), and whether the reader wants them (#272)
  /** The guiding (view.js, #258): the picture fills its room, and only these hidden faces are drawn. free(): the boxes of the buttons on it. null: all faces, in the shape of the picture. */
  faces = null; free = () => [];
  /** Other faces from now on: the cube grows or shrinks to its new size, those faces go and these come, softly (#271). True at the end.
   *  A phone must not draw the whole cube anew sixty times a second: it is drawn once, in its larger size, and these pictures are then only made smaller and paler. */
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
    const { el, g, seat, faces } = this, { width: w, height: h } = el, d = window.devicePixelRatio || 1, px = o => ({ s: o.s * d, ox: o.ox * d, oy: o.oy * d }), from = px(was), to = px(seat), large = from.s > to.s ? from : to, { tiles, M } = this.seen(cube, marks);
    const only = (a, b) => [...a].filter(f => !b.includes(f)).join(''), stay = [...old].filter(f => faces.includes(f)).join('');
    const shots = [[only(old, faces), from, f => 1 - f], [only(faces, old), to, f => f], [stay, large, () => 1], [null, large, () => 1]].filter(([l]) => l !== '').map(([l, at, alpha], i) => {
      const c = (this.shots ||= [])[i] ||= document.createElement('canvas'); c.width = w; c.height = h; S.start(w, h, at.s, at.ox, at.oy); if (l) { floating(S, tiles, l); outlines(S, M, l); } else solid(S, tiles, M); c.getContext('2d').drawImage(S.el, 0, 0, w, h, 0, 0, w, h); return { c, at, alpha };
    });
    return f => {
      if (el.width !== w || el.height !== h) return;                  // the phone was turned: the end of it comes at once
      for (const k of ['s', 'ox', 'oy']) this[k] = from[k] + (to[k] - from[k]) * f; g.clearRect(0, 0, w, h);
      for (const { c, at, alpha } of shots) { const k = this.s / at.s; g.globalAlpha = alpha(f); g.drawImage(c, this.ox - at.ox * k, this.oy - at.oy * k, w * k, h * k); }
      for (const [l, a] of [[old, 1 - f], [faces, f]]) this.words(l, a, l === old ? faces : old); g.globalAlpha = 1;
    };
  }
  again() { this.kept = null; super.again(); }      // also on a screen that isn't open now, in the size it had: nobody draws it again when that screen comes back (#196)
  size() {
    const w = this.wide = this.el.clientWidth || this.wide || 360, r = window.devicePixelRatio || 1, h = this.faces === null ? w * (this.small ? 1.12 : 1.02) : this.high = this.el.clientHeight || this.high || 365;
    if (this.el.width !== Math.round(w * r) || this.el.height !== Math.round(h * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    if (this.faces !== null) {
      const key = [w, h, this.faces, document.documentElement.dir].join(); if (this.sat !== key) { this.sat = key; this.seat = place(w, h, this.faces, this.free()); }
      const { seat } = this; this.s = seat.s * r; this.ox = seat.ox * r; this.oy = seat.oy * r; return;
    }
    this.s = this.el.width / (this.small ? 5.5 : 10.44); this.ox = this.el.width / 2; this.oy = this.el.height * (this.small ? .5 : .445);
  }
  at([x, y, z]) { return [this.ox + (x - z) * C30 * this.s, this.oy + ((x + z) / 2 - y) * this.s]; }
  /** The middle of a tile, in space; a hidden one's: on its floating face */
  middle(ids) { const n = SPIN[ids[0]], far = hidden(ids[0]) ? 1.5 + OUT : 1.5; return [0, 1, 2].map(i => (n[i] ? n[i] * far : ids.reduce((v, id) => v + PLACE[id][i], 0) / ids.length)); }
  /** A sign while its layer turns (#276): where its tile is now, and how much of it is seen: less the more the tile looks away, nothing behind the cube. */
  riding(ids, { axis, layers, angle }) {
    const on = layers.includes(PLACE[ids[0]][axis]), [a, b] = [(axis + 1) % 3, (axis + 2) % 3], turn = ([...v], by) => { const c = Math.cos(by), s = Math.sin(by), x = v[a], y = v[b]; v[a] = x * c - y * s; v[b] = x * s + y * c; return v; };
    const far = SPIN[ids[0]], n = on ? turn(far, angle) : far, at = [0, 1, 2].map(i => (far[i] ? far[i] * 1.5 : ids.reduce((v, id) => v + PLACE[id][i], 0) / ids.length)), p = on ? turn(at, angle) : at, looks = (n[0] + n[1] + n[2]) / Math.sqrt(3); if (looks <= 0) return { p, alpha: 0 };
    const inside = q => q.every(v => Math.abs(v) < 1.47), among = q => layers.includes(Math.max(-1, Math.min(1, Math.round(q[axis]))));
    for (let t = .1; t < 3; t += .1) { const q = p.map(v => v + t), r = turn(q, -angle); if (inside(q) && !among(q) || inside(r) && among(r)) return { p, alpha: 0 }; }
    return { p, alpha: Math.min(1, looks * 4) };
  }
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
  /** The tiles, and the outlines in the order in which they are drawn. */
  seen(cube, marks) {
    const long = cube.long(), tiles = CELLS.filter(id => !(long[id] < id)).map(id => ({ ids: long[id] ? [id, long[id]] : [id], colour: cube.colours[id] || 'grey' }));
    const M = [...marks].sort((a, b) => (b.colour === 'orange') - (a.colour === 'orange')).map(m => ({ ...m, tiles: m.tiles || tiles.map(t => t.ids).filter(ids => ids.some(id => m.ids.includes(id))) }));      // the pink one first: where two lie in the same place, the first one is seen
    return { tiles, M };
  }
  /** turning: {axis, layers, angle} while a layer turns */
  show(cube, marks = [], turning) {
    this.last = [cube, marks, turning];
    const S = scene(); if (!S) return;                                // no picture to be had now: what was drawn last stays
    this.size();
    const { width: w, height: h } = this.el, g = this.g, faces = this.faces ?? 'LBD', { tiles, M } = this.seen(cube, marks);
    const layer = draw => { S.start(w, h, this.s, this.ox, this.oy); draw(); g.drawImage(S.el, 0, 0, w, h, 0, 0, w, h); };
    g.clearRect(0, 0, w, h);
    if (!this.small) {                                                // the floating faces are drawn once and kept, only their outlines come anew; while a layer turns they wait, pale and without outlines
      const key = JSON.stringify([w, h, tiles, faces, this.s, this.ox, this.oy]);
      if (this.kept?.key !== key) { const el = this.kept?.el || document.createElement('canvas'); el.width = w; el.height = h; S.start(w, h, this.s, this.ox, this.oy); floating(S, tiles, faces); el.getContext('2d').drawImage(S.el, 0, 0, w, h, 0, 0, w, h); this.kept = { key, el }; }
      g.globalAlpha = turning ? .3 : 1; g.drawImage(this.kept.el, 0, 0); g.globalAlpha = 1;
      if (!turning && M.length) layer(() => outlines(S, M, faces));
    }
    layer(() => solid(S, tiles, M, turning));
    if (!turning) for (const a of this.arrows) if (a.axis) body(g, p => this.at(p), a); else arrow(g, a.pts.map(p => this.at(p)), this.s, a);
    if (turning && this.signed) for (const { ids, kind } of this.signs) { const { p, alpha } = this.riding(ids, turning); if (alpha) badge(g, this.at(p), kind, this.s * .25, alpha); }
    if (!turning) for (const { ids, kind, number, colour } of this.signs) if ((this.signed || number !== undefined) && (!hidden(ids[0]) || faces.includes(ids[0][0]))) { const at = this.at(this.middle(ids)); if (number === undefined) badge(g, at, kind, this.s * .25); else count(g, at, number, this.s * .3, colour); }
    if (!this.small) this.words(faces);
  }
  /** The words beside the faces that are drawn; "front" and "right" only where all stand round the cube. alpha: how much of them is seen; other: on the way to or from these faces, a word that is there too is there all the time. */
  words(faces, alpha = 1, other = null) {
    const named = { left: 'L', back: 'B', bottom: 'D' }, has = (l, t) => (named[t] ? l.includes(named[t]) : l === 'LBD');
    for (const [both, a] of other === null ? [[false, alpha]] : [[false, alpha], [true, alpha < .5 ? 0 : 1]]) { if (!a) continue; this.g.globalAlpha = a; this.names([['left', [-1.5 - OUT, 2.1, 0]], ['back', [0, 2.1, -1.5 - OUT]], ['front', [-2.2, -2.52, 1.5]], ['right', [1.5, -2.52, -2.2]], ['bottom', [2.75, -1.5 - OUT, .55]]].filter(([t]) => has(faces, t) && (other === null || has(other, t) === both)).map(([t, p]) => [T(t), p]), Math.min(.37 * this.s, 15 * (window.devicePixelRatio || 1))); }
    this.g.globalAlpha = 1;
  }
  /** The arrow of this move, or these arrows, grow on the cube; they stay until this.arrows is emptied. */
  grow(cube, marks, move, ms) { return this.growing(cube, marks, Array.isArray(move) ? move : arrowsOf(move), ms); }
  /** Plays moves one after the other from `cube`; the outlines go with their tiles, but not one that is still. Resolves true when it reached the end. */
  async play(cube, moves, marks = [], speed = 1) {
    const run = ++this.run; let c = cube.copy();
    for (const m of moves) {
      const [axis, layers, k] = spec(m), angle = quarters(m) * Math.PI / 2, ms = (k === 2 ? PACE.halfTurn : PACE.turn) / speed, over = this.clock(ms); let sound = 'xyz'.includes(m[0]) ? null : this.sound; sound?.slide(ms / this.rate);      // none when the whole cube is turned
      for (let f = 0; f < 1;) { f = over(); if (run !== this.run) { sound?.stop(); return false; } if (sound && f >= CLICK_AT) { sound.click(this.rate >= PACE.fast); sound = null; } this.show(c, marks, { axis, layers, angle: angle * (f * f * (3 - 2 * f)) }); if (f < 1) await this.next(); }
      c = c.copy().turn(m); this.signs = carried(this.signs, m, c); marks = marks.map(x => (x.still ? x : { ...x, ids: x.ids.map(id => carry(m)[id]), tiles: x.tiles?.map(t => t.map(id => carry(m)[id])) })); this.show(c, marks); await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate)); if (run !== this.run) return false;
    }
    return true;
  }
}
/** A number at a place of the loop (guide.js numbers), its middle at [x, y] */
function count(g, [x, y], number, r, colour) {
  g.save(); g.translate(x, y); g.beginPath(); g.arc(0, 0, 1.2 * r, 0, 7); g.fillStyle = '#fff'; g.fill(); g.beginPath(); g.arc(0, 0, r, 0, 7); g.strokeStyle = { orange: PINK, cyan: '#00c3f5' }[colour] || '#1a1a1a'; g.lineWidth = (colour ? .26 : .14) * r; g.stroke();
  g.fillStyle = '#1a1a1a'; g.font = `700 ${1.35 * r}px system-ui, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.direction = 'ltr'; g.fillText(number, 0, .08 * r); g.restore();
}
/** Any 54 colours, not a real cube yet: for the drawing */
export const painted = (colours, tiles = []) => new Cube(colours, tiles);
