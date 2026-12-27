// A photo of one face -> where the face is, and the colour of its fields. For every cube with bright stickers and black lines on a square face (#140): what the face looks like comes in as a parameter.
// No library, no AI, nothing leaves the phone. An image is {data, w, h}: RGBA, as from a canvas.
// The face is found by its black body: a net of black lines, one connected dark shape, with a bright field in every hole.

import { fourSides, hullOf, inOrder, onto } from './shape.js';

const median = a => a.slice().sort((x, y) => x - y)[a.length >> 1];
const mean = a => a.reduce((s, v) => s + v, 0) / a.length;

/** Brightness (the strongest of red, green, blue) of a small copy of the photo: black stays dark, every colour is bright. */
function bright({ data, w, h }) {
  const step = Math.max(1, Math.round(Math.max(w, h) / 480)), W = Math.floor(w / step), H = Math.floor(h / step), v = new Float32Array(W * H);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const s = [0, 0, 0];
    for (let j = 0; j < step; j++) for (let i = 0; i < step; i++) { const a = ((y * step + j) * w + x * step + i) * 4; for (let k = 0; k < 3; k++) s[k] += data[a + k]; }
    v[y * W + x] = Math.max(...s) / step / step;
  }
  return { v, W, H, step };
}

/** Dark connected shapes big enough to be the cube's black net, as first guesses of the 4 corners. */
function guesses(b, { around: share }) {
  const { v, W, H } = b, out = [], rough = [];
  // the mean brightness round each point: in a shadow the black lines are still darker than what is round them
  const sum = new Float64Array((W + 1) * (H + 1)), R = Math.round(Math.min(W, H) / share), around = new Float32Array(W * H);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) sum[(y + 1) * (W + 1) + x + 1] = v[y * W + x] + sum[y * (W + 1) + x + 1] + sum[(y + 1) * (W + 1) + x] - sum[y * (W + 1) + x];
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const x0 = Math.max(0, x - R), x1 = Math.min(W, x + R + 1), y0 = Math.max(0, y - R), y1 = Math.min(H, y + R + 1);
    around[y * W + x] = (sum[y1 * (W + 1) + x1] - sum[y0 * (W + 1) + x1] - sum[y1 * (W + 1) + x0] + sum[y0 * (W + 1) + x0]) / (x1 - x0) / (y1 - y0);
  }
  for (const [limit, part] of [[45, 0], [60, 0], [80, 0], [100, 0], [0, .72], [0, .6], [0, .5]]) {
    const dark = i => (part ? v[i] < part * around[i] : v[i] < limit);
    const seen = new Uint8Array(W * H);
    for (let i = 0; i < W * H; i++) {
      if (seen[i] || !dark(i)) continue;
      const q = [i]; seen[i] = 1;
      let x0 = W, x1 = 0, y0 = H, y1 = 0;
      for (let k = 0; k < q.length; k++) {
        const p = q[k], x = p % W, y = (p - x) / W;
        x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y);
        for (const [n, ok] of [[p - 1, x > 0], [p + 1, x < W - 1], [p - W, y > 0], [p + W, y < H - 1]]) if (ok && !seen[n] && dark(n)) { seen[n] = 1; q.push(n); }
      }
      if (Math.min(x1 - x0, y1 - y0) < Math.min(W, H) * .2) continue;
      const pts = q.map(p => [p % W + .5, Math.floor(p / W) + .5]), four = fourSides(hullOf(pts));
      if (four) out.push(inOrder(four));
      // something dark may touch the net (the shadow of a hand): the same without the outermost 2 and 6 in 100 points on each side
      for (const cut of [.02, .06]) for (const a of [0, .15, -.15, .4, -.4, .7]) {
        const X = pts.map(([x, y]) => x * Math.cos(a) + y * Math.sin(a)).sort((x, y) => x - y), Y = pts.map(([x, y]) => y * Math.cos(a) - x * Math.sin(a)).sort((x, y) => x - y);
        const n = pts.length, [l, r, t, u] = [X[Math.floor(n * cut)], X[Math.floor(n * (1 - cut))], Y[Math.floor(n * cut)], Y[Math.floor(n * (1 - cut))]];
        rough.push([[l, t], [r, t], [r, u], [l, u]].map(([x, y]) => [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)]));
      }
    }
  }
  return [out, rough];
}

/** What a face looks like, as places on it from 0 to 1. looks: for each field, the five points that must be bright and alike. reads: the points that its colour is taken from. dark: [across, down, the fields round it], black lines.
 *  An app with other fields than n x n squares gives them itself: fields: [[across, down], ...], their middles, and dark; spot and points are then parts of the whole face. */
function layout({ n = 1, fields, dark, spot, edge: rim, between, points: [half, apart] }) {
  const at = fields ? fields.map(([u, v]) => (i, j) => [u + i, v + j]) : Array.from({ length: n * n }, (_, k) => (i, j) => [(k % n + .5 + i) / n, (Math.floor(k / n) + .5 + j) / n]);
  const looks = at.map(p => [[0, 0], [-spot, -spot], [spot, -spot], [-spot, spot], [spot, spot]].map(([i, j]) => p(i, j)));
  const reads = at.map(p => { const l = []; for (let i = -half; i <= half; i++) for (let j = -half; j <= half; j++) l.push(p(i * apart, j * apart)); return l; });
  if (fields) return { looks, reads, dark };
  const lines = [], edge = i => (i === 0 ? rim : i === n ? 1 - rim : i / n), line = (u, v, near) => lines.push([u, v, near.map(([r, c]) => r * n + c)]);
  for (let i = 0; i <= n; i++) for (let j = 0; j <= n; j++) {
    const near = [];
    for (const [r, c] of [[i - 1, j - 1], [i - 1, j], [i, j - 1], [i, j]]) if (r >= 0 && c >= 0 && r < n && c < n) near.push([r, c]);
    line(edge(j), edge(i), near);
    // and the middle of each line between two crossings, where there are few crossings
    if (between && j < n) line((j + .5) / n, edge(i), near.filter(([, c]) => c === j));
    if (between && i < n) line(edge(j), (i + .5) / n, near.filter(([r]) => r === i));
  }
  return { looks, reads, dark: lines };
}

/** How well the net fits: is each place of a black line darker than the fields round it? The worst ones count double,
 *  so a net that lies one row beside the cube loses. 0 = nothing, about 0.8 = a clean photo. */
function fit(b, q, { looks, dark, worst }) {
  const { v, W, H } = b;
  const at = (a, c) => { const p = onto(q, a, c), x = Math.floor(p[0]), y = Math.floor(p[1]); return x >= 0 && y >= 0 && x < W && y < H ? v[y * W + x] : -1; };
  const sq = [];
  let rough = 0;
  for (const points of looks) {
    const s = points.map(p => at(p[0], p[1]));
    if (Math.min(...s) < 0) return -1;
    const m = mean(s);
    sq.push(m); rough += (Math.max(...s) - Math.min(...s)) / Math.max(40, m) / looks.length;
  }
  const gain = dark.map(([u, v, near]) => { const d = at(u, v), m = mean(near.map(i => sq[i])); return d < 0 ? -1 : (m - d) / Math.max(40, m); });
  gain.sort((x, y) => x - y);
  return (mean(gain) + mean(gain.slice(0, worst))) / 2 - rough * .5;
}

const WAYS = (() => {
  const w = [];
  for (let k = 0; k < 4; k++) w.push([[k, 1, 0]], [[k, 0, 1]]);
  w.push([0, 1, 2, 3].map(k => [k, 1, 0]), [0, 1, 2, 3].map(k => [k, 0, 1]), [[0, -1, -1], [1, 1, -1], [2, 1, 1], [3, -1, 1]], [[0, 1, -1], [1, 1, 1], [2, -1, 1], [3, -1, -1]]);
  w.push([[0, 0, 1], [1, 0, 1]], [[2, 0, 1], [3, 0, 1]], [[0, 1, 0], [3, 1, 0]], [[1, 1, 0], [2, 1, 0]]);
  return w;
})();

/** Moves the corners a little, as long as the net fits better. */
function settle(fits, q) {
  let best = fits(q);
  const size = Math.sqrt(Math.abs((q[2][0] - q[0][0]) * (q[3][1] - q[1][1]) - (q[3][0] - q[1][0]) * (q[2][1] - q[0][1])) / 2);
  for (let d = size * .07; d > size * .003; d /= 1.8) for (let n = 0, go = true; go && n < 14; n++) {
    go = false;
    for (const way of WAYS) for (const s of [d, -d]) {
      const t = q.map(p => [...p]);
      for (const [k, x, y] of way) { t[k][0] += x * s; t[k][1] += y * s; }
      const f = fits(t);
      if (f > best + 1e-4) { best = f; q = t; go = true; }
    }
  }
  return [q, best];
}

const SURE = .42;
/** A side is a square: seen from above it is about as wide as it is high. A net of the wrong rows is flatter, and loses. */
const flat = q => { const d = (a, b) => Math.hypot(q[a][0] - q[b][0], q[a][1] - q[b][1]), w = d(0, 1) + d(3, 2), h = d(0, 3) + d(1, 2); return Math.max(0, .8 - Math.min(w, h) / Math.max(w, h)); };

/** A dark photo as if there had been more light, only to find the face: its brightest places become nearly white. (issue 134) */
function lit({ data, w, h }) {
  const many = new Uint32Array(256); let n = 0; for (let i = 0; i < data.length; i += 44) { many[Math.max(data[i], data[i + 1], data[i + 2])]++; n++; }
  let top = 255; for (let left = n * .02; top > 60 && (left -= many[top]) > 0;) top--;
  if (top >= DIM) return { data, w, h };
  const more = Uint8ClampedArray.from({ length: 256 }, (_, v) => v * 235 / top); return { data: data.map((v, i) => (i % 4 === 3 ? v : more[v])), w, h };
}
const DIM = 170;
/** {q, sure}: the 4 corners of the face in the photo's pixels. sure = false: ask the reader to put the corners right.
 *  near: corners the reader has placed roughly. */
function findFace(grid, photo, near) {
  const img = lit(photo), b = bright(img), s = b.step, { n, noNet } = grid, fits = q => fit(b, q, grid);
  const [first, more] = near ? [[near.map(p => [p[0] / s, p[1] / s])], []] : guesses(b, grid);
  const done = q => { const [t, f] = settle(fits, q); return [t, f - (near ? 0 : flat(t))]; }, tries = first.map(done);
  // no net of black lines? Then perhaps a cube without stickers, if this app knows one
  if (noNet && !tries.some(t => t[1] > SURE)) { const t = noNet(img, settle, near); if (t) return { q: t.q, sure: true, fit: t.fit, plain: true }; }
  // the best few of the rougher guesses, only when the first ones fail
  if (!near && !tries.some(t => t[1] > SURE)) tries.push(...more.map(q => [q, fits(q)]).sort((x, y) => y[1] - x[1]).slice(0, 8).map(([q]) => done(q)));
  if (!near && !tries.some(t => t[1] > SURE)) for (const k of [.9, .7, .55, .42]) for (const [dx, dy] of [[0, 0], [.1, 0], [-.1, 0], [0, .12], [0, -.12]]) for (const a of [0, .3, -.3]) {
    const r = Math.min(b.W, b.H) * k / Math.SQRT2, x = b.W * (.5 + dx), y = b.H * (.5 + dy);
    tries.push(done([5, 7, 1, 3].map(i => [x + r * Math.cos(i * Math.PI / 4 + a), y + r * Math.sin(i * Math.PI / 4 + a)])));
  }
  // one row or column beside the best one?
  tries.sort((x, y) => y[1] - x[1]);
  if (!near && n) for (const [q] of tries.slice(0, 2)) for (const [i, j] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) {
    const t = [[0, 0], [1, 0], [1, 1], [0, 1]].map(([u, v]) => onto(q, u + i / n, v + j / n));
    if (fits(t) > .1) tries.push(done(t));
  }
  tries.sort((x, y) => y[1] - x[1]);
  if (!tries.length) { const m = Math.min(img.w, img.h) * .35; return { q: [[-m, -m], [m, -m], [m, m], [-m, m]].map(([x, y]) => [img.w / 2 + x, img.h / 2 + y]), sure: false, fit: 0 }; }
  return { q: tries[0][0].map(p => [p[0] * s, p[1] * s]), sure: tries[0][1] > SURE, fit: tries[0][1] };
}

/** The fields, squares row by row or in the app's own order: [red, green, blue] of each. With grid.joins also the lines: for each pair of neighbours, how bright the line between them is
 *  (0 = black, 1 = as bright as the squares: one long tile). */
function readFace({ n, reads, joins: lines }, { data, w, h }, q) {
  const px = (u, v) => { const [x, y] = onto(q, u, v).map(Math.round); if (!(x >= 0 && y >= 0 && x < w && y < h)) return null; const a = (y * w + x) * 4; return [data[a], data[a + 1], data[a + 2]]; };
  const squares = [], joins = [];
  for (const points of reads) {
    const s = points.map(p => px(p[0], p[1])).filter(Boolean);
    squares.push(s.length ? [0, 1, 2].map(k => median(s.map(p => p[k]))) : [0, 0, 0]);
  }
  if (!lines) return { squares };
  const v = i => Math.max(...squares[i]);
  for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) for (const [dr, dc] of [[0, 1], [1, 0]]) {
    if (r + dr >= n || c + dc >= n) continue;
    const a = r * n + c, b = a + dr * n + dc, walks = [];            // three short walks across the line: the darkest point of each
    for (const side of [-.12, 0, .12]) {
      let dark = 255;
      for (let t = -.2; t <= .2; t += .04) { const p = px((c + .5 + dc * (.5 + t) + dr * side) / n, (r + .5 + dr * (.5 + t) + dc * side) / n); if (p) dark = Math.min(dark, Math.max(...p)); }
      walks.push(dark);
    }
    joins.push([a, b, median(walks) / Math.max(40, Math.min(v(a), v(b)))]);
  }
  return { squares, joins };
}

/** The reader of one kind of cube: {findFace(img, near), readFace(img, q)}. grid:
 *  n: squares in a row; or fields and dark, see layout. around: the light round a point is the mean of 1/around of the photo. spot: how far from a square's middle its colour is still looked at. edge: how far inside the rim the outer black line is.
 *  worst: so many of the worst crossings count double. between: look at the lines between the crossings too. points: [k, d]: a square's colour is the middle one of (2k+1)² points, d apart. joins: tell which squares are one long tile.
 *  noNet(img, settle, near): finds a face that has no black lines, {q, fit} or null. */
export const reader = given => { const grid = { ...given, ...layout(given) }; return { findFace: (img, near) => findFace(grid, img, near), readFace: (img, q) => readFace(grid, img, q) }; };
