// A stickerless Skewb has no black lines. Its face is found by its shape: eight straight lines, the four sides and the diamond's four, where the colour changes, and between them five even fields.
// Two fields of one colour have only a thin seam between them, so a faint line counts a little too, and no line has to be strong everywhere.
import { maker } from '../../shared/shape.js';

/** The photo made small, about `long` pixels on its longer side: each pixel is the mean of its square. */
function small({ data, w, h }, long) {
  const s = Math.max(1, Math.max(w, h) / long), W = Math.floor(w / s), H = Math.floor(h / s), px = new Float32Array(W * H * 3);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const x0 = Math.floor(x * s), x1 = Math.max(x0 + 1, Math.floor((x + 1) * s)), y0 = Math.floor(y * s), y1 = Math.max(y0 + 1, Math.floor((y + 1) * s)); let r = 0, g = 0, b = 0, n = 0;
    for (let j = y0; j < y1; j++) for (let i = x0; i < x1; i++) { const a = (j * w + i) * 4; r += data[a]; g += data[a + 1]; b += data[a + 2]; n++; }
    const a = (y * W + x) * 3; px[a] = r / n; px[a + 1] = g / n; px[a + 2] = b / n;
  }
  return { px, W, H, s };
}
const A = 24;                                                       // directions of a line, over half a turn
/** How much the colour changes across a line of direction k through the pixel (x, y), from 0 to 1. Between two fields of one colour: how much darker or brighter the seam is. Worked out only where it is asked for, and kept. */
function edges({ px, W, H }, d, full) {
  const m = d + 1, maps = Array.from({ length: A }, () => new Float32Array(W * H).fill(-1)), step = maps.map((_, k) => Math.round(Math.cos(k * Math.PI / A) * d) * W * 3 + Math.round(-Math.sin(k * Math.PI / A) * d) * 3);
  return (k, x, y) => {
    if (!(x >= m && y >= m && x < W - m && y < H - m)) return 0;
    const at = y * W + x, map = maps[k]; if (map[at] >= 0) return map[at];
    const c = at * 3, o = step[k]; let far = 0, seam = 0;
    for (let i = 0; i < 3; i++) { const p = px[c + o + i], q = px[c - o + i], f = Math.abs(p - q), s = Math.abs(px[c + i] - (p + q) / 2); if (f > far) far = f; if (s > seam) seam = s; }
    return map[at] = Math.min(1, Math.max(far, 1.5 * seam) / full);
  };
}
// The lines on the face: from, to. In the middle of each side is a hole and at the diamond's tips a round end: they are left out.
const SIDES = [[0, 0, 1, 0], [1, 0, 1, 1], [1, 1, 0, 1], [0, 1, 0, 0]], TIPS = [[.5, 0, 1, .5], [1, .5, .5, 1], [.5, 1, 0, .5], [0, .5, .5, 0]];
const RIM = [.07, .17, .27, .37, .63, .73, .83, .93], SEAM = [.2, .3, .4, .5, .6, .7, .8], FEW = [.12, .3, .7, .88], FEWS = [.25, .5, .75];
// Inside the fields, near the lines but not on them
const EVEN = [[.5, .5], [.5, .25], [.75, .5], [.5, .75], [.25, .5], [.35, .35], [.65, .35], [.65, .65], [.35, .65], ...[[.12, .12], [.2, .1], [.1, .2], [.1, .32], [.32, .1]].flatMap(([u, v]) => [[u, v], [1 - u, v], [1 - u, 1 - v], [u, 1 - v]])];
/** How strong each of the eight lines is, and how uneven the fields are. */
function lines(e, q, rim, seam) {
  const each = [], at = maker(q);
  for (const [set, ts] of [[SIDES, rim], [TIPS, seam]]) for (const [u0, v0, u1, v1] of set) {
    const a = at(u0, v0), b = at(u1, v1), k = (Math.round(Math.atan2(b[1] - a[1], b[0] - a[0]) / Math.PI * A) % A + A) % A; let sum = 0;
    for (const t of ts) { const [x, y] = at(u0 + (u1 - u0) * t, v0 + (v1 - v0) * t); sum += e(k, Math.round(x), Math.round(y)); }
    each.push(sum / ts.length);
  }
  return each;
}
function uneven({ W, H }, e, q) {
  let sum = 0; const at = maker(q); for (const [u, v] of EVEN) { const p = at(u, v), x = Math.round(p[0]), y = Math.round(p[1]); sum += x >= 0 && y >= 0 && x < W && y < H ? (e(0, x, y) + e(A / 2, x, y)) / 2 : 1; } return sum / EVEN.length;
}
/** How much a place looks like a face. The weakest lines count once more: a face has all eight. */
export function score(b, e, q, rim = RIM, seam = SEAM) { const each = lines(e, q, rim, seam), mean = each.reduce((a, c) => a + c, 0) / 8, low = [...each].sort((x, y) => x - y); return { fit: (2 * mean + (low[0] + low[1] + low[2]) / 3) / 3 - uneven(b, e, q), low: low[0] }; }
const square = (x, y, r, a) => [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([i, j]) => [x + r * (i * Math.cos(a) - j * Math.sin(a)), y + r * (i * Math.sin(a) + j * Math.cos(a))]);
/** Move the corners, all together, by sides and one by one, as long as it gets better. */
function climb(b, e, q, steps) {
  let best = score(b, e, q).fit; const M = [[0, 1, 2, 3], [0, 1], [1, 2], [2, 3], [3, 0], [0], [1], [2], [3]];
  for (const s of steps) for (let turn = 0, better = true; better && turn < 12; turn++) { better = false;
    for (const m of M) for (const [dx, dy] of [[s, 0], [-s, 0], [0, s], [0, -s]]) { const t = q.map((p, i) => (m.includes(i) ? [p[0] + dx, p[1] + dy] : p)), f = score(b, e, t).fit; if (f > best + 1e-4) { best = f; q = t; better = true; } } }
  return [q, best];
}
/** A face has four sides nearly as long, and corners that are nearly right. */
const shaped = q => { const l = q.map((p, i) => Math.hypot(p[0] - q[(i + 1) % 4][0], p[1] - q[(i + 1) % 4][1])), d = [0, 1].map(i => Math.hypot(q[i][0] - q[i + 2][0], q[i][1] - q[i + 2][1])); return Math.max(...l) / Math.min(...l) < 1.45 && Math.max(...d) / Math.min(...d) < 1.45; };
export const SURE = { fit: .55, low: .2 };
/** {q, fit, low}: the best place for a face without black lines. near: the corners that the reader has placed roughly. */
export function look(img, near) {
  const c = small(img, 170), ec = edges(c, 1, 40), f = small(img, 420), ef = edges(f, 2, 40), k = c.s / f.s; let first;
  if (near) first = [near.map(p => p.map(v => v / f.s))];
  else {
    const all = [], low = Math.min(c.W, c.H);
    for (let r = low * .2; r < low * .53; r *= 1.06) for (let i = 0; i < 12; i++) { const a = (i - 6) * Math.PI / 24, m = r * .85, step = Math.max(2, Math.round(r * .06));
      // the points of the eight lines once for this size and angle, then only moved over the photo
      const q0 = square(0, 0, r, a), at = maker(q0), P = [[SIDES, FEW], [TIPS, FEWS]].flatMap(([set, ts]) => set.flatMap(([u0, v0, u1, v1]) => { const s = at(u0, v0), t = at(u1, v1), way = (Math.round(Math.atan2(t[1] - s[1], t[0] - s[0]) / Math.PI * A) % A + A) % A; return ts.map(k => [way, ...at(u0 + (u1 - u0) * k, v0 + (v1 - v0) * k), 1 / ts.length]); })), way = P.map(p => p[0]), dx = P.map(p => Math.round(p[1])), dy = P.map(p => Math.round(p[2])), part = P.map(p => p[3]);
      for (let y = Math.round(m); y < c.H - m; y += step) for (let x = Math.round(m); x < c.W - m; x += step) { let sum = 0; for (let n = 0; n < P.length; n++) sum += ec(way[n], x + dx[n], y + dy[n]) * part[n]; all.push([sum / 8, a, x, y, r]); } }
    all.sort((x, y) => y[0] - x[0]); const some = [];                // the best, but not ten times the same place
    for (const t of all.slice(0, 9000)) { if (some.length === 90) break; if (!some.some(o => Math.hypot(o[2] - t[2], o[3] - t[3]) < t[4] * .12 && Math.abs(o[4] - t[4]) < t[4] * .1)) some.push(t); }
    first = some.map(t => climb(c, ec, square(t[2], t[3], t[4], t[1]), [2, 1])).sort((x, y) => y[1] - x[1]).slice(0, 50).map(([q]) => q.map(p => p.map(v => v * k)));
  }
  let best = null, n = 0; for (const q of first) { if (best && (best.fit > .8 || (n >= 7 && best.fit > SURE.fit && best.low > SURE.low))) break; n++;   // clearly right: enough; not sure after seven: more of them
    const [t, fit] = climb(f, ef, q, near ? [4, 2, 1] : [6, 3, 1]); if (shaped(t) && (!best || fit > best.fit)) best = { q: t, fit, low: score(f, ef, t).low }; }
  return best && { ...best, q: best.q.map(p => p.map(v => v * f.s)) };
}
/** For the shared reader: a face, or null. */
export const plastic = (img, _, near) => { const t = look(img, near); return t && t.fit > SURE.fit && t.low > SURE.low ? t : null; };
