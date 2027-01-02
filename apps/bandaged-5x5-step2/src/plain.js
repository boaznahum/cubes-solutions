// The cube without light, with the simple drawing of every browser: only for a phone that has no WebGL, or has none left (render.js). The same tiles, outlines and places.
import { PLACE, SPIN } from './cube.js';
import { PINK } from '../../shared/marks.js';

const HEX = { Y: '#f2d21b', W: '#f4f4f0', B: '#2f7fd0', G: '#2fa35f', R: '#d8312c', O: '#f08236' }, MARK = { red: '#e8112d', purple: '#a020f0', cyan: '#00b8e6', orange: PINK };
const PALE = Object.fromEntries(Object.entries(HEX).map(([k, h]) => [k + 'pale', '#' + [1, 3, 5].map((i, n) => Math.round(parseInt(h.slice(i, i + 2), 16) * .3 + [150, 149, 143][n] * .7).toString(16).padStart(2, '0')).join('')])), COLOUR = { ...HEX, ...PALE, grey: '#96958f' };
const OUT = 4.6, FLOAT = { L: [-OUT, 0, 0], B: [0, 0, -OUT], D: [0, -OUT, 0] }, AX = [[1, 0, 0], [0, 1, 0], [0, 0, 1]], ORDER = ['red', 'purple', 'cyan', 'orange'];
/** d: the drawing (its 2D canvas g, small: without the hidden faces, the size s of a square, at(): where a point is, quad(): the corners of a tile). tiles, marks, t, faces: as in render.js. */
export function plain(d, tiles, marks, t, faces = 'LBD') {
  const { g } = d, poly = (P, fill, line, width) => { g.beginPath(); P.forEach((p, i) => g[i ? 'lineTo' : 'moveTo'](...d.at(p))); g.closePath(); if (fill) { g.fillStyle = fill; g.fill(); } if (line) { g.strokeStyle = line; g.lineWidth = width * d.s; g.lineJoin = 'round'; g.stroke(); } };
  const sorted = [...marks].sort((a, b) => ORDER.indexOf(a.colour) - ORDER.indexOf(b.colour));
  const outlines = (fits, alpha = 1) => { for (const m of sorted) for (const [a, b] of m.tiles) if (fits(a, m)) { const P = d.quad(a, b, .03, FLOAT[a[0]]); g.globalAlpha = alpha * (m.alpha ?? 1); poly(P, null, '#fff', .34); poly(P, null, MARK[m.colour], .2); g.globalAlpha = alpha; } };
  g.globalAlpha = t ? .3 : 1;
  if (!d.small) for (const n of [...faces].map(f => SPIN[f + '33'])) { const [u, v] = AX.filter((_, i) => !n[i]); poly([[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([i, j]) => n.map((x, k) => x * (2.5 + OUT) + u[k] * i * 2.5 + v[k] * j * 2.5)), '#26262a'); }
  if (!d.small) for (const one of tiles) if (FLOAT[one[0][0]] && faces.includes(one[0][0])) poly(d.quad(one[0], one[1], 0, FLOAT[one[0][0]]), COLOUR[one[2]], '#1f1f1c', .05);
  if (!d.small) outlines(a => FLOAT[a[0]] && faces.includes(a[0]), t ? .3 : 1); g.globalAlpha = 1;
  // the cube: slabs from the far end to the near end, each a closed box with its tiles
  const axis = t ? t.axis : 0, slabs = [];
  for (let l = -2; l < 3; l++) { const m = !!t && t.layers.includes(l), last = slabs[slabs.length - 1]; if (last && last.moves === m) last.to = l; else slabs.push({ from: l, to: l, moves: m }); }
  for (const { from, to, moves } of slabs) {
    const i = (axis + 1) % 3, j = (axis + 2) % 3, cos = Math.cos(moves ? t.angle : 0), sin = Math.sin(moves ? t.angle : 0), rot = p => { const q = p.slice(); q[i] = p[i] * cos - p[j] * sin; q[j] = p[i] * sin + p[j] * cos; return q; };
    const seen = n => rot(n).reduce((s, v) => s + v) > 1e-6, inside = a => PLACE[a][axis] >= from && PLACE[a][axis] <= to;
    for (const n of [...AX, ...AX.map(v => v.map(x => -x))]) if (seen(n)) { const k = n.findIndex(v => v), lo = [-2.5, -2.5, -2.5], hi = [2.5, 2.5, 2.5]; lo[axis] = from - .5; hi[axis] = to + .5; const [u, v] = [0, 1, 2].filter(x => x !== k); poly([[0, 0], [1, 0], [1, 1], [0, 1]].map(([x, y]) => { const p = [0, 0, 0]; p[k] = n[k] > 0 ? hi[k] : lo[k]; p[u] = x ? hi[u] : lo[u]; p[v] = y ? hi[v] : lo[v]; return rot(p); }), '#26262a'); }
    for (const [a, b, colour] of tiles) if (inside(a) && seen(SPIN[a])) poly(d.quad(a, b, 0).map(rot), COLOUR[colour], '#1f1f1c', .05);
    for (const m of sorted) if (t && !m.still) for (const [a, b] of m.tiles) if (inside(a) && seen(SPIN[a])) { const P = d.quad(a, b, .03).map(rot); poly(P, null, '#fff', .34); poly(P, null, MARK[m.colour], .2); }
  }
  outlines((a, m) => !FLOAT[a[0]] && (!t || m.still));
}
