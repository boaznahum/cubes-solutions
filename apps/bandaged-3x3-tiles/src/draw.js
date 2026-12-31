// The cube in a canvas of the page: drawn flat, until the guide's look.json is there (G1b); then the realistic one takes its place, with the same functions. The hidden faces float beside the cube, as in the other apps.
import { PACE } from './pace.js';
import { T } from './words.js';
import { CELLS, Cube, FACES, PLACE, SPIN, quarters, spec } from './cube.js';
import { PINK, RIM_WHITE } from '../../shared/marks.js';
import { Moving, inside } from '../../shared/drawing.js';

const C30 = Math.cos(Math.PI / 6), OUT = 2.75, GAP = .06, BLACK = '#15171a';
export const PAINT = { W: '#f2f1ec', B: '#1560c0', O: '#ff7a1a', Y: '#e3df1a', G: '#35ab2c', R: '#c8201c', grey: '#a3a19c' };
const turnBy = (p, ax, a) => { const [i, j] = [[1, 2], [2, 0], [0, 1]][ax], q = p.slice(), c = Math.cos(a), s = Math.sin(a); q[i] = p[i] * c - p[j] * s; q[j] = p[i] * s + p[j] * c; return q; };
const seen = n => n[0] + n[1] + n[2] > .01;
/** The corners of a tile on one or two squares, `less` smaller on each side */
function plate(ids, less, lift = 1.5) {
  const n = SPIN[ids[0]], ax = n.findIndex(Boolean), [i, j] = [0, 1, 2].filter(a => a !== ax), of = (k, f) => f(...ids.map(id => PLACE[id][k])), l = .5 - less, at = (a, b) => { const p = [0, 0, 0]; p[ax] = n[ax] * lift; p[i] = a; p[j] = b; return p; };
  const [a, b, c, d] = [of(i, Math.min) - l, of(i, Math.max) + l, of(j, Math.min) - l, of(j, Math.max) + l]; return [at(a, c), at(b, c), at(b, d), at(a, d)];
}
const square = (ax, at) => { const [i, j] = [0, 1, 2].filter(a => a !== ax); return [[-1.5, -1.5], [1.5, -1.5], [1.5, 1.5], [-1.5, 1.5]].map(([a, b]) => { const p = [0, 0, 0]; p[ax] = at; p[i] = a; p[j] = b; return p; }); };

export class Drawing extends Moving {
  /** small: only the cube, without the hidden faces (the pictures in the lists, and by hand) */
  constructor(canvas, small = false) { super(canvas, small, PACE.flash); }
  size() {
    const w = this.wide = this.el.clientWidth || this.wide || 360, r = window.devicePixelRatio || 1, h = w * (this.small ? 1.12 : 1.02);
    if (this.el.width !== Math.round(w * r) || this.el.height !== Math.round(h * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    this.s = this.el.width / (this.small ? 5.5 : 10.44); this.ox = this.el.width / 2; this.oy = this.el.height * (this.small ? .5 : .445);
  }
  at([x, y, z]) { return [this.ox + (x - z) * C30 * this.s, this.oy + ((x + z) / 2 - y) * this.s]; }
  /** The square under a tap (x, y in the canvas's own CSS pixels), or null. The cube itself is in front of the floating faces. */
  squareAt(x, y) {
    const k = this.el.width / this.el.clientWidth;
    for (const back of [false, true]) for (const id of CELLS) if (SPIN[id].some(v => v < 0) === back && !(back && this.small) && inside(plate([id], 0, back ? 1.5 + OUT : 1.5).map(p => this.at(p)), [x * k, y * k])) return id;
    return null;
  }
  shape(pts, fill, round = 0) { const g = this.g; g.beginPath(); pts.forEach((p, i) => g[i ? 'lineTo' : 'moveTo'](...this.at(p))); g.closePath(); g.lineJoin = 'round'; g.fillStyle = fill; g.fill(); if (round) { g.strokeStyle = fill; g.lineWidth = round * this.s; g.stroke(); } }
  frame(pts, colour, wide) { const g = this.g; g.beginPath(); pts.forEach((p, i) => g[i ? 'lineTo' : 'moveTo'](...this.at(p))); g.closePath(); g.lineJoin = 'round'; g.strokeStyle = colour; g.lineWidth = wide * this.s; g.stroke(); }
  /** marks: [{ids, colour: 'orange' (it is pink) or 'cyan', alpha}]: the outlines; two squares of one long tile get one. turning: {axis, layers, angle} */
  show(cube, marks = [], turning) {
    this.last = [cube, marks, turning]; this.size();
    const g = this.g, long = cube.long(), tiles = CELLS.filter(id => !(long[id] < id)).map(id => (long[id] ? [id, long[id]] : [id])), hidden = t => SPIN[t[0]].some(v => v < 0), color = t => PAINT[cube.colours[t[0]]] || PAINT.grey;
    g.clearRect(0, 0, this.el.width, this.el.height);
    const outlined = (move, lift, which) => { for (const m of marks) for (const t of tiles.filter(which)) if (t.some(id => m.ids.includes(id))) { const pts = plate(t, GAP + .02, lift).map(move); g.globalAlpha = m.alpha ?? 1; this.frame(pts, m.colour === 'cyan' ? '#1b1b19' : RIM_WHITE, .2); this.frame(pts, m.colour === 'cyan' ? '#00c3f5' : PINK, .11); g.globalAlpha = 1; } };
    if (!this.small) {
      g.globalAlpha = turning ? .3 : 1; for (const f of 'LBD') { const t = tiles.filter(t => t[0][0] === f), ax = SPIN[f + '22'].findIndex(Boolean); this.shape(square(ax, -1.5 - OUT), BLACK, .06); for (const x of t) this.shape(plate(x, GAP + .05, 1.5 + OUT), color(x), .1); } g.globalAlpha = 1;
      if (!turning) outlined(p => p, 1.5 + OUT, hidden);
      this.names([['left', [-1.5 - OUT, 1.86, -.36]], ['back', [-.36, 1.86, -1.5 - OUT]], ['front', [-2.2, -2.52, 1.5]], ['right', [1.5, -2.52, -2.2]], ['bottom', [2.75, -1.5 - OUT, .55]]].map(([t, p]) => [T(t), p]), .37 * this.s);
    }
    // slabs across the axis of the turn, the furthest first: each is a box, so inside it the faces that look to us never cover each other
    const ax = turning ? turning.axis : 1, whole = !turning || turning.layers.length === 3, slabs = whole ? [[-1, 0, 1]] : [[-1], [0], [1]];
    for (const l of slabs) {
      const on = turning && turning.layers.includes(l[0]), move = p => (on ? turnBy(p, ax, turning.angle) : p), top = l[l.length - 1] + .5;
      if (!whole) this.shape(square(ax, top).map(move), BLACK);
      for (const f of FACES) {
        const n = SPIN[f + '22'], a = n.findIndex(Boolean); if (!seen(move(n)) || !whole && a === ax && n[a] * 1 !== l[0]) continue;
        this.shape(square(a, n[a] * 1.5).map(p => { const q = p.slice(); if (a !== ax) q[ax] = Math.max(l[0] - .5, Math.min(top, q[ax])); return move(q); }), BLACK, .04);
        for (const t of tiles) if (t[0][0] === f && l.includes(PLACE[t[0]][ax])) this.shape(plate(t, GAP + .05).map(move), color(t), .1);
        outlined(move, 1.5, t => t[0][0] === f && l.includes(PLACE[t[0]][ax]));
      }
    }
  }
  /** Plays moves one after the other from `cube`. Resolves true when it reached the end. */
  async play(cube, moves, marks = [], speed = 1) {
    const run = ++this.run; let c = cube.copy();
    for (const m of moves) {
      const [axis, layers, k] = spec(m), angle = quarters(m) * Math.PI / 2, over = this.clock((k === 2 ? PACE.halfTurn : PACE.turn) / speed);
      for (let f = 0; f < 1;) { f = over(); if (run !== this.run) return false; this.show(c, marks, { axis, layers, angle: angle * (f * f * (3 - 2 * f)) }); if (f < 1) await this.next(); }
      c = c.copy().turn(m); this.show(c, marks); await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate)); if (run !== this.run) return false;
    }
    return true;
  }
}
/** Any 54 colours, not a real cube yet: for the drawing */
export const painted = (colours, tiles = []) => new Cube(colours, tiles);
