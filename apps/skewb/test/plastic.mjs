// A stickerless Skewb, found without a hand: the 12 photos of the real one (tools/skewb/photos), each also turned, tilted, smaller, darker, in warm light and with noise; drawn ones in every light; and photos without a face, that must not be "found".
//   node test/plastic.mjs [of each kind, 3] [seed, 4] [all: a line for each photo]
// Found: every corner at most 10 % of a side beside the right one: so far off the fields are still read right (their places are 16 % inside).
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { onto } from '../../shared/shape.js';
import { look, SURE } from '../src/plastic.js';
import { findFace } from '../src/photos.js';
import { SEEN } from './real_scrambled.mjs';
import { KINDS, draw, inverse, random } from './draw_photo.mjs';
const DIR = fileURLToPath(new URL('../../../tools/skewb/photos/', import.meta.url)), N = +process.argv[2] || 3, r = random(+process.argv[3] || 4), all = process.argv[4] === 'all', W = 900, H = 1200; let bad = 0, slow = 0;
const SOLVED = { 'white-front-green-top': [[110, 245], [584, 208], [579, 617], [132, 662]], 'yellow-front-green-top': [[213, 200], [619, 185], [619, 622], [223, 632]], 'blue-front-yellow-top': [[68, 132], [611, 134], [602, 612], [92, 614]], 'green-front-white-top': [[8, 133], [553, 130], [552, 608], [50, 610]], 'red-front-green-top': [[173, 165], [619, 135], [619, 568], [185, 598]], 'orange-front-green-top': [[68, 263], [512, 225], [516, 617], [97, 654]] };
const load = name => ({ w: W, h: H, data: new Uint8ClampedArray(execFileSync('python3', ['-c', `import sys; from PIL import Image, ImageOps; sys.stdout.buffer.write(ImageOps.exif_transpose(Image.open(sys.argv[1])).convert("RGBA").resize((${W}, ${H})).tobytes())`, `${DIR}${name}.jpg`], { maxBuffer: 1e8 })) });
const real = [...Object.entries(SEEN).map(([c, [, ...q]]) => ({ name: `scrambled ${c}`, img: load(`scrambled-${c}`), q: q.map(p => p.map(v => v * W / 1500)) })), ...Object.entries(SOLVED).map(([c, q]) => ({ name: `solved ${c}`, img: load(`solved-${c}`), q: q.map(p => p.map(v => v * W / 620)) }))];
/** The same photo from another place and in another light. */
function other({ img, q }) {
  const a = (r() - .5) * .8, s = .62 + r() * .35, tilt = () => (r() - .5) * .16, to = [[0, 0], [1, 0], [1, 1], [0, 1]].map(([u, v]) => { const x = (u - .5) * W * s, y = (v - .5) * H * s; return [W / 2 + x * Math.cos(a) - y * Math.sin(a) + tilt() * W, H / 2 + x * Math.sin(a) + y * Math.cos(a) + tilt() * H]; });
  const from = inverse(to), data = new Uint8ClampedArray(W * H * 4), light = .35 + r() * .75, lamp = [1, .85 + r() * .15, .55 + r() * .45].map(v => v * light), noise = r() * 9, slope = (r() - .5) * .7, wrap = (v, n) => { v = ((v % (2 * n)) + 2 * n) % (2 * n); return Math.min(n - 1, Math.floor(v < n ? v : 2 * n - v - 1)); };
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const [u, v] = from(x, y), out = u < 0 || v < 0 || u > 1 || v > 1, i = (wrap(out ? x * .12 + 5 : u * W, W * (out ? .12 : 1)) + W * wrap(out ? y * .1 + H * .88 : v * H, H)) * 4, b = (y * W + x) * 4, l = 1 + slope * (x / W - .5); for (let n = 0; n < 3; n++) data[b + n] = img.data[i + n] * lamp[n] * l + (r() - .5) * 2 * noise; data[b + 3] = 255; }
  return { img: { data, w: W, h: H }, q: q.map(p => onto(to, p[0] / W, p[1] / H)) };
}
const off = (got, q) => { const side = q.reduce((s, p, i) => s + Math.hypot(p[0] - q[(i + 1) % 4][0], p[1] - q[(i + 1) % 4][1]), 0) / 4; return Math.min(...[0, 1, 2, 3].map(k => Math.max(...q.map((p, i) => Math.hypot(p[0] - got[(i + k) % 4][0], p[1] - got[(i + k) % 4][1]))))) / side; };
function test(kind, photos, least) {
  let found = 0, wrong = 0; for (const { name, img, q } of photos) { const t0 = performance.now(), f = findFace(img), ms = performance.now() - t0; slow = Math.max(slow, ms); const d = off(f.q, q); if (f.sure) d < .1 ? found++ : wrong++;
    if (all) { const l = look(img); console.log(`   ${name || kind}: ${f.sure ? 'sure' : 'NOT SURE'} ${f.plain ? 'plastic' : ''} ${(100 * d).toFixed(0)} %   plastic: ${l ? `fit ${l.fit.toFixed(2)} low ${l.low.toFixed(2)} ${(100 * off(l.q, q)).toFixed(0)} %; the right place climbs to ${(x => x && `${x.fit.toFixed(2)} low ${x.low.toFixed(2)}`)(look(img, q))}` : 'nothing'}  ${ms.toFixed(0)} ms`); } }
  const ok = found >= least * photos.length && wrong <= .03 * photos.length; if (!ok) bad++; console.log(ok ? 'ok   ' : 'WRONG', `${kind}: ${found} of ${photos.length} found, ${wrong} at a wrong place, the others ask for the dots`);
}
test('the six real photos, scrambled', real.slice(0, 6), 1); test('the real photos, solved (five fields of one colour, only thin seams), two cut by the edge', real.slice(6), .5);
test('scrambled, from other places and in other light', real.slice(0, 6).flatMap(p => Array.from({ length: N }, () => ({ name: p.name, ...other(p) }))), .85);
for (const [kind, make] of Object.entries(KINDS)) if (!kind.includes('lines')) { const o = make(r); test(`drawn, ${kind}`, Array.from({ length: 2 * N }, () => draw(Array.from({ length: 5 }, () => 'WYBGRO'[Math.floor(r() * 6)]), { ...o(), plastic: true }, r)), .6); }
{ let wrong = 0; const n = 4 * N; for (let i = 0; i < n; i++) { const { img } = real[i % 6], data = new Uint8ClampedArray(W * H * 4); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const a = (y * W + x) * 4, b = (Math.floor(H * .87 + y * .13) * W + Math.floor(x * (.4 + .1 * (i % 7)))) * 4; for (let k = 0; k < 4; k++) data[a + k] = img.data[b + k]; } if (findFace({ data, w: W, h: H }).sure) wrong++; } if (wrong) bad++; console.log(wrong ? 'WRONG' : 'ok   ', `only the table: "found" ${wrong} of ${n}`); }
console.log(`the slowest took ${Math.round(slow)} ms`, bad ? `\n${bad} wrong` : '\nall right'); process.exit(bad ? 1 : 0);
