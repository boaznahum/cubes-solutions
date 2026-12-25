// A photo of one face -> where the face is, and the colour of its 9 squares. (From the bandaged 5x5 app, made for a 3x3.)
// No library, no AI, nothing leaves the phone. An image is {data, w, h}: RGBA, as from a canvas.
// The face is found by its black body: a net of black lines, one connected dark shape, with a bright square in every hole.

const median = a => a.slice().sort((x, y) => x - y)[a.length >> 1];
const mean = a => a.reduce((s, v) => s + v, 0) / a.length;

/** The place of (u, v), each 0..1 across the face, in the photo. q = corners: top left, top right, bottom right, bottom left. */
export function onto(q, u, v) {
  const [a, b, c, d] = q, x1 = b[0] - c[0], x2 = d[0] - c[0], x3 = a[0] - b[0] + c[0] - d[0];
  const y1 = b[1] - c[1], y2 = d[1] - c[1], y3 = a[1] - b[1] + c[1] - d[1];
  const k = x1 * y2 - x2 * y1, g = (x3 * y2 - x2 * y3) / k, h = (x1 * y3 - x3 * y1) / k, w = g * u + h * v + 1;
  return [((b[0] - a[0] + g * b[0]) * u + (d[0] - a[0] + h * d[0]) * v + a[0]) / w,
    ((b[1] - a[1] + g * b[1]) * u + (d[1] - a[1] + h * d[1]) * v + a[1]) / w];
}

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

function hullOf(P) {
  P.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const turn = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
  const half = l => { const o = []; for (const p of l) { while (o.length > 1 && turn(o[o.length - 2], o[o.length - 1], p) <= 0) o.pop(); o.push(p); } o.pop(); return o; };
  return [...half(P), ...half(P.slice().reverse())];
}

/** The 4 corners round a shape: sides are taken away, the cheapest first, until 4 are left. */
function fourSides(hull) {
  const area2 = (a, b, c) => Math.abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]));
  hull = hull.slice();
  while (hull.length > 4) {
    let best = [1e9, -1, null];
    hull.forEach((b, i) => {
      const n = hull.length, a = hull[(i + n - 1) % n], c = hull[(i + 1) % n], d = hull[(i + 2) % n];
      const r = [b[0] - a[0], b[1] - a[1]], s = [c[0] - d[0], c[1] - d[1]], k = r[0] * s[1] - r[1] * s[0];
      if (Math.abs(k) < 1e-9) return;
      const t = ((d[0] - a[0]) * s[1] - (d[1] - a[1]) * s[0]) / k, u = ((d[0] - a[0]) * r[1] - (d[1] - a[1]) * r[0]) / k;
      if (t < 1 || u < 1) return;
      const m = [a[0] + t * r[0], a[1] + t * r[1]], g = area2(b, m, c);
      if (g < best[0]) best = [g, i, m];
    });
    if (best[1] < 0) return null;
    const j = (best[1] + 1) % hull.length;
    hull[best[1]] = best[2];
    hull.splice(j, 1);
  }
  return hull.length === 4 ? hull : null;
}

/** Corners in the order top left, top right, bottom right, bottom left, as the photo shows them. */
function inOrder(q) {
  const m = [mean(q.map(p => p[0])), mean(q.map(p => p[1]))];
  const s = q.slice().sort((a, b) => Math.atan2(a[1] - m[1], a[0] - m[0]) - Math.atan2(b[1] - m[1], b[0] - m[0]));
  const first = s.reduce((k, p, i) => (p[0] + p[1] < s[k][0] + s[k][1] ? i : k), 0);
  return [0, 1, 2, 3].map(i => s[(first + i) % 4]);
}

/** Dark connected shapes big enough to be the cube's black net, as first guesses of the 4 corners. */
function guesses(b) {
  const { v, W, H } = b, out = [], rough = [];
  // the mean brightness round each point: in a shadow the black lines are still darker than what is round them
  const sum = new Float64Array((W + 1) * (H + 1)), R = Math.round(Math.min(W, H) / 7), around = new Float32Array(W * H);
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

/** How well the net fits: at each of the 16 crossings, is it darker than the squares round it? The worst ones count double,
 *  so a net that lies one row beside the cube loses. 0 = nothing, about 0.8 = a clean photo. */
function fit(b, q) {
  const { v, W, H } = b;
  const at = (a, c) => { const p = onto(q, a, c), x = Math.floor(p[0]), y = Math.floor(p[1]); return x >= 0 && y >= 0 && x < W && y < H ? v[y * W + x] : -1; };
  const sq = [];
  let rough = 0;
  for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) {
    const s = [[0, 0], [-.26, -.26], [.26, -.26], [-.26, .26], [.26, .26]].map(([i, j]) => at((c + .5 + i) / 3, (r + .5 + j) / 3));
    if (Math.min(...s) < 0) return -1;
    const m = mean(s);
    sq.push(m); rough += (Math.max(...s) - Math.min(...s)) / Math.max(40, m) / 9;
  }
  const gain = [], edge = i => (i === 0 ? .018 : i === 3 ? .982 : i / 3);
  const probe = (u, v, near) => { const d = at(u, v), m = mean(near.map(([r, c]) => sq[r * 3 + c])); gain.push(d < 0 ? -1 : (m - d) / Math.max(40, m)); };
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
    const near = [];
    for (const [r, c] of [[i - 1, j - 1], [i - 1, j], [i, j - 1], [i, j]]) if (r >= 0 && c >= 0 && r < 3 && c < 3) near.push([r, c]);
    probe(edge(j), edge(i), near);
    // and the middle of each line between two crossings: a 3x3 has few crossings
    if (j < 3) probe((j + .5) / 3, edge(i), near.filter(([, c]) => c === j));
    if (i < 3) probe(edge(j), (i + .5) / 3, near.filter(([r]) => r === i));
  }
  gain.sort((x, y) => x - y);
  return (mean(gain) + mean(gain.slice(0, 8))) / 2 - rough * .5;
}

const WAYS = (() => {
  const w = [];
  for (let k = 0; k < 4; k++) w.push([[k, 1, 0]], [[k, 0, 1]]);
  w.push([0, 1, 2, 3].map(k => [k, 1, 0]), [0, 1, 2, 3].map(k => [k, 0, 1]), [[0, -1, -1], [1, 1, -1], [2, 1, 1], [3, -1, 1]], [[0, 1, -1], [1, 1, 1], [2, -1, 1], [3, -1, -1]]);
  w.push([[0, 0, 1], [1, 0, 1]], [[2, 0, 1], [3, 0, 1]], [[0, 1, 0], [3, 1, 0]], [[1, 1, 0], [2, 1, 0]]);
  return w;
})();

/** Moves the corners a little, as long as the net fits better. */
function settle(b, q) {
  let best = fit(b, q);
  const size = Math.sqrt(Math.abs((q[2][0] - q[0][0]) * (q[3][1] - q[1][1]) - (q[3][0] - q[1][0]) * (q[2][1] - q[0][1])) / 2);
  for (let d = size * .07; d > size * .003; d /= 1.8) for (let n = 0, go = true; go && n < 14; n++) {
    go = false;
    for (const way of WAYS) for (const s of [d, -d]) {
      const t = q.map(p => [...p]);
      for (const [k, x, y] of way) { t[k][0] += x * s; t[k][1] += y * s; }
      const f = fit(b, t);
      if (f > best + 1e-4) { best = f; q = t; go = true; }
    }
  }
  return [q, best];
}

const SURE = .42;
/** A side is a square: seen from above it is about as wide as it is high. A net of the wrong rows is flatter, and loses. */
const flat = q => { const d = (a, b) => Math.hypot(q[a][0] - q[b][0], q[a][1] - q[b][1]), w = d(0, 1) + d(3, 2), h = d(0, 3) + d(1, 2); return Math.max(0, .8 - Math.min(w, h) / Math.max(w, h)); };

/** {q, sure}: the 4 corners of the face in the photo's pixels. sure = false: ask the reader to put the corners right.
 *  near: corners the reader has placed roughly. */
export function findFace(img, near) {
  const b = bright(img), s = b.step;
  const [first, more] = near ? [[near.map(p => [p[0] / s, p[1] / s])], []] : guesses(b);
  const done = q => { const [t, f] = settle(b, q); return [t, f - (near ? 0 : flat(t))]; }, tries = first.map(done);
  // the best few of the rougher guesses, only when the first ones fail
  if (!near && !tries.some(t => t[1] > SURE)) tries.push(...more.map(q => [q, fit(b, q)]).sort((x, y) => y[1] - x[1]).slice(0, 8).map(([q]) => done(q)));
  if (!near && !tries.some(t => t[1] > SURE)) for (const k of [.9, .7, .55, .42]) for (const [dx, dy] of [[0, 0], [.1, 0], [-.1, 0], [0, .12], [0, -.12]]) for (const a of [0, .3, -.3]) {
    const r = Math.min(b.W, b.H) * k / Math.SQRT2, x = b.W * (.5 + dx), y = b.H * (.5 + dy);
    tries.push(done([5, 7, 1, 3].map(i => [x + r * Math.cos(i * Math.PI / 4 + a), y + r * Math.sin(i * Math.PI / 4 + a)])));
  }
  // one row or column beside the best one?
  tries.sort((x, y) => y[1] - x[1]);
  if (!near) for (const [q] of tries.slice(0, 2)) for (const [i, j] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) {
    const t = [[0, 0], [1, 0], [1, 1], [0, 1]].map(([u, v]) => onto(q, u + i / 3, v + j / 3));
    if (fit(b, t) > .1) tries.push(done(t));
  }
  tries.sort((x, y) => y[1] - x[1]);
  if (!tries.length) { const m = Math.min(img.w, img.h) * .35; return { q: [[-m, -m], [m, -m], [m, m], [-m, m]].map(([x, y]) => [img.w / 2 + x, img.h / 2 + y]), sure: false, fit: 0 }; }
  return { q: tries[0][0].map(p => [p[0] * s, p[1] * s]), sure: tries[0][1] > SURE, fit: tries[0][1] };
}

/** The 9 squares, row by row: [red, green, blue] of each. */
export function readFace({ data, w, h }, q) {
  const px = (u, v) => { const [x, y] = onto(q, u, v).map(Math.round); if (!(x >= 0 && y >= 0 && x < w && y < h)) return null; const a = (y * w + x) * 4; return [data[a], data[a + 1], data[a + 2]]; };
  const squares = [];
  for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) {
    const s = [];
    for (let i = -4; i < 5; i++) for (let j = -4; j < 5; j++) { const p = px((c + .5 + i * .06) / 3, (r + .5 + j * .06) / 3); if (p) s.push(p); }
    squares.push(s.length ? [0, 1, 2].map(k => median(s.map(p => p[k]))) : [0, 0, 0]);
  }
  return { squares };
}
