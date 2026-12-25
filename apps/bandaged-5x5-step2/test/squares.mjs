// How often is at least one of the 150 squares read wrong, in which light, and does the app notice? (From step 4 of the guide on, every small square matters.)
//   python3 test/photos.py DIR faces > FACES.json      then   node test/squares.mjs FACES.json [TIMES]      (TIMES: other mixes for each set, when each photo has its own light: 20)
// The light is put on the colours that were read, not on the photos: if a face is still found in it, test/light.mjs tells. "Right" is the cube that is read in the light of the photos.
import fs from 'node:fs';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { assemble } from '../src/assemble.js';
import { kind, UP } from '../src/cube.js';
import { unsure } from '../src/guide34.js';
const [file, times = '20', part] = process.argv.slice(2), all = JSON.parse(fs.readFileSync(file)), PARTS = 4;
const LIGHT = { 'as they are': [1, 1, 1], 'a little warm': [1.05, .95, .75], 'warm lamp': [1.1, .85, .5], 'very warm lamp': [1.15, .75, .33], cold: [.8, .95, 1.2], greenish: [.85, 1.1, .85], dark: [.4, .4, .4], 'dark and warm': [.45, .34, .2], 'too bright': [1.7, 1.7, 1.7] }, NAMES = Object.keys(LIGHT);
if (part === undefined) {
  const run = promisify(execFile), l = (await Promise.all([...Array(PARTS).keys()].map(i => run(process.execPath, [process.argv[1], file, times, String(i)], { maxBuffer: 1e8 })))).flatMap(r => JSON.parse(r.stdout)), pct = (a, b) => `${Math.round(100 * a / b)}%`;
  for (const kind of ['made-up', 'real']) for (const light of [...NAMES, 'each photo its own']) {
    const x = l.filter(r => r.light === light && r.set.startsWith('real') === (kind === 'real')), wrong = x.filter(r => r.off || r.asks); if (!x.length) continue;
    console.log(`${kind.padEnd(8)} ${light.padEnd(19)} ${String(x.length).padStart(4)} times: every square right ${pct(x.length - wrong.length, x.length)}${wrong.length ? `; asks for new photos ${pct(x.filter(r => r.asks).length, x.length)}; 1 to 5 wrong ${pct(x.filter(r => r.off > 0 && r.off < 6).length, x.length)}, more ${pct(x.filter(r => r.off > 5).length, x.length)}; wrong and nothing said ${pct(x.filter(r => r.off && !r.said).length, x.length)}` : ''}`);
  }
  const quiet = l.filter(r => r.off && !r.said), by = quiet.reduce((o, r) => { const k = r.off > 60 ? 'the colours of whole faces changed' : 'only ' + r.kinds; o[k] = (o[k] || 0) + 1; return o; }, {});
  console.log(`wrong and nothing said, ${quiet.length} times: ${Object.entries(by).map(([k, v]) => `${k} ${v}`).join(', ')}; not 25 of each colour in ${quiet.filter(r => r.uneven).length} of them; the 8 long tiles right in ${quiet.filter(r => r.tiles).length}`);
  const good = l.filter(r => !r.off && !r.asks); console.log(`all squares right, and still "some small squares were hard to read": ${good.filter(r => r.said).length} of ${good.length}`); process.exit(0);
}
const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }, back = v => { v = Math.max(0, Math.min(1, v)); return 255 * (v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055); };
let seed = 3 + +part * 1000; const rnd = n => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return Math.floor(((t ^ t >>> 14) >>> 0) / 4294967296 * n); }, out = [];
const under = (f, g) => ({ squares: f.squares.map(q => q.map((v, k) => back(lin(v) * g[k]))), joins: f.joins });
for (const [n, { set, faces }] of all.entries()) {
  if (n % PARTS !== +part) continue; const right = assemble(faces).cube.colours;
  const see = (light, g) => { const r = assemble(faces.map((f, i) => under(f, g[i]))), asks = !!r.error || !!r.badTiles; const wrong = asks ? [] : Object.keys(right).filter(k => right[k] !== r.cube.colours[k]); out.push({ set, light, asks, off: wrong.length, said: !asks && (!r.yellow || !!unsure(r.cube, r.cube.look().every(t => UP.includes(t)))), kinds: [...new Set(wrong.map(kind))].sort().join('+'), uneven: !asks && Object.values(r.counts).some(v => v !== 25), tiles: !asks && r.cube.look().sort().join() === assemble(faces).cube.look().sort().join() }); };
  for (const [light, g] of Object.entries(LIGHT)) see(light, Array(6).fill(g));
  for (let t = 0; t < +times; t++) see('each photo its own', faces.map(() => LIGHT[NAMES[rnd(NAMES.length)]]));
}
console.log(JSON.stringify(out));
