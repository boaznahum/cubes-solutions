// The shared photo reader in this app (#140): a drawn face is found, with the right colours, also turned, tilted, in the dark and with a warm lamp; and the way to the nearest cube is the cheapest one.
//   node apps/shared/test/reader.mjs APP
// Quick and without photos. The real sets of photos: test/photos.py of each app.
const { findFace, readFace } = await import(`../../${process.argv[2]}/src/photos.js`), { assign } = await import('../assign.js'), { linear } = await import('../light.js');
let bad = 0, seed = 11; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${process.argv[2]}: ${what}`); if (!is) bad++; }, rnd = n => { seed = (seed * 48271) % 2147483647; return seed % n; };
const COLOURS = [[228, 223, 53], [220, 218, 216], [60, 130, 210], [47, 159, 80], [189, 47, 69], [238, 122, 44]], W = 480, H = 640, back = v => 255 * (v <= .0031308 ? v * 12.92 : 1.055 * Math.min(1, v) ** (1 / 2.4) - .055);
const N = Math.sqrt(readFace({ data: new Uint8ClampedArray(W * H * 4), w: W, h: H }, [[100, 100], [300, 100], [300, 300], [100, 300]]).squares.length);
if (!Number.isInteger(N)) { console.log(`NOT RUN: a face of ${process.argv[2]} is no grid of squares; fields.mjs and its own photo tests look at it`); process.exit(0); }
/** A face with black lines on a wooden table, the corners at q (a parallelogram); lamp: how strong red, green and blue are. */
function drawn(face, q, lamp) {
  const data = new Uint8ClampedArray(W * H * 4), [[x0, y0], [x1, y1], , [x3, y3]] = q, a = x1 - x0, b = x3 - x0, c = y1 - y0, d = y3 - y0, det = a * d - b * c;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const u = (d * (x - x0) - b * (y - y0)) / det, v = (a * (y - y0) - c * (x - x0)) / det, on = u >= 0 && v >= 0 && u < 1 && v < 1, i = Math.floor(u * N), j = Math.floor(v * N), inside = on && Math.abs(u * N - i - .5) < .43 && Math.abs(v * N - j - .5) < .43;
    const rgb = linear(inside ? face[j * N + i] : on ? [18, 18, 20] : [168, 154, 134]); for (let k = 0; k < 3; k++) data[(y * W + x) * 4 + k] = back(rgb[k] * lamp[k]) + rnd(5) - 2; data[(y * W + x) * 4 + 3] = 255;
  }
  return { data, w: W, h: H };
}
const square = (x, y, s, turn, flat = 1) => [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([u, v]) => [x + s * (u * Math.cos(turn) - v * flat * Math.sin(turn)), y + s * (u * Math.sin(turn) + v * flat * Math.cos(turn))]);
for (const [what, q, lamp] of [['straight', square(240, 320, 150, 0), [1, 1, 1]], ['a little turned', square(230, 300, 140, .2), [1, 1, 1]], ['tilted', square(250, 330, 160, .1, .88), [1, 1, 1]], ['in the dark', square(240, 320, 150, .1), [.16, .16, .16]], ['a warm lamp', square(240, 320, 150, -.1), [1, .8, .5]]]) {
  let found = 0, right = 0; const TIMES = 4;
  for (let t = 0; t < TIMES; t++) {
    const face = Array.from({ length: N * N }, () => COLOURS[rnd(6)]), img = drawn(face, q, lamp), got = findFace(img), near = got.sure && q.every(([x, y]) => got.q.some(([a, b]) => Math.hypot(a - x, b - y) < 300 / N * .4));      // less than half a square off: every square is still its own; its colour is checked strictly
    if (!near) continue; found++;
    const want = face.map(c => linear(c).map((v, k) => back(v * lamp[k]))); if (readFace(img, got.q).squares.every((s, i) => s.every((v, k) => Math.abs(v - want[i][k]) < 8))) right++;
  }
  ok(found === TIMES && right === TIMES, `${what}: ${found} of ${TIMES} faces found, ${right} with the colour of all ${N * N} squares`);
}
const perms = l => (l.length < 2 ? [l] : l.flatMap((x, i) => perms([...l.slice(0, i), ...l.slice(i + 1)]).map(p => [x, ...p]))), ALL = perms([0, 1, 2, 3, 4, 5]), cost = (m, p) => p.reduce((s, c, r) => s + m[r][c], 0);
let off = 0; for (let t = 0; t < 200; t++) { const m = Array.from({ length: 6 }, () => Array.from({ length: 6 }, () => rnd(50))), p = assign(m); if (new Set(p).size !== 6 || cost(m, p) !== Math.min(...ALL.map(a => cost(m, a)))) off++; }
ok(!off, `every piece in its place the cheapest way, 200 times${off ? ', NOT ' + off : ''}`);
process.exit(bad ? 1 : 0);
