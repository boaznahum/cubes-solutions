// The six photos of the real scrambled Skewb (Boaz, 2026-12-27, tools/skewb/photos/scrambled-*.jpg): what does the app find by itself, and with the four dots, does it read the Skewb that a person sees?
//   node test/real_scrambled.mjs [orders of the photos, 12] [how far beside the corners the dots are, 0.03 of a side]
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { CELLS, Cube } from '../src/cube.js';
import { assemble } from '../src/assemble.js';
import { legal } from '../src/legal.js';
import { findFace, readFace } from '../src/photos.js';
import { random } from './draw_photo.mjs';
const DIR = fileURLToPath(new URL('../../../tools/skewb/photos/', import.meta.url)), W = 620, H = 827, K = W / 1500, N = +process.argv[2] || 12, off = +(process.argv[3] ?? .03), r = random(9);
/** Seen by a person: the centre, then the corners from the top left clockwise, and where they are in a photo 1500 wide. */
export const SEEN = { red: ['RGWWW', [205, 540], [1180, 580], [1160, 1560], [150, 1535]], white: ['WYRWB', [165, 240], [1142, 212], [1215, 1185], [235, 1255]], green: ['GOBGO', [255, 218], [1292, 270], [1258, 1302], [222, 1280]], orange: ['OYORY', [235, 595], [1195, 572], [1238, 1530], [270, 1582]], yellow: ['YYOBR', [398, 302], [1443, 340], [1432, 1378], [378, 1368]], blue: ['BBRGG', [195, 358], [1188, 438], [1135, 1430], [112, 1380]] };
const S = { U: ['UULB', 'UURB', 'UURF', 'UULF'], F: ['FULF', 'FURF', 'FDRF', 'FDLF'], R: ['RURF', 'RURB', 'RDRB', 'RDRF'], B: ['BURB', 'BULB', 'BDLB', 'BDRB'], L: ['LULB', 'LULF', 'LDLF', 'LDLB'], D: ['DDLF', 'DDRF', 'DDRB', 'DDLB'] };
const img = Object.fromEntries(Object.keys(SEEN).map(c => [c, { w: W, h: H, data: new Uint8ClampedArray(execFileSync('python3', ['-c', `import sys; from PIL import Image; sys.stdout.buffer.write(Image.open(sys.argv[1]).convert("RGBA").resize((${W}, ${H})).tobytes())`, `${DIR}scrambled-${c}.jpg`], { maxBuffer: 1e8 })) }]));
const beside = q => q.map(p => { const a = r() * 7, d = r() * off * 1000; return [(p[0] + d * Math.cos(a)) * K, (p[1] + d * Math.sin(a)) * K]; }), turned = (t, k) => t[0] + [0, 1, 2, 3].map(i => t[(i + k) % 4 + 1]).join('');
/** Does this Skewb have just the six faces that a person sees? */
export const fits = c => Object.values(SEEN).every(([t]) => { const f = Object.keys(S).find(f => c.colours[f] === t[0]), got = c.colours[f] + S[f].map(id => c.colours[id]).join(''); return [0, 1, 2, 3].some(k => turned(got, k) === t); });
if (process.argv[1] === fileURLToPath(import.meta.url)) {
let bad = 0; const found = Object.entries(SEEN).map(([c, [, ...q]]) => { const f = findFace(img[c]), d = f.q ? Math.max(...f.q.map(p => Math.min(...q.map(o => Math.hypot(p[0] - o[0] * K, p[1] - o[1] * K))))) / (1000 * K) : 9; return `${c}: ${f.sure ? 'sure' : 'not sure'}, ${d < 9 ? `the corners are at most ${(100 * d).toFixed(0)} % of a side beside` : 'no corners'}`; }); console.log('by itself:\n  ' + found.join('\n  '));
let right = 0, frames = 0, more = 0; const other = {};
for (let k = 0; k < N; k++) {
  const order = Object.keys(SEEN).map(c => [k ? r() : 0, c]).sort((a, b) => a[0] - b[0]).map(x => x[1]), x = assemble(order.map(c => readFace(img[c], beside(SEEN[c].slice(1))))), at = x.error ? -1 : x.cubes.findIndex(fits);
  if (at >= 0) { right++; if (x.cubes.length > 1) more++; if (x.unsures[at].length) frames++; if (!legal(x.cubes[at].colours).ok) other['cannot be'] = 1; if (!k) console.log('the Skewb:', CELLS.map(id => x.cubes[at].colours[id]).join('')); } else { const t = x.error || 'another Skewb'; other[t] = (other[t] || 0) + 1; }
}
console.log(right === N ? 'ok   ' : 'WRONG', `with the four dots, ${N} orders: the Skewb that a person sees ${right}, of them among several ${more}, with orange frames ${frames}`, other); if (right < N) bad++;
process.exit(bad ? 1 : 0);
}
