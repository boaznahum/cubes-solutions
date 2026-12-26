// The same six real photos in other light: does the reader still see the cube right?
//   node test/light.mjs A.raw ... F.raw     (raw: width, height as 32-bit little endian, then RGBA; the first line of the output is the photos as they are)
// Exit 1: a light that was read right once is read wrong now. KNOWN: still open ones.
// PART=0..3: every fourth light, so that four can run at once.
import fs from 'node:fs';
import { findFace, readFace } from '../src/photos.js';
import { assemble } from '../src/assemble.js';

const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }, back = v => { v = Math.max(0, Math.min(1, v)); return 255 * (v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055); };
const gain = (r, g, b) => p => [p[0] * r, p[1] * g, p[2] * b];
const LIGHT = {
  'as they are': p => p,
  'phone colours (P3 to sRGB)': p => [1.2249 * p[0] - .2247 * p[1], -.0420 * p[0] + 1.0419 * p[1], -.0197 * p[0] - .0786 * p[1] + 1.0979 * p[2]],
  'a little warm': gain(1.05, .95, .75), 'warm lamp': gain(1.1, .85, .5), 'very warm lamp': gain(1.15, .75, .33),
  'cold': gain(.8, .95, 1.2), 'greenish': gain(.85, 1.1, .85), 'dark': gain(.4, .4, .4), 'dark and warm': gain(.45, .34, .2), 'too bright': gain(1.7, 1.7, 1.7),
};
const load = f => { const b = fs.readFileSync(f); return { data: b.subarray(8), w: b.readUInt32LE(0), h: b.readUInt32LE(4) }; };
const photos = process.argv.slice(2).map(load);
const KNOWN = { 'each photo its own light, 2': 4 };      // still open: so many squares may be wrong there, and only if the page notices them (r.bad)
const PART = process.env.PART;
let right = null, lost = 0, count = -1;
const all = Object.values(LIGHT);
for (const [name, f] of [...Object.entries(LIGHT), ...[1, 2, 3].map(n => ['each photo its own light, ' + n, n])]) {
  if (++count && PART !== undefined && count % 4 !== +PART) continue;      // the photos as they are: always, the others are compared with them
  let sure = 0;
  const got = photos.map((p, i) => {
    const f1 = typeof f === 'number' ? all[(i * f + f + (i > 2)) % all.length] : f, data = new Uint8ClampedArray(p.data);
    for (let i = 0; i < data.length; i += 4) { const c = f1([lin(data[i]), lin(data[i + 1]), lin(data[i + 2])]); for (let k = 0; k < 3; k++) data[i + k] = back(c[k]); }
    const im = { data, w: p.w, h: p.h }, a = findFace(im);
    sure += a.sure;
    return readFace(im, a.q);
  });
  const r = assemble(got);
  right = right || r;
  const off = r.cube ? Object.keys(right.cube.colours).filter(k => r.cube.colours[k] !== right.cube.colours[k]).map(k => k + right.cube.colours[k] + '>' + r.cube.colours[k]) : [];
  if ((off.length || !r.cube || r.bad) && !(r.cube && r.bad >= off.length && off.length <= (KNOWN[name] || 0))) lost++;
  console.log(name.padEnd(29), `found ${sure}/6`, r.error || `bad ${r.bad} badTiles ${r.badTiles} yellow ${r.yellow} squares wrong ${off.length} ${off.slice(0, 12).join(' ')}`);
}
// the same side twice, another side missing: is that said, with the right colours?
if (photos.length === 6 && (PART === undefined || PART === '0')) {
  const got = photos.map(p => readFace(p, findFace(p).q)), sides = got.map((g, i) => assemble(got.map((_, j) => got[j === (i + 1) % 6 ? i : j])));
  console.log('one side twice:', sides.filter(r => r.error === 'twice').length, 'of 6 noticed;', sides.map(r => r.twice + ' for ' + r.missing).join(', '));
}
process.exit(lost ? 1 : 0);
