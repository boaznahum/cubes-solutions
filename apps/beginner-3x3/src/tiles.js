// The face of a cube without stickers, in a photo: there is no net of black lines, only nine flat squares of colour with a narrow gap between them.
// photos.js asks here when it finds no net. An image is {data, w, h}: RGBA. The corners of a face: top left, top right, bottom right, bottom left.
import { hullOf, inOrder, maker } from '../../shared/shape.js';

const LINEAR = Float32Array.from({ length: 256 }, (_, v) => (v / 255 <= .04045 ? v / 255 / 12.92 : ((v / 255 + .055) / 1.055) ** 2.4)), root = t => (t > .008856 ? Math.cbrt(t) : 7.787 * t + 16 / 116);
/** A small copy of the photo, `size` points long, as lightness (half: shadows) and two colour numbers. */
function small({ data, w, h }, size) {
  const step = Math.max(1, Math.round(Math.max(w, h) / size)), W = Math.floor(w / step), H = Math.floor(h / step), v = new Float32Array(W * H * 3), n = step * step;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    let r = 0, g = 0, b = 0;
    for (let j = 0; j < step; j++) for (let i = 0; i < step; i++) { const a = ((y * step + j) * w + x * step + i) * 4; r += LINEAR[data[a]]; g += LINEAR[data[a + 1]]; b += LINEAR[data[a + 2]]; }
    r /= n; g /= n; b /= n;
    const X = root((.4124 * r + .3576 * g + .1805 * b) / .9505), Y = root(.2126 * r + .7152 * g + .0722 * b), Z = root((.0193 * r + .1192 * g + .9505 * b) / 1.089), k = (y * W + x) * 3;
    v[k] = (116 * Y - 16) * .5; v[k + 1] = 500 * (X - Y); v[k + 2] = 200 * (Y - Z);
  }
  return { v, W, H, step };
}
const far = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]), mean = a => a.reduce((s, v) => s + v, 0) / a.length;

/** Flat patches of one colour that could be a square of the cube: {x, y, side, turn}. */
function patches({ v, W, H }) {
  const out = [], step = new Float32Array(W * H).fill(99);                // how fast the colour changes at each point
  for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) {
    let s = 0; const k = (y * W + x) * 3;
    for (let c = 0; c < 3; c++) s += (v[k + 3 + c] - v[k - 3 + c]) ** 2 + (v[k + W * 3 + c] - v[k - W * 3 + c]) ** 2;
    step[y * W + x] = Math.sqrt(s);
  }
  const least = Math.min(W, H) * .038, most = Math.min(W, H) * .32;
  for (const limit of [3, 5, 8, 12]) {
    const seen = new Uint8Array(W * H);
    for (let i = 0; i < W * H; i++) {
      if (seen[i] || step[i] > limit) continue;
      const q = [i]; seen[i] = 1;
      for (let k = 0; k < q.length; k++) for (const n of [q[k] - 1, q[k] + 1, q[k] - W, q[k] + W]) if (!seen[n] && step[n] <= limit) { seen[n] = 1; q.push(n); }
      if (q.length < least * least * .7 || q.length > most * most) continue;
      const hull = hullOf(q.map(p => [p % W + .5, Math.floor(p / W) + .5])); let box = null;                                      // the smallest box round it
      hull.forEach((a, j) => {
        const b = hull[(j + 1) % hull.length], t = Math.atan2(b[1] - a[1], b[0] - a[0]), c = Math.cos(t), s = Math.sin(t), X = hull.map(p => p[0] * c + p[1] * s), Y = hull.map(p => p[1] * c - p[0] * s);
        const [x0, x1, y0, y1] = [Math.min(...X), Math.max(...X), Math.min(...Y), Math.max(...Y)], area = (x1 - x0) * (y1 - y0);
        if (!box || area < box.area) { const m = [(x0 + x1) / 2, (y0 + y1) / 2]; box = { area, w: x1 - x0, h: y1 - y0, x: m[0] * c - m[1] * s, y: m[0] * s + m[1] * c, turn: t }; }
      });
      if (!box || Math.min(box.w, box.h) < least || Math.max(box.w, box.h) > most || Math.min(box.w, box.h) / Math.max(box.w, box.h) < .72 || q.length / box.area < .68) continue;
      out.push({ x: box.x, y: box.y, side: Math.max(box.w, box.h), turn: box.turn });
    }
  }
  return out;
}

const INSIDE = [[0, 0], ...[.18, .32, .41].flatMap(t => [[t, 0], [-t, 0], [0, t], [0, -t]]), [.24, .24], [-.24, .24], [.24, -.24], [-.24, -.24]], ALONG = [-.3, -.15, 0, .15, .3];
/** How well nine squares fit there: is each of one colour, is there a dark gap or another colour at each of its four sides? Up to 1. */
function fit({ v, W, H }, q) {
  const on = maker(q), at = (a, b) => { const p = on(a / 3, b / 3), x = Math.floor(p[0]), y = Math.floor(p[1]); if (!(x >= 0 && y >= 0 && x < W && y < H)) return null; const k = (y * W + x) * 3; return [v[k], v[k + 1], v[k + 2]]; };
  const mids = []; let rough = 0;
  for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) {
    const s = INSIDE.map(([i, j]) => at(c + .5 + i, r + .5 + j)); if (s.includes(null)) return -1;
    const m = [0, 1, 2].map(k => s.map(p => p[k]).sort((x, y) => x - y)[s.length >> 1]); mids.push(m);
    rough += mean(s.map(p => Math.min(1, Math.max(0, far(p, m) - 3) / 14))) / 9;
  }
  const gain = [];
  for (let line = 0; line < 4; line++) for (let k = 0; k < 3; k++) for (const across of [true, false]) {
    const put = (a, b) => (across ? at(a, b) : at(b, a)), one = i => mids[across ? k * 3 + i : i * 3 + k], here = [line - 1, line].filter(i => i >= 0 && i < 3).map(one);
    gain.push(mean(ALONG.map(t => {
      const b = k + .5 + t;
      if (here.length === 1) { const p = put(line ? 3.09 : -.09, b); return p ? Math.min(1, far(p, here[0]) / 14) : 0; }
      const dark = Math.min(...[-.05, -.025, 0, .025, .05].map(d => put(line + d, b)[0]));
      return Math.min(1, Math.max(far(...here) / 14, (Math.min(here[0][0], here[1][0]) - dark) / 5));
    })));
  }
  gain.sort((x, y) => x - y);
  return (mean(gain) + mean(gain.slice(0, 8))) / 2 - rough;
}

export const SURE = .5;
/** {q, fit} or null. settle(fit, q): moves the corners as long as the fit gets better. near: corners that the reader has placed. */
export function findTiles(img, settle, near) {
  const fine = small(img, 800), f = q => fit(fine, q), s = fine.step, done = q => { const [t, g] = settle(f, q); return { q: t.map(p => p.map(x => x * s)), fit: g }; };
  if (near) return done(near.map(p => p.map(x => x / s)));
  const rough = small(img, 480), k = rough.step / s, tries = [];
  for (const { x, y, side, turn } of patches(rough)) for (const by of [1.05, 1.15, 1.27]) for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) {
    const p = side * by, X = Math.cos(turn), Y = Math.sin(turn), q = inOrder([[0, 0], [3, 0], [3, 3], [0, 3]].map(([i, j]) => { const a = (i - c - .5) * p, b = (j - r - .5) * p; return [(x + a * X - b * Y) * k, (y + a * Y + b * X) * k]; }));
    tries.push([f(q), q]);
  }
  tries.sort((a, b) => b[0] - a[0]);
  let best = null; const seen = [];
  for (const [g, q] of tries) {
    if (g < 0 || seen.length > 11) break;
    if (seen.some(o => o.every((p, i) => Math.hypot(p[0] - q[i][0], p[1] - q[i][1]) < Math.hypot(q[0][0] - q[1][0], q[0][1] - q[1][1]) * .06))) continue;
    seen.push(q); const t = done(q); if (!best || t.fit > best.fit) best = t; if (best.fit > .8) break;
  }
  return best;
}
