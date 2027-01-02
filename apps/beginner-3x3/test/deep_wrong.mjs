// Photos full of shine that are not one cube: does the page always say something? The reading under the shine (`underShine`, src/assemble.js) bends much, so it must not make a cube out of six photos that have none.
//   node test/deep_wrong.mjs SEEN.json [ASSEMBLE.js: another version, to compare]      SEEN.json: from test/colours_seen.cjs (with `deep`), two sets or more; under a minute for two sets
// In each reading: one face is taken from another set, or two or four stickers change places. What by chance is a real cube is left out. Exit 1: a cube is shown that the photos don't show, more often than ALLOWED.
import { execFile } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath, pathToFileURL } from 'node:url'; import { promisify } from 'node:util';
const [file, version = fileURLToPath(new URL('../src/assemble.js', import.meta.url)), part] = process.argv.slice(2), PARTS = 4, ALLOWED = .12;      // version 1.37 had 3 of 26 with two stickers and 1 of 24 with four, all in extreme light: not more than that
const { assemble } = await import(pathToFileURL(path.resolve(version)).href), PURE = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 90, 200], G: [55, 165, 80], R: [190, 40, 55], O: [242, 125, 40] };
if (part === undefined) {
  const run = promisify(execFile), l = (await Promise.all([...Array(PARTS).keys()].map(i => run(process.execPath, [process.argv[1], file, version, String(i)], { maxBuffer: 1e8 })))).flatMap(r => JSON.parse(r.stdout)); let bad = 0;
  for (const what of new Set(l.map(x => x.what))) { const x = l.filter(r => r.what === what), no = x.filter(r => r.shown); bad += no.length > ALLOWED * x.length; console.log(`${what}: ${x.length - no.length} of ${x.length} told${no.length ? `; A CUBE: ${no.map(r => r.name).join('; ')}` : ''}`); }
  if (!l.length) throw Error('nothing was tested'); console.log(bad ? 'WRONG' : 'all right'); process.exit(bad ? 1 : 0);
}
let seed = 7 + +part; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
const all = JSON.parse(fs.readFileSync(file)).filter(x => x.deep && x.truth.fits !== false).map(x => ({ ...x, letters: x.truth.seen || (x.truth.faces && x.truth.faces.map(f => { const F = f; return [1, 2, 3].flatMap(r => [1, 2, 3].map(k => x.truth.squares[F + r + k])).join(''); })) })).filter(x => x.letters), out = [];
const real = letters => { const r = assemble(letters.map(s => ({ squares: [...s].map(c => PURE[c]) }))); return !r.error && !r.moved && r.solvable; };
const ask = (what, x, faces, letters) => { if (real(letters)) return; const r = assemble(faces); out.push({ what, name: `${x.name} ${x.light}, strain ${r.strain}`, shown: !r.error && !r.moved && !!r.solvable }); };
const facesOf = x => x.faces.map((squares, i) => ({ squares: squares.slice(), deep: x.deep[i].slice() }));
all.forEach((x, n) => { if (n % PARTS !== +part) return;
  const others = all.filter(o => o.name !== x.name && o.light === x.light);
  if (others.length) { const o = others[rnd(others.length)], i = rnd(6), j = o.letters.findIndex(s => s[4] === x.letters[i][4]), f = facesOf(x), l = x.letters.slice(); f[i] = facesOf(o)[j]; l[i] = o.letters[j]; ask('one face of another cube', x, f, l); }
  for (const pairs of [1, 2]) { const f = facesOf(x), l = x.letters.map(s => [...s]);
    for (let k = 0; k < pairs; k++) { let a, b, c, d; do { a = rnd(6); b = rnd(9); c = rnd(6); d = rnd(9); } while (b === 4 || d === 4 || l[a][b] === l[c][d]); [l[a][b], l[c][d]] = [l[c][d], l[a][b]]; for (const w of ['squares', 'deep']) [f[a][w][b], f[c][w][d]] = [f[c][w][d], f[a][w][b]]; }
    ask(`${2 * pairs} stickers in wrong places`, x, f, l.map(s => s.join(''))); }
});
console.log(JSON.stringify(out));
