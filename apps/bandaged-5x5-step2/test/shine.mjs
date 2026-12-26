// The lamp's reflection on the stickers (#139, #134): a white veil over whole stickers of one photo, up to nearly white; and an orange that is nearly red. Is the cube still read right?
//   python3 test/photos.py DIR shine         all real sets and two made-up ones. By hand: node test/shine.mjs A.raw ... F.raw (as light.mjs)
// PART=0..3: every fourth case, so that four can run at once. For each kind: how many right, how many wrong with a word of the page (it doesn't let you start in silence), how many wrong in silence.
// Exit 1: the photos as they are don't give a cube. What comes out for the rest is a measurement, not yet a rule: the fix comes with the shared photo reader (#140).
import fs from 'node:fs';
import { findFace, readFace } from '../src/photos.js';
import { assemble } from '../src/assemble.js';

const LIN = Float64Array.from({ length: 256 }, (_, v) => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }), back = v => { v = Math.max(0, Math.min(1, v)); return 255 * (v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055); };
const load = f => { const b = fs.readFileSync(f); return { data: b.subarray(8), w: b.readUInt32LE(0), h: b.readUInt32LE(4) }; };
const photos = process.argv.slice(2).map(load), PART = process.env.PART, clean = photos.map(p => { const a = findFace(p); return { q: a.q, sure: a.sure, read: readFace(p, a.q) }; }), right = assemble(clean.map(c => c.read));
if (!right.cube || right.bad) { console.log('the photos as they are: no right cube', right.error || right.bad); process.exit(1); }
// where a pixel lies on the face, 0 to 1 each way: the inverse of the net's four corners
function inside(q) {
  const [[x0, y0], [x1, y1], [x2, y2], [x3, y3]] = q, a = x1 - x2, b = x3 - x2, c = x0 - x1 + x2 - x3, d = y1 - y2, e = y3 - y2, f = y0 - y1 + y2 - y3, n = a * e - b * d, g = (c * e - b * f) / n, h = (a * f - c * d) / n;
  const M = [x1 - x0 + g * x1, x3 - x0 + h * x3, x0, y1 - y0 + g * y1, y3 - y0 + h * y3, y0, g, h, 1], [A, B, C, D, E, F, G, H, I] = M;
  const R = [E * I - F * H, C * H - B * I, B * F - C * E, F * G - D * I, A * I - C * G, C * D - A * F, D * H - E * G, B * G - A * H, A * E - B * D];
  return (x, y) => { const w = R[6] * x + R[7] * y + R[8]; return [(R[0] * x + R[1] * y + R[2]) / w, (R[3] * x + R[4] * y + R[5]) / w]; };
}
// what each photo shows, square by square: the colour in the right cube that is nearest to what was read there; taken from the faces that were put together
const seen = clean.map(c => { const cube = right.cube, turn = s => s.map((_, i) => s[(4 - i % 5) * 5 + Math.floor(i / 5)]); let best = [1e9];
  for (const f of 'UDFBRL') { let s = [1, 2, 3, 4, 5].flatMap(r => [1, 2, 3, 4, 5].map(k => cube.colours[f + r + k])); for (let n = 0; n < 4; n++, s = turn(s)) {      // squares of one colour look alike: the spread inside each colour is smallest for the right face
    let d = 0; for (const col of new Set(s)) { const l = c.read.squares.filter((_, i) => s[i] === col), m = [0, 1, 2].map(k => l.reduce((a, v) => a + v[k], 0) / l.length); d += l.reduce((a, v) => a + (v[0] - m[0]) ** 2 + (v[1] - m[1]) ** 2 + (v[2] - m[2]) ** 2, 0); }
    if (d < best[0]) best = [d, s]; } } return best[1]; });
const used = new Set(seen.map(s => s[12])); if (used.size !== 6) { console.log('two photos taken for the same face'); process.exit(1); }
const joinOf = clean.map(c => new Set(c.read.joins.filter(j => j[2] > .75).map(([a, b]) => Math.min(a, b) + ',' + Math.max(a, b))));
/** A copy of photo n with a veil of white over the squares in `on` (g: how strong, linear light, fading to a side), and orange made redder. */
function changed(n, on, g, red) {
  const p = photos[n], data = new Uint8ClampedArray(p.data), at = inside(clean[n].q), q = clean[n].q, xs = q.map(c => c[0]), ys = q.map(c => c[1]), joined = joinOf[n], has = new Set(on);
  const mid = red && seen[n].map((c, i) => (c === 'O' ? clean[n].read.squares[i].map(v => LIN[Math.round(v)]) : null));
  for (let y = Math.max(0, Math.floor(Math.min(...ys))); y < Math.min(p.h, Math.max(...ys)); y++) for (let x = Math.max(0, Math.floor(Math.min(...xs))); x < Math.min(p.w, Math.max(...xs)); x++) {
    const [u, v] = at(x, y); if (!(u >= 0 && v >= 0 && u < 1 && v < 1)) continue;
    const c = Math.floor(u * 5), r = Math.floor(v * 5), i = r * 5 + c, du = u * 5 - c - .5, dv = v * 5 - r - .5, k = (y * p.w + x) * 4;
    const tile = (d, j) => Math.abs(d) < .42 || joined.has(Math.min(i, j) + ',' + Math.max(i, j)), on1 = tile(du, i + Math.sign(du)) && tile(dv, i + 5 * Math.sign(dv));
    if (!on1) continue;
    let l = [LIN[data[k]], LIN[data[k + 1]], LIN[data[k + 2]]];
    if (red && mid[i]) { const s = l[0] / Math.max(.02, mid[i][0]); l = [l[0], (red[1] * mid[i][0] / red[0]) * s, (red[2] * mid[i][0] / red[0]) * s]; }
    if (has.has(i)) { const f = g * (1 - .35 * (du + dv)); l = l.map(v => v + f); }
    for (let j = 0; j < 3; j++) data[k + j] = back(l[j]);
  }
  return { data, w: p.w, h: p.h };
}
const red = [LIN[255], LIN[55], LIN[18]], NAMES = { W: 'white', Y: 'yellow', B: 'blue', G: 'green', R: 'red', O: 'orange' }, patch = (i, n) => { const r = Math.min(3, Math.floor(i / 5)), c = Math.min(3, i % 5), l = [i, ...[0, 1, 5, 6].map(d => r * 5 + c + d).filter(k => k !== i)]; return l.slice(0, n); };
const cases = [];
for (const col of 'WYBGRO') for (const g of [.1, .25, .5]) for (const n of [1, 4]) { const l = seen.flatMap((s, p) => s.map((c, i) => [p, i]).filter(([, i]) => s[i] === col && i !== 12)); if (!l.length) continue;
  for (const k of [.2, .7]) { const [p, i] = l[Math.floor(l.length * k)]; cases.push({ kind: `shine ${g} on ${n === 1 ? 'one' : 'four'}`, col: NAMES[col], make: j => (j === p ? changed(j, patch(i, n), g) : null) }); } }
for (const g of [.1, .25, .5]) seen.forEach((s, p) => cases.push({ kind: `shine ${g} on the middle`, col: NAMES[s[12]], make: j => (j === p ? changed(j, [12], g) : null) }));
cases.push({ kind: 'orange nearly red', col: 'orange', make: j => changed(j, [], 0, red) });
for (const g of [.1, .25]) for (const col of 'RO') { const p = seen.findIndex(s => s.some((c, i) => c === col && i !== 12)), i = seen[p].findIndex((c, i) => c === col && i !== 12); cases.push({ kind: `orange nearly red, shine ${g}`, col: NAMES[col], make: j => changed(j, j === p ? [i] : [], g, red) }); }
for (const [n, c] of cases.entries()) {
  if (PART !== undefined && n % 4 !== +PART) continue;
  let lost = 0; const got = photos.map((_, j) => { const im = c.make(j); if (!im) return clean[j].read; const a = findFace(im); if (!a.sure) lost++; return readFace(im, a.q); }), r = assemble(got);
  const off = r.cube ? Object.keys(right.cube.colours).filter(k => r.cube.colours[k] !== right.cube.colours[k]).length : 25, tiles = r.cube && JSON.stringify(r.cube.look().sort()) === JSON.stringify(right.cube.look().sort());
  const word = r.error || r.bad || r.unsure || lost;
  console.log([c.kind, c.col, !off && tiles && !lost ? 'right' : word ? 'noticed' : 'SILENT', off, r.error || '', lost ? 'face not found' : ''].join('\t'));
}
