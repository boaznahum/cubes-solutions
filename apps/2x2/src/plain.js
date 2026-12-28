// A photo of one side of a 2x2 without black edges -> where the side is (#174). The shared reader (apps/shared/net.js) looks for black lines; this cube has none. What it always has:
// a small dark hole in the middle of the side, with a grey screw in it; round it four fields, each of one colour up to its edge; and there the side ends.
// So: every small dark spot may be the middle. Round each one a square is tried in all sizes and turns, and the best ones are moved until they fit.
import { inOrder } from '../../shared/shape.js';
const mean = a => a.reduce((s, v) => s + v, 0) / a.length, clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));

/** A small copy of the photo: red, green, blue and the strongest of them, for each point. */
function small({ data, w, h }, most) {
  const step = Math.max(1, Math.round(Math.max(w, h) / most)), W = Math.floor(w / step), H = Math.floor(h / step), c = new Float32Array(W * H * 3), v = new Float32Array(W * H);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    let r = 0, g = 0, b = 0;
    for (let j = 0; j < step; j++) for (let i = 0; i < step; i++) { const a = ((y * step + j) * w + x * step + i) * 4; r += data[a]; g += data[a + 1]; b += data[a + 2]; }
    const k = y * W + x, n = step * step; c[k * 3] = r / n; c[k * 3 + 1] = g / n; c[k * 3 + 2] = b / n; v[k] = Math.max(r, g, b) / n;
  }
  return { c, v, W, H, step };
}

/** The small dark spots: darker than what is round them, not long, not big. [x, y, size] */
function spots({ v, W, H }) {
  const sum = new Float64Array((W + 1) * (H + 1)), R = Math.round(Math.min(W, H) / 9), out = [];
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) sum[(y + 1) * (W + 1) + x + 1] = v[y * W + x] + sum[y * (W + 1) + x + 1] + sum[(y + 1) * (W + 1) + x] - sum[y * (W + 1) + x];
  const around = (x, y) => { const a = Math.max(0, x - R), b = Math.min(W, x + R + 1), c = Math.max(0, y - R), d = Math.min(H, y + R + 1); return (sum[d * (W + 1) + b] - sum[c * (W + 1) + b] - sum[d * (W + 1) + a] + sum[c * (W + 1) + a]) / (b - a) / (d - c); };
  const share = new Float32Array(W * H); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) share[y * W + x] = v[y * W + x] / Math.max(1, around(x, y));
  for (const part of [.45, .58, .7]) {
    const seen = new Uint8Array(W * H);
    for (let i = 0; i < W * H; i++) {
      if (seen[i] || share[i] >= part) continue;
      const q = [i]; seen[i] = 1; let x0 = W, x1 = 0, y0 = H, y1 = 0, sx = 0, sy = 0;
      for (let k = 0; k < q.length; k++) {
        const p = q[k], x = p % W, y = (p - x) / W; sx += x; sy += y; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y);
        for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { const X = x + dx, Y = y + dy, n = Y * W + X; if (X >= 0 && Y >= 0 && X < W && Y < H && !seen[n] && share[n] < part) { seen[n] = 1; q.push(n); } }
      }
      const a = x1 - x0 + 1, b = y1 - y0 + 1, S = Math.min(W, H);
      if (q.length < 4 || Math.max(a, b) > S * .2) continue;
      for (const [x, y] of [[(x0 + x1) / 2 + .5, (y0 + y1) / 2 + .5], [sx / q.length + .5, sy / q.length + .5]]) if (!out.some(o => Math.hypot(o[0] - x, o[1] - y) < S * .012)) out.push([x, y, Math.max(a, b)]);
    }
  }
  return out;
}

const IN = [.07, .16, .25, .34, .42], ALONG = [.06, .15, .24, .33, .42, .58, .67, .76, .85, .94];
// All places are looked at some hundred thousand times for each photo. So they are laid out once, as (u, v) one after the other, and nothing is made anew while a square is tried.
const flat = l => Float64Array.from(l.flat(9));
const FIELDS = [[0, 0], [1, 0], [0, 1], [1, 1]].map(([a, b]) => flat(IN.flatMap(i => IN.map(j => [a ? 1 - i : i, b ? 1 - j : j])).filter(([u, w]) => Math.hypot(u - .5, w - .5) > .17)));
/** Along each side: a point inside, .035 from the edge, and four outside; and which field is beside it. */
const SIDES = [t => d => [t, -d], t => d => [1 + d, t], t => d => [t, 1 + d], t => d => [-d, t]].map((side, s) => ({ at: flat(ALONG.map(t => [-.035, .02, .045, .075, .1].map(side(t)))), of: ALONG.map(t => [t < .5 ? 0 : 1, t < .5 ? 1 : 3, t < .5 ? 2 : 3, t < .5 ? 0 : 2][s]) }));
const HOLE = flat([[.055, 0], [-.055, 0], [0, .055], [0, -.055]].map(([a, b]) => [[0, 0], [.012, 0], [-.012, 0], [0, .012], [0, -.012]].map(([i, j]) => [.5 + a + i, .5 + b + j])));
/** The four arms of the cross, from the middle of a side inwards: nine points across the line at four places; and the two fields beside each, the one before the line and the one behind it. */
const ARMS = [[0, -1, 0, 1], [1, 0, 1, 3], [0, 1, 2, 3], [-1, 0, 0, 2]].map(([a, b, one, two]) => ({ one, two, at: flat([.09, .16, .23, .3].map(t => [-.09, -.06, -.035, -.02, 0, .02, .035, .06, .09].map(d => (a ? [a < 0 ? t : 1 - t, .5 + d] : [.5 + d, b < 0 ? t : 1 - t])))) }));
const middles = [0, 1, 2, 3].map(() => new Float64Array(3)), strong = new Float64Array(4), one = new Float64Array(4), end = new Float64Array(4), cross = new Float64Array(4), spot = new Int32Array(25), row = new Float64Array(25), nine = new Int32Array(9), line9 = new Float64Array(9);
const low = a => ((a[0] + a[1] + a[2] + a[3]) / 4 + Math.min(a[0], a[1], a[2], a[3])) / 2;

/** How well a square fits: the sum that is made as big as possible, or null when it isn't all in the photo.
 *  least: a sum that isn't better than this is of no use. As soon as that is sure the work ends, and the answer is -1.   whole: all the parts, 0 to 1 each */
function fit({ c, v, W, H }, q, least = -1, whole = false) {
  const [A, B, C, D] = q, x1 = B[0] - C[0], x2 = D[0] - C[0], x3 = A[0] - B[0] + C[0] - D[0], y1 = B[1] - C[1], y2 = D[1] - C[1], y3 = A[1] - B[1] + C[1] - D[1], z = x1 * y2 - x2 * y1, g = (x3 * y2 - x2 * y3) / z, h = (x1 * y3 - x3 * y1) / z;      // as maker() in shape.js
  const xu = B[0] - A[0] + g * B[0], xv = D[0] - A[0] + h * D[0], yu = B[1] - A[1] + g * B[1], yv = D[1] - A[1] + h * D[1], ax = A[0], ay = A[1];
  const at = (l, i) => { const a = l[i], b = l[i + 1], w = g * a + h * b + 1, x = Math.floor((xu * a + xv * b + ax) / w), y = Math.floor((yu * a + yv * b + ay) / w); return x >= 0 && y >= 0 && x < W && y < H ? y * W + x : -1; };
  const far = (k, m) => { const r = c[k * 3] - m[0], g = c[k * 3 + 1] - m[1], b = c[k * 3 + 2] - m[2], l = (r + g + b) / 3; return Math.sqrt((r - l) * (r - l) + (g - l) * (g - l) + (b - l) * (b - l) + 1.2 * l * l); };      // light and shadow count less than another colour
  for (let f = 0; f < 4; f++) {
    const l = FIELDS[f], n = l.length / 2, m = middles[f];
    for (let i = 0; i < n; i++) if ((spot[i] = at(l, i * 2)) < 0) return null;
    for (let j = 0; j < 3; j++) { for (let i = 0; i < n; i++) { const x = c[spot[i] * 3 + j]; let k = i; while (k > 0 && row[k - 1] > x) { row[k] = row[k - 1]; k--; } row[k] = x; } m[j] = row[n >> 1]; }
    strong[f] = Math.max(m[0], m[1], m[2]);
    const limit = 14 + .13 * strong[f]; let s = 0; for (let i = 0; i < n; i++) s += clamp(1.5 - far(spot[i], m) / limit); one[f] = s / n;
  }
  const bright = (strong[0] + strong[1] + strong[2] + strong[3]) / 4; let all = low(one); if (all + 2.2 <= least) return -1;
  let hole = 0; for (let k = 0; k < 4; k++) { let d = 255; for (let i = 0; i < 5; i++) { const p = at(HOLE, (k * 5 + i) * 2); if (p >= 0 && v[p] < d) d = v[p]; } hole += clamp((.8 - d / Math.max(30, bright)) / .3); } hole /= 4;
  if (all + .6 * hole + 1.6 <= least) return -1;
  for (let s = 0; s < 4; s++) {
    const l = SIDES[s].at; let sum = 0;
    for (let i = 0; i < 10; i++) {
      const f = SIDES[s].of[i], m = middles[f], limit = 9 + .08 * strong[f], a = at(l, i * 10 + 2), b = at(l, i * 10 + 4), d = at(l, i * 10 + 6), e = at(l, i * 10 + 8); if (a < 0 || b < 0 || d < 0 || e < 0) continue;
      const da = far(a, m), db = far(b, m), other = (Math.max(da, db, far(d, m), far(e, m)) + 2 * Math.max(da, db)) / 3;
      sum += clamp(other / limit - .5) * clamp(2 - far(at(l, i * 10), m) / limit);
    }
    end[s] = sum / 10;
  }
  all += low(end); if (all + .6 * hole + .6 <= least) return -1;
  // the cross: between two fields there is a dark line, or their colour changes there and not beside it
  for (let k = 0; k < 4; k++) {
    const { one: f, two: e, at: l } = ARMS[k], m = middles[f], n = middles[e], lm = 14 + .13 * strong[f], ln = 14 + .13 * strong[e], change = clamp(Math.sqrt((m[0] - n[0]) * (m[0] - n[0]) + (m[1] - n[1]) * (m[1] - n[1]) + (m[2] - n[2]) * (m[2] - n[2])) / 40 - .5); let sum = 0;
    for (let t = 0; t < 4; t++) {
      for (let i = 0; i < 9; i++) { nine[i] = at(l, (t * 9 + i) * 2); line9[i] = v[nine[i]]; }
      const side = (line9[1] + line9[7]) / 2, line = clamp(((side - Math.min(line9[2], line9[3], line9[4], line9[5], line9[6])) / Math.max(30, side) - .03) / .06);
      sum += clamp(2 - far(nine[1], m) / lm) * clamp(2 - far(nine[7], n) / ln) * Math.max(line, change);
    }
    cross[k] = sum / 4;
  }
  all = all + .6 * hole + .6 * low(cross);
  return whole ? { all, one: Math.min(...one), end: Math.min(...end), ends: mean([...end]), hole, cross: Math.min(...cross), most: [...one].sort((x, y) => x - y)[1] } : all;
}

const MOVES = (() => { const w = []; for (let k = 0; k < 4; k++) w.push([[k, 1, 0]], [[k, 0, 1]]);
  const four = f => [0, 1, 2, 3].map(f); w.push(four(k => [k, 1, 0]), four(k => [k, 0, 1]), [[0, -1, -1], [1, 1, -1], [2, 1, 1], [3, -1, 1]], [[0, 1, -1], [1, 1, 1], [2, -1, 1], [3, -1, -1]]);
  for (const [a, b] of [[0, 1], [1, 2], [2, 3], [3, 0]]) w.push([[a, 1, 0], [b, 1, 0]], [[a, 0, 1], [b, 0, 1]]); return w; })();
const size = q => Math.sqrt(Math.abs((q[2][0] - q[0][0]) * (q[3][1] - q[1][1]) - (q[3][0] - q[1][0]) * (q[2][1] - q[0][1])) / 2);
function settle(b, q) {
  let best = fit(b, q) ?? -1; const s = size(q);
  for (let d = s * .06; d > s * .004; d /= 1.8) for (let n = 0, go = true; go && n < 12; n++) { go = false;
    for (const way of MOVES) for (const e of [d, -d]) { const t = q.map(p => [...p]); for (const [k, x, y] of way) { t[k][0] += x * e; t[k][1] += y * e; } const f = fit(b, t, best + 1e-4); if (f !== null && f > best + 1e-4) { best = f; q = t; go = true; } } }
  return [q, best];
}
/** A side seen from above is about a square: 0; the more it leans, the higher. */
const bent = q => { const d = q.map((p, k) => Math.hypot(p[0] - q[(k + 1) % 4][0], p[1] - q[(k + 1) % 4][1])), g = [Math.hypot(q[0][0] - q[2][0], q[0][1] - q[2][1]), Math.hypot(q[1][0] - q[3][0], q[1][1] - q[3][1])]; return Math.max(1 - Math.min(...d) / Math.max(...d), 1 - Math.min(...g) / Math.max(...g)); };

/** The four corners round a middle, in 18 turns. */
const TURNED = Array.from({ length: 18 }, (_, a) => [5, 7, 1, 3].map(i => [Math.cos(i * Math.PI / 4 + a * Math.PI / 36), Math.sin(i * Math.PI / 4 + a * Math.PI / 36)]));
/** -> {q, fit, sure, ...} : the best square, or null when there is no dark spot at all. */
export function findPlain(img, near) {
  const b = small(img, 330), S = Math.min(b.W, b.H), tries = [];
  if (near) { const q = near.map(p => p.map(v => v / b.step)); tries.push([q, fit(b, q) ?? -1]); }
  else for (const [x, y, wide] of spots(b)) for (let r = S * .17; r < S * .75; r *= 1.09) {
    if (wide > r * .6) continue;                                      // r: from the middle to a corner
    let best = null; for (let a = 0; a < 18; a++) { const q = TURNED[a].map(([i, j]) => [x + r * i, y + r * j]), f = fit(b, q, best ? best[1] : -1); if (f !== null && (!best || f > best[1])) best = [q, f]; }
    if (best) tries.push(best);
  }
  if (!tries.length) return null;
  tries.sort((x, y) => y[1] - x[1]);
  const done = []; for (const [q] of tries) { if (done.length > 7) break; if (!done.some(([, , o]) => Math.max(...o.map((p, k) => Math.min(...q.map(r => Math.hypot(p[0] - r[0], p[1] - r[1]))))) < size(q) * .06)) done.push([...settle(b, q), q]); }
  const [q, f] = done.sort((x, y) => y[1] - bent(y[0]) - x[1] + bent(x[0]))[0], r = fit(b, q, -1, true), lean = bent(q);
  const perfect = r.one > .97 && r.end > .96 && r.ends > .98;      // a strong light burns the lines between the pieces away: then the rest must fit without a fault (a half turned layer: end .90 at most)
  return { q: inOrder(q).map(p => p.map(v => v * b.step)),      // from the corner at the top left on: how the photo was taken counts, when more than one cube fits
    fit: f, lean, one: r.one, end: r.end, ends: r.ends, hole: r.hole, cross: r.cross, most: r.most, sure: lean < .25 && r.hole > .85 && (perfect || r.one > .55 && r.most > .75 && r.cross > .3 && r.end > .45 && r.ends > .7 && f > 2.55) };
}
