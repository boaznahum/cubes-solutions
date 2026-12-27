// Six photos, each in another strong light (Boaz, issue 108): how often is the cube read right, and is a wrong one ever shown without a word?
//   python3 test/photos.py DIR faces > FACES.json      then   node test/uneven.mjs FACES.json [TIMES]      (TIMES: other mixes for each set: 20; half a minute)
// The light is put on the colours that were read, not on the photos: whether a face is found in it, `test/photos.py DIR uneven` tells.
import { execFile } from 'node:child_process';
import fs from 'node:fs';
import { promisify } from 'node:util';
import { assemble } from '../src/assemble.js';
const [file, times = '20', part] = process.argv.slice(2), PARTS = 4, sets = JSON.parse(fs.readFileSync(file)).filter(x => x.light === 'as it is' && x.set !== 'real/white' && x.truth.light !== 'bright');      // his white cube has moved stickers; "bright": made-up photos with burnt out colours, no light brings them back
const LIGHT = { 'as they are': [1, 1, 1], 'a little warm': [1.05, .95, .75], 'warm lamp': [1.1, .85, .5], 'very warm lamp': [1.15, .75, .33], cold: [.8, .95, 1.2], greenish: [.85, 1.1, .85], dark: [.4, .4, .4], 'dark and warm': [.45, .34, .2], 'too bright': [1.7, 1.7, 1.7] }, NAMES = Object.keys(LIGHT), OWN = 'each photo its own';
if (part === undefined) {
  const run = promisify(execFile), l = (await Promise.all([...Array(PARTS).keys()].map(i => run(process.execPath, [process.argv[1], file, times, String(i)], { maxBuffer: 1e8 })))).flatMap(r => JSON.parse(r.stdout)); let bad = 0;
  for (const real of [false, true]) for (const light of [...NAMES, OWN]) {
    const x = l.filter(r => r.light === light && r.set.startsWith('real') === real), n = k => x.filter(r => r.how === k).length; if (!x.length) continue;
    console.log(`${real ? 'real   ' : 'made-up'} ${light.padEnd(19)} ${String(x.length).padStart(4)} times: right ${(100 * n('right') / x.length).toFixed(0).padStart(3)}%, blamed ${n('blamed')}, asks for new photos ${n('asks')}, another cube ${n('another')}; ${Math.round(x.reduce((s, r) => s + r.ms, 0) / x.length)} ms, longest ${Math.max(...x.map(r => r.ms))}`);
    if (light === 'as they are' && n('right') < x.length) bad++; if (light === OWN && n('right') < .9 * x.length) { bad++; console.log('WRONG: less than 90 of 100'); }
  }
  const an = l.filter(r => r.how === 'another'); console.log(`another cube than the one in the photos: ${an.length} of ${l.length}; squares wrong: ${an.map(r => r.off).sort((a, b) => a - b).join(' ')}`);
  console.log(bad ? 'WRONG' : 'all right'); process.exit(bad ? 1 : 0);
}
const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }, back = v => { v = Math.max(0, Math.min(1, v)); return 255 * (v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055); };
let seed = 3 + +part * 1000; const rnd = n => { seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return Math.floor(((t ^ t >>> 14) >>> 0) / 4294967296 * n); }, out = [];
for (const [n, { set, truth, read }] of sets.entries()) {
  if (n % PARTS !== +part) continue; const faces = read.faces, right = truth.squares || assemble(faces.map(squares => ({ squares }))).cubes[0].colours;
  const see = (light, g) => {
    const t = performance.now(), r = assemble(faces.map((f, i) => ({ squares: f.map(q => q.map((v, k) => back(lin(v) * g[i][k]))) }))), ms = Math.round(performance.now() - t);
    const off = r.cubes?.length ? Math.min(...r.cubes.map(c => Object.keys(right).filter(k => right[k] !== c.colours[k]).length)) : 0;
    out.push({ set, light, ms, off, how: r.error === 'moved' || r.moved ? 'blamed' : r.error || !r.solvable ? 'asks' : off ? 'another' : 'right' });
  };
  for (const [light, g] of Object.entries(LIGHT)) see(light, Array(6).fill(g));
  for (let t = 0; t < +times; t++) see(OWN, faces.map(() => LIGHT[NAMES[rnd(NAMES.length)]]));
}
console.log(JSON.stringify(out));
