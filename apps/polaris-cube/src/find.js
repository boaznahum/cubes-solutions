// Where is the side in a photo? A stickerless Polaris has no black lines, and its white side may lie on a white table. So the side is found by its shape: 20 straight lines where the colour changes, or where a thin seam is (the four rims, the star's eight and the eight between a corner and a leaf), and between them 13 even fields.
// The model for it is apps/skewb/src/plastic.js, which has the lines of a Skewb.
import { maker } from '../../shared/shape.js';

/** The photo made small, about `long` pixels on its longer side: each pixel is the mean of its square. A dark photo is made brighter: `full` is the brightness of its bright places. */
function small({ data, w, h }, long) {
  const s = Math.max(1, Math.max(w, h) / long), W = Math.floor(w / s), H = Math.floor(h / s), px = new Float32Array(W * H * 3), many = new Uint32Array(256);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const x0 = Math.floor(x * s), x1 = Math.max(x0 + 1, Math.floor((x + 1) * s)), y0 = Math.floor(y * s), y1 = Math.max(y0 + 1, Math.floor((y + 1) * s)); let r = 0, g = 0, b = 0, n = 0;
    for (let j = y0; j < y1; j++) for (let i = x0; i < x1; i++) { const a = (j * w + i) * 4; r += data[a]; g += data[a + 1]; b += data[a + 2]; n++; }
    const a = (y * W + x) * 3; px[a] = r / n; px[a + 1] = g / n; px[a + 2] = b / n; many[Math.min(255, Math.floor(Math.max(r, g, b) / n))]++;
  }
  let full = 255; for (let left = W * H * .03; full > 50 && (left -= many[full]) > 0;) full--;
  return { px, W, H, s, full };
}
const A = 24;                                                       // directions of a line, over half a turn
const across = (a, b) => (Math.round(Math.atan2(b[1] - a[1], b[0] - a[0]) / Math.PI * A) % A + A) % A;
/** How much the colour changes across a line of direction k through the pixel (x, y), from 0 to 1. Between two fields of one colour: how much darker or brighter the seam is. Worked out only where it is asked for, and kept. */
function edges({ px, W, H, full }, d, most) {
  const limit = most * full / 230, m = d + 1, maps = Array.from({ length: A }, () => new Float32Array(W * H).fill(-1)), step = maps.map((_, k) => Math.round(Math.cos(k * Math.PI / A) * d) * W * 3 + Math.round(-Math.sin(k * Math.PI / A) * d) * 3);
  return (k, x, y) => {
    if (!(x >= m && y >= m && x < W - m && y < H - m)) return 0;
    const at = y * W + x, map = maps[k]; if (map[at] >= 0) return map[at];
    const c = at * 3, o = step[k]; let far = 0, seam = 0;
    for (let i = 0; i < 3; i++) { const p = px[c + o + i], q = px[c - o + i], f = Math.abs(p - q), s = Math.abs(px[c + i] - (p + q) / 2); if (f > far) far = f; if (s > seam) seam = s; }
    return map[at] = Math.min(1, Math.max(far, 1.5 * seam) / limit);
  };
}
const round = p => { let l = p; const out = []; for (let i = 0; i < 4; i++) { out.push(l); l = l.map(([u, v]) => [1 - v, u]); } return out; }, both = p => [...round(p), ...round(p.map(([u, v]) => [1 - u, v]))];      // the same on all four sides; and seen in a mirror
// The lines: from, to, and the places on them that count. At the star's tips the rim has a hole.
const RIM = [.06, .14, .22, .3, .38, .62, .7, .78, .86, .94];
/** Each line: [[from, to], the places on it that count]. */
export const LINES = [...round([[0, 0], [1, 0]]).map(l => [l, RIM]), ...both([[.3, 0], [.369, .355]]).map(l => [l, [.12, .28, .44, .6, .76]]), ...both([[.494, .06], [.385, .37]]).map(l => [l, [.15, .32, .5, .68, .85]])];
const FEW = LINES.map(([l, ts]) => [l, ts === RIM ? [.1, .25, .38, .62, .75, .9] : [.25, .5, .75]]);
// Inside the fields, near the lines but not on them
const EVEN = [[.5, .5], ...round([[.5, .25]]).flat(), ...round([[.42, .42]]).flat(), ...[[.08, .08], [.22, .08], [.08, .22], [.17, .17], [.28, .28]].flatMap(p => round([p]).flat()), ...[[.4, .06], [.39, .16]].flatMap(p => both([p]).flat())];
/** How strong each of the lines is, how uneven the fields are, and both together. The weakest lines count once more: a side has all of them. */
export function score({ W, H }, e, q, lines = LINES) {
  const at = maker(q), each = lines.map(([[f, t], ts]) => { const a = at(...f), b = at(...t), k = across(a, b); let sum = 0; for (const s of ts) { const [x, y] = at(f[0] + (t[0] - f[0]) * s, f[1] + (t[1] - f[1]) * s); sum += e(k, Math.round(x), Math.round(y)); } return sum / ts.length; });
  let uneven = 0; for (const [u, v] of EVEN) { const p = at(u, v), x = Math.round(p[0]), y = Math.round(p[1]); uneven += x >= 0 && y >= 0 && x < W && y < H ? (e(0, x, y) + e(A / 2, x, y)) / 2 : 1; } uneven /= EVEN.length;
  const rim = each.slice(0, 4), inner = each.slice(4), mean = l => l.reduce((a, c) => a + c, 0) / l.length, low = l => mean([...l].sort((x, y) => x - y).slice(0, l.length >> 2));
  return { fit: (mean(rim) + mean(inner) + (low(rim) + low(inner)) / 2) / 3 - uneven, low: Math.min(...rim), inner: low(inner), uneven };
}
const square = (x, y, r, a) => [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([i, j]) => [x + r * (i * Math.cos(a) - j * Math.sin(a)), y + r * (i * Math.sin(a) + j * Math.cos(a))]);
/** Move the corners, all together, by sides and one by one, as long as it gets better. */
function climb(b, e, q, steps) {
  let best = score(b, e, q).fit; const M = [[0, 1, 2, 3], [0, 1], [1, 2], [2, 3], [3, 0], [0], [1], [2], [3]];
  for (const s of steps) for (let turn = 0, better = true; better && turn < 12; turn++) { better = false;
    for (const m of M) for (const [dx, dy] of [[s, 0], [-s, 0], [0, s], [0, -s]]) { const t = q.map((p, i) => (m.includes(i) ? [p[0] + dx, p[1] + dy] : p)), f = score(b, e, t).fit; if (f > best + 1e-4) { best = f; q = t; better = true; } } }
  return [q, best];
}
/** A side has four rims nearly as long, and corners that are nearly right. */
const shaped = q => { const l = q.map((p, i) => Math.hypot(p[0] - q[(i + 1) % 4][0], p[1] - q[(i + 1) % 4][1])), d = [0, 1].map(i => Math.hypot(q[i][0] - q[i + 2][0], q[i][1] - q[i + 2][1])); return Math.max(...l) / Math.min(...l) < 1.45 && Math.max(...d) / Math.min(...d) < 1.45; };
export const SURE = { fit: .4, low: .15, inner: .15 };
/** {q, fit, low, inner}: the best place for a side, or null. near: the corners that the reader has placed roughly. */
export function look(img, near) {
  const c = small(img, 170), ec = edges(c, 1, 40), f = small(img, 420), ef = edges(f, 2, 40), k = c.s / f.s; let first;
  if (near) first = [near.map(p => p.map(v => v / f.s))];
  else {
    const all = [], low = Math.min(c.W, c.H);
    for (let r = low * .2; r < low * .53; r *= 1.06) for (let i = 0; i < 12; i++) { const a = (i - 6) * Math.PI / 24, m = r * .85, step = Math.max(2, Math.round(r * .06));
      // the points of the lines once for this size and angle, then only moved over the photo
      const at = maker(square(0, 0, r, a)), P = FEW.flatMap(([[s, t], ts]) => { const way = across(at(...s), at(...t)); return ts.map(z => [way, ...at(s[0] + (t[0] - s[0]) * z, s[1] + (t[1] - s[1]) * z), (ts.length > 3 ? .5 / 4 : .5 / 16) / ts.length]); }), way = P.map(p => p[0]), dx = P.map(p => Math.round(p[1])), dy = P.map(p => Math.round(p[2])), part = P.map(p => p[3]), RIMS = 4 * FEW[0][1].length;
      for (let y = Math.round(m); y < c.H - m; y += step) for (let x = Math.round(m); x < c.W - m; x += step) { let sum = 0; let n = 0; for (; n < RIMS; n++) sum += ec(way[n], x + dx[n], y + dy[n]) * part[n]; if (sum < .1) continue;      // nearly no rim: not here
        for (; n < P.length; n++) sum += ec(way[n], x + dx[n], y + dy[n]) * part[n]; all.push([sum, a, x, y, r]); } }
    all.sort((x, y) => y[0] - x[0]); const some = [];                // the best, but not ten times the same place
    for (const t of all.slice(0, 9000)) { if (some.length === 60) break; if (!some.some(o => Math.hypot(o[2] - t[2], o[3] - t[3]) < t[4] * .12 && Math.abs(o[4] - t[4]) < t[4] * .1 && Math.abs(o[1] - t[1]) < .2)) some.push(t); }
    first = some.map(t => climb(c, ec, square(t[2], t[3], t[4], t[1]), [2, 1])).sort((x, y) => y[1] - x[1]).slice(0, 25).map(([q]) => q.map(p => p.map(v => v * k)));
  }
  let best = null, n = 0; for (const q of first) { if (best && (best.fit > .7 || (n >= 7 && sure(best)))) break; n++;   // clearly right: enough; not sure after seven: more of them
    const [t, fit] = climb(f, ef, q, near ? [4, 2, 1] : [6, 3, 1]); if (shaped(t) && (!best || fit > best.fit)) best = { ...score(f, ef, t), q: t }; }
  return best && { ...best, q: best.q.map(p => p.map(v => v * f.s)) };
}
const sure = t => t.fit > SURE.fit && t.low > SURE.low && t.inner > SURE.inner;
/** {q, sure, fit}: the four corners of the side in the photo's pixels. sure = false: the reader puts the corners right. */
export function findFace(img, near) {
  const t = look(img, near); if (t) return { ...t, sure: sure(t) };
  const m = Math.min(img.w, img.h) * .35; return { q: near || square(img.w / 2, img.h / 2, m, 0), sure: false, fit: 0 };
}
