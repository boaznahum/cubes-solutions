// A lamp that shines on some stickers (Boaz, issue 134): is the cube still read right, and is a wrong one ever shown without a word?
//   python3 test/photos.py DIR faces > FACES.json      then   node test/shine.mjs FACES.json [TIMES [ASSEMBLE.js]]      (TIMES: other shines for each set, 6; ASSEMBLE.js: another version, to compare)
// The shine is put on the colours that were read, not on the photos: white light is added to a sticker, so that it gets paler. On a photo of the cube one side is often nearer to the lamp: there the stickers get more.
import { execFile } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { promisify } from 'node:util';
const here = path.dirname(fileURLToPath(import.meta.url)), [file, times = '6', version = path.join(here, '../src/assemble.js'), part] = process.argv.slice(2), PARTS = 4;
const all = JSON.parse(fs.readFileSync(file)).filter(x => x.light === 'as it is' && x.set !== 'real/white' && x.truth.light !== 'bright');      // his white cube has moved stickers; "bright": burnt out colours
const HOW = { 'one sticker': [1, 0], 'three stickers': [3, 0], 'six stickers': [6, 0], 'twelve stickers': [12, 0], 'six, one of them a centre': [5, 1], 'six, and two stickers in wrong places': [6, 0, 1] }, STRONG = { weak: [.03, .15], strong: [.15, .6] };
if (part === undefined) {
  const run = promisify(execFile), l = (await Promise.all([...Array(PARTS).keys()].map(i => run(process.execPath, [process.argv[1], file, times, version, String(i)], { maxBuffer: 1e8 })))).flatMap(r => JSON.parse(r.stdout)); let lies = 0;
  for (const s of Object.keys(STRONG)) for (const h of Object.keys(HOW)) { const x = l.filter(r => r.s === s && r.h === h), n = k => x.filter(r => r.is === k).length; lies += n('wrong'); console.log(`${s} shine, ${h}: ${n('right')} of ${x.length} right, ${n('asked')} noticed, ${n('wrong')} WRONG WITHOUT A WORD`); }
  const ms = l.map(r => r.ms).sort((a, b) => a - b); console.log(`time of one reading: middle ${ms[ms.length >> 1]} ms, longest ${ms.at(-1)} ms`);
  console.log(`together: ${l.filter(r => r.is === 'right').length} of ${l.length} right, ${lies} wrong without a word`); process.exit(lies > l.length * .01 ? 1 : 0);
}
const { assemble } = await import(pathToFileURL(path.resolve(version)).href), CS = [...'YWBGRO'], out = [];
let seed = 5 + 1000 * part; const rnd = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
const linear = v => ((v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4), back = v => Math.round(255 * (v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055));
const Q = [6, 3, 0, 7, 4, 1, 8, 5, 2], around = s => [0, 1, 2, 3].reduce(l => [...l, Q.map(i => l[l.length - 1][i]).join('')], [s]).slice(0, 4), face = (c, f) => [1, 2, 3].flatMap(r => [1, 2, 3].map(k => c[f + r + k])).join('');
for (const [n, x] of all.entries()) if (n % PARTS === +part) for (const s of Object.keys(STRONG)) for (const h of Object.keys(HOW)) for (let t = 0; t < +times; t++) {
  const [stickers, centres, moved] = HOW[h], [low, high] = STRONG[s], squares = x.read.faces.map(f => f.map(q => q.slice())), hit = new Set();
  if (moved) { const at = k => squares[k / 9 | 0][k % 9]; let a, b; const name = k => x.read.seen[k / 9 | 0][k % 9]; do { a = Math.floor(rnd() * 54); b = Math.floor(rnd() * 54); } while (a % 9 === 4 || b % 9 === 4 || name(a) === name(b)); const v = at(a); squares[a / 9 | 0][a % 9] = at(b); squares[b / 9 | 0][b % 9] = v; }
  while (hit.size < centres) hit.add(Math.floor(rnd() * 6) * 9 + 4);
  while (hit.size < stickers + centres) { const k = Math.floor(rnd() * 54); if (k % 9 !== 4) hit.add(k); }
  for (const k of hit) { const g = low + rnd() * (high - low), q = squares[k / 9 | 0]; q[k % 9] = q[k % 9].map(v => back(Math.min(1, linear(v) + g))); }
  const t0 = performance.now(), r = assemble(squares.map(q => ({ squares: q }))), ms = Math.round(performance.now() - t0), truth = x.truth.seen || [...'UDFBRL'].map(f => face(x.truth.squares, f));
  const fits = c => [...'UDFBRL'].every(f => { const a = face(c.colours, f); return around(a).includes(truth.find(t => t[4] === a[4])); });
  out.push({ s, h, ms, set: x.set, is: r.error || r.moved || !r.solvable ? 'asked' : !moved && r.cubes.some(fits) ? 'right' : 'wrong' });
}
console.log(JSON.stringify(out));
