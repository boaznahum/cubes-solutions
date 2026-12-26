// Draws the cube as the guide does: from the front and right, the hidden faces floating next to it, and the guide's outlines.
import { arrow, drawn } from './arrows.js';
import { CELLS, PLACE, SPIN, beside, moved, pieceOf, spec } from './cube.js';
import { isPale } from './guide5.js';
import { pale6 } from './guide6.js';
import { show } from './words.js';

export const HEX = { Y: '#f2d21b', W: '#f4f4f0', B: '#2f7fd0', G: '#2fa35f', R: '#d8312c', O: '#f08236' };
/** The first n points of an arrow; of one with two heads, the middle ones. */
const part = (pts, n) => { const from = pts.both ? Math.floor((pts.length - n) / 2) : 0; return pts.slice(from, from + n); };
const MARK = { red: '#e8112d', purple: '#a020f0', cyan: '#00b8e6', orange: '#f5871f' };
/** A colour that doesn't matter now: mixed with grey, still to be recognized. */
const PALE = Object.fromEntries(Object.entries(HEX).map(([k, h]) => [k, '#' + [1, 3, 5].map((i, n) => Math.round(parseInt(h.slice(i, i + 2), 16) * .3 + [150, 149, 143][n] * .7).toString(16).padStart(2, '0')).join('')]));
const FLOAT = { L: [-4.6, 0, 0], B: [0, 0, -4.6], D: [0, -4.6, 0] };     // the hidden faces float this far out
const C30 = Math.cos(Math.PI / 6), OUT = 4.6, VIEW = [1, 1, 1];
const AX = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
const add = (a, b, k = 1) => a.map((v, i) => v + b[i] * k), dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0);

/** One face, seen straight: row 1 at the top. Around it the colours of the four faces next to it: their middle squares. The tiles that touch it can have any colours (#64). */
export function flat(canvas, cube, f) {
  const w = canvas.clientWidth || 150, r = window.devicePixelRatio || 1, g = canvas.getContext('2d'), long = cube.long(), at = id => [+id[2], +id[1]]; canvas.width = canvas.height = Math.round(w * r);
  const u = canvas.width / 7, box = (x, y, X, Y, colour) => { g.fillStyle = '#1f1f1c'; g.fillRect(x * u, y * u, (X - x) * u, (Y - y) * u); g.fillStyle = colour; const e = u * .05; g.fillRect(x * u + e, y * u + e, (X - x) * u - 2 * e, (Y - y) * u - 2 * e); };
  for (const id of CELLS) if (id[0] === f && !(long[id]?.[0] === f && long[id] < id)) { const [x, y] = at(id), [X, Y] = at(long[id]?.[0] === f ? long[id] : id); box(x, y, X + 1, Y + 1, HEX[cube.colours[id]]); }
  for (const [side, x, y, X, Y] of [['top', 1, .35, 6, .75], ['bottom', 1, 6.25, 6, 6.65], ['left', .35, 1, .75, 6], ['right', 6.25, 1, 6.65, 6]]) box(x, y, X, Y, HEX[cube.colours[beside(f, side)[0][0] + '33']]);
}
export class Drawing {
  constructor(canvas) { this.el = canvas; this.g = canvas.getContext('2d'); this.run = 0; this.pale = null; this.arrows = []; }      // pale: guide5.js, guide6.js

  size() {
    const w = this.el.clientWidth || 360, r = window.devicePixelRatio || 1, h = w * 1.02;
    if (this.el.width !== Math.round(w * r)) { this.el.width = Math.round(w * r); this.el.height = Math.round(h * r); }
    this.s = this.el.width / 17.4; this.ox = this.el.width / 2; this.oy = this.el.height * .445;
  }
  at([x, y, z]) { return [this.ox + (x - z) * C30 * this.s, this.oy + ((x + z) / 2 - y) * this.s]; }
  poly(P, fill, line, width) {
    const g = this.g;
    g.beginPath(); P.forEach((p, i) => g[i ? 'lineTo' : 'moveTo'](...this.at(p))); g.closePath();
    if (fill) { g.fillStyle = fill; g.fill(); }
    if (line) { g.strokeStyle = line; g.lineWidth = width * this.s; g.lineJoin = 'round'; g.stroke(); }
  }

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
      const side = q.map((a, m) => { const b = q[(m + 1) % 4]; return (b[0] - a[0]) * (P[1] - a[1]) - (b[1] - a[1]) * (P[0] - a[0]) > 0; });
      if (side.every(v => v === side[0])) return id;
    }
    return null;
  }
  face(cube, f, off, turn) {                          // stickers of one face (only those that pass `turn`)
    const long = cube.long(), six = this.pale === 'side' || this.pale === 'white', isGrey = id => (six ? pale6(cube, id, this.pale, long) : isPale(cube, id, this.pale));
    for (const id of CELLS) {
      if (id[0] !== f || (long[id] && long[id] < id)) continue;
      const q = turn ? turn(id) : p => p;
      if (q) this.poly(this.quad(id, long[id] || id, 0, off).map(q), (isGrey(id) && (!long[id] || isGrey(long[id])) ? PALE : HEX)[cube.colours[id]], '#1f1f1c', .05);
    }
  }
  /** The outlines of a mark: the tile (or one square: a centre piece), and the other square of its edge piece. rot: while a layer turns, for each square where its corners are (null: not seen here). only: not the other squares of the piece. */
  outline({ place, colour, only }, rot = () => p => p) {
    const ids = place.split(' '), pairs = [[ids[0], ids[1] || ids[0]]];
    if (colour !== 'red' && !only) for (const x of pieceOf(ids[0])) if (x !== ids[0]) pairs.push([x, x]);
    for (const [a, b] of pairs) {
      const q = rot(a), P = q && this.quad(a, b, .03, FLOAT[a[0]]).map(q);
      if (P) { this.poly(P, null, '#fff', .34); this.poly(P, null, MARK[colour], .2); }
    }
  }

  /** marks: [{place: 'F14 F24', colour: 'orange'}]; turning: {axis, layers, angle} while a move goes on: the outlines turn with their layer */
  show(cube, marks = [], turning) {
    this.size();
    const g = this.g;
    g.clearRect(0, 0, this.el.width, this.el.height);
    g.globalAlpha = turning ? .3 : 1;                  // the floating faces wait until the turn is over
    for (const [f, n] of [['L', [-1, 0, 0]], ['B', [0, 0, -1]], ['D', [0, -1, 0]]]) {
      const off = n.map(v => v * OUT), [u, v] = AX.filter((_, i) => !n[i]), c = n.map(v => v * (2.5 + OUT));
      this.poly([[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([i, j]) => add(add(c, u, i * 2.5), v, j * 2.5)), '#26262a');
      this.face(cube, f, off);
    }
    if (turning) for (const m of marks) this.outline(m, id => (FLOAT[id[0]] ? p => p : null));
    g.globalAlpha = 1;
    this.solid(cube, turning, marks);
    if (!turning) for (const c of ['red', 'purple', 'cyan', 'orange']) for (const m of marks) if (m.colour === c) { g.globalAlpha = m.alpha ?? 1; this.outline(m); g.globalAlpha = 1; }
    if (!turning) for (const pts of this.arrows) arrow(g, pts.map(p => this.at(p)), 1.6 * this.s, pts);
    const dark = matchMedia('(prefers-color-scheme: dark)').matches;
    g.fillStyle = dark ? '#b9b7ae' : '#6b6a64'; g.font = `${.62 * this.s}px system-ui, sans-serif`; g.textAlign = 'center';
    for (const [t, p] of [['left', [-7.1, 3.1, -.6]], ['back', [-.6, 3.1, -7.1]], ['front', [-3.7, -4.2, 2.5]], ['right', [2.5, -4.2, -3.7]], ['bottom', [3.2, -7.1, 3.2]]]) g.fillText(show(t), ...this.at(p));
  }
  /** The cube itself: slabs from the far end to the near end, each a closed box. */
  solid(cube, t, marks = []) {
    const axis = t ? t.axis : 0, slabs = [];
    for (let l = -2; l < 3; l++) { const m = !!t && t.layers.includes(l), last = slabs[slabs.length - 1]; if (last && last.moves === m) last.to = l; else slabs.push({ from: l, to: l, moves: m }); }
    for (const { from, to, moves } of slabs) {
      const a = moves ? t.angle : 0, [i, j] = [[1, 2], [2, 0], [0, 1]][axis], cos = Math.cos(a), sin = Math.sin(a);
      const rot = p => { const q = p.slice(); q[i] = p[i] * cos - p[j] * sin; q[j] = p[i] * sin + p[j] * cos; return q; };
      for (const n of [...AX, ...AX.map(v => v.map(x => -x))]) {
        if (dot(rot(n), VIEW) <= 1e-6) continue;
        const k = n.findIndex(v => v), lo = [-2.5, -2.5, -2.5], hi = [2.5, 2.5, 2.5];
        lo[axis] = from - .5; hi[axis] = to + .5;
        const flat = n[k] > 0 ? hi[k] : lo[k], [u, v] = [0, 1, 2].filter(x => x !== k);
        this.poly([[0, 0], [1, 0], [1, 1], [0, 1]].map(([x, y]) => { const p = [0, 0, 0]; p[k] = flat; p[u] = x ? hi[u] : lo[u]; p[v] = y ? hi[v] : lo[v]; return rot(p); }), '#26262a');
        if (Math.abs(flat) === 2.5) this.face(cube, 'FRBLUD'['0,0,1|1,0,0|0,0,-1|-1,0,0|0,1,0|0,-1,0'.split('|').indexOf(n.join())], [0, 0, 0], id => { const p = PLACE[id][axis]; return p >= from && p <= to ? rot : null; });
      }
      // the outlines on this slab, before the nearer slabs cover what is behind them
      if (t) for (const m of marks) this.outline(m, id => { const p = PLACE[id][axis], back = (FLOAT[id[0]] || [0, 0, 0]).map(v => -v); const go = m.still ? v => v : rot; return p >= from && p <= to && dot(go(SPIN[id]), VIEW) > 1e-6 ? q => go(add(q, back)) : null; });      // (still: a place that its layer doesn't take along, #75)
    }
  }
  stop() { this.run++; }
  rate = 1;                                                           // 3: everything that moves goes three times as fast, also what has begun
  /** How much of ms is over, 0 to 1. */
  clock(ms) { let f = 0, t = performance.now(); return () => { const now = performance.now(); f = Math.min(1, f + (now - t) * this.rate / ms); t = now; return f; }; }

  /** Arrows (the kinds in arrows.js) grow on the cube; they stay until this.arrows is emptied. */
  async grow(cube, marks, list, ms) {
    const run = ++this.run, over = this.clock(ms), all = drawn(list);
    for (let f = 0; f < 1;) {
      f = over(); const e = 1 - (1 - f) ** 3;
      this.arrows = all.map(pts => Object.assign(part(pts, Math.max(6, Math.round(pts.length * e))), { both: pts.both, dash: pts.dash })); this.show(cube, marks);
      await new Promise(r => setTimeout(r, 30));
      if (run !== this.run) return false;
    }
    return true;
  }

  /** From the outlines `old` to the outlines `now`: slowly, what is in both stays. Resolves true at the end. */
  async fade(cube, old, now, ms) {
    const run = ++this.run, over = this.clock(ms), not = l => { const has = new Set(l.map(m => m.place + m.colour)); return m => !has.has(m.place + m.colour); };
    const go = old.filter(not(now)), stay = old.filter(m => !go.includes(m)), come = now.filter(not(old));
    for (let f = 0; f < 1;) {
      f = over();
      this.show(cube, [...stay, ...go.map(m => ({ ...m, alpha: 1 - f })), ...come.map(m => ({ ...m, alpha: f }))]);
      await new Promise(r => setTimeout(r, 30));
      if (run !== this.run) return false;
    }
    return true;
  }

  /** The outlines of one colour flash, the others stay: three times at least, and until `until` is over. While still() they don't flash. */
  async flash(cube, marks, colour, until, still = () => false) {
    const run = ++this.run, TIME = 650; let over = false;
    until.then(() => { over = true; });
    this.show(cube, marks);
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) { await until; return run === this.run; }
    for (let k = 0; k < 3 || !over; k++) for (let f = 0, t0 = performance.now(); f < 1;) {
      f = Math.min(1, (performance.now() - t0) * this.rate / TIME);
      const alpha = still() ? 1 : .5 + .5 * Math.cos(f * 2 * Math.PI);
      this.show(cube, marks.map(m => (m.colour === colour ? { ...m, alpha } : m)));
      await new Promise(r => setTimeout(r, 30));
      if (run !== this.run) return false;
    }
    return true;
  }

  /** Plays moves one after the other from `cube`; the marks go with their tiles. Resolves true when it reached the end. */
  async play(cube, moves, marks = []) {
    const run = ++this.run;
    let c = cube.copy();
    for (const m of moves) {
      const [axis, layers, k] = spec(m), angle = (k === 3 ? -1 : k) * Math.PI / 2, over = this.clock(k === 2 ? 1300 : 850);
      while (true) {
        const f = over();
        if (run !== this.run) return false;
        this.show(c, marks, { axis, layers, angle: angle * (f * f * (3 - 2 * f)) });
        if (f === 1) break;
        await new Promise(r => setTimeout(r, 16));
      }
      c = c.copy().turn(m); marks = marks.map(x => (x.still ? x : { ...x, place: moved(x.place, m) }));
      this.show(c, marks);
      await new Promise(r => setTimeout(r, 260 / this.rate));
      if (run !== this.run) return false;
    }
    return true;
  }
}
