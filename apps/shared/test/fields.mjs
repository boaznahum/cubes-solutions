// The shared photo reader for a face that isn't n x n squares (#140, #149): a Skewb's face, a diamond (the centre, first) and four triangles, drawn; and the colours of six such faces.
//   node apps/shared/test/fields.mjs
// Drawn faces only: the numbers for a real Skewb need photos of one (#130).
import { reader } from '../net.js';
import { colourReader, linear } from '../light.js';
let bad = 0, seed = 5; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: a face of five fields: ${what}`); if (!is) bad++; }, rnd = n => { seed = (seed * 48271) % 2147483647; return seed % n; };
const PLAIN = { Y: [228, 223, 53], W: [220, 218, 216], B: [60, 130, 210], G: [47, 159, 80], R: [189, 47, 69], O: [238, 122, 44] }, CS = Object.keys(PLAIN), W = 480, H = 640, back = v => 255 * (v <= .0031308 ? v * 12.92 : 1.055 * Math.min(1, v) ** (1 / 2.4) - .055);
const FIELDS = [[.5, .5], [.16, .16], [.84, .16], [.84, .84], [.16, .84]], DARK = [];
for (const [k, x, y] of [[1, 0, 0], [2, 1, 0], [3, 1, 1], [4, 0, 1]]) { const to = (u, v) => [x ? 1 - u : u, y ? 1 - v : v]; for (const t of [.125, .25, .375]) DARK.push([...to(t, .5 - t), [0, k]]); DARK.push([...to(.018, .16), [k]], [...to(.16, .018), [k]]); }
DARK.push([.5, .018, [0]], [.982, .5, [0]], [.5, .982, [0]], [.018, .5, [0]]);
const { findFace, readFace } = reader({ fields: FIELDS, dark: DARK, around: 7, spot: .07, worst: 8, points: [4, .015] });
/** A Skewb's face on a wooden table, the corners at q (a parallelogram). */
function drawn(face, q, lamp) {
  const data = new Uint8ClampedArray(W * H * 4), [[x0, y0], [x1, y1], , [x3, y3]] = q, a = x1 - x0, b = x3 - x0, c = y1 - y0, d = y3 - y0, det = a * d - b * c;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const u = (d * (x - x0) - b * (y - y0)) / det, v = (a * (y - y0) - c * (x - x0)) / det, on = u >= 0 && v >= 0 && u < 1 && v < 1, far = Math.abs(u - .5) + Math.abs(v - .5), rim = Math.min(u, v, 1 - u, 1 - v) < .035;
    const field = far < .46 ? 0 : far > .54 && !rim ? (v < .5 ? (u < .5 ? 1 : 2) : u < .5 ? 4 : 3) : -1, rgb = linear(!on ? [168, 154, 134] : field < 0 ? [18, 18, 20] : PLAIN[face[field]]);
    for (let k = 0; k < 3; k++) data[(y * W + x) * 4 + k] = back(rgb[k] * lamp[k]) + rnd(5) - 2; data[(y * W + x) * 4 + 3] = 255;
  }
  return { data, w: W, h: H };
}
const square = (x, y, s, turn, flat = 1) => [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([u, v]) => [x + s * (u * Math.cos(turn) - v * flat * Math.sin(turn)), y + s * (u * Math.sin(turn) + v * flat * Math.cos(turn))]);
const { centres, inLight, NOMINAL } = colourReader({ fields: 5, centre: 0, plain: PLAIN, middle: 2 });
for (const [what, q, lamp] of [['straight', square(240, 320, 150, 0), [1, 1, 1]], ['a little turned', square(230, 300, 140, .2), [1, 1, 1]], ['tilted', square(250, 330, 160, .1, .88), [1, 1, 1]], ['in the dark', square(240, 320, 150, .1), [.16, .16, .16]], ['a warm lamp', square(240, 320, 150, -.1), [1, .8, .5]]]) {
  let found = 0, read = 0, right = 0; const mids = CS.slice().sort(() => rnd(2) - .5), faces = mids.map(m => [m, ...Array.from({ length: 4 }, () => CS[rnd(6)])]), got = [];
  for (const face of faces) {
    const img = drawn(face, q, lamp), g = findFace(img); if (g.sure && q.every(([x, y]) => g.q.some(([a, b]) => Math.hypot(a - x, b - y) < 30))) found++;
    const r = readFace(img, g.q), want = face.map(c => linear(PLAIN[c]).map((v, k) => back(v * lamp[k]))); got.push(r); if (r.squares.length === 5 && r.squares.every((s, i) => s.every((v, k) => Math.abs(v - want[i][k]) < 8))) read++;
  }
  const { centre, lamp: light } = centres(got); got.forEach((f, i) => inLight(f, centre[i], light).forEach((p, k) => { const dist = c => Math.hypot(...p.map((v, j) => v - NOMINAL[c][j])); if (CS.slice().sort((a, b) => dist(a) - dist(b))[0] === faces[i][k]) right++; }));
  ok(found === 6 && read === 6 && centre.join() === mids.join() && right === 30, `${what}: ${found} of 6 faces found, ${read} read, the centres ${centre.join() === mids.join() ? 'right' : 'WRONG'}, ${right} of 30 colours named right`);
}
process.exit(bad ? 1 : 0);
