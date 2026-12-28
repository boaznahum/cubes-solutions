// Six photos that are not one cube, in uneven light: does the page always say something? One face twice (another one is missing), a face of another cube; and how long the reading takes when nothing fits (issue 108).
//   node test/wrong_photos.mjs [ASSEMBLE.js: another version, to compare]      from the colours in test/uneven.json; a quarter of a minute
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url)), { assemble } = await import(pathToFileURL(path.resolve(process.argv[2] || path.join(here, '../src/assemble.js'))).href);
const all = JSON.parse(fs.readFileSync(path.join(here, 'uneven.json'), 'utf8')), says = r => !!r.error || !!r.moved || !r.solvable, middle = (x, i) => { const t = x.faces[i][4]; return t; };
const read = f => { const t = performance.now(), r = assemble(f.map(squares => ({ squares }))); times.push(performance.now() - t); return r; }, times = [], named = [], sum = {}, note = (what, r) => { const s = sum[what] = sum[what] || { n: 0, said: 0, why: {} }; s.n++; if (says(r)) s.said++; const w = r.error || (r.moved ? 'marked' : r.solvable ? 'A CUBE' : 'not solvable'); s.why[w] = (s.why[w] || 0) + 1; };
for (const [n, x] of all.entries()) {
  note('good photos', read(x.faces));
  for (let i = 0; i < 6; i += 2) { const j = (i + 1 + n % 5) % 6; const r = read(x.faces.map((f, k) => (k === j ? x.faces[i] : f))); note('one face twice', r); if (r.error === 'twice' && `${r.photos}` !== `${[i, j].sort((a, b) => a - b)}`) named.push(`cube ${n}: ${i} and ${j}, but it names ${r.photos}`); }
  // the same colour in the middle, from another cube: the nearest middle under the same mix of lights
  const y = all[(n + 3) % all.length], i = n % 6, d = y.faces.map(f => f[4].reduce((s, v, k) => s + (v - middle(x, i)[k]) ** 2, 0)); note('a face of another cube', read(x.faces.map((f, k) => (k === i ? y.faces[d.indexOf(Math.min(...d))] : f))));
}
for (const [what, s] of Object.entries(sum)) console.log(`${what}: ${s.said} of ${s.n} told; ${Object.entries(s.why).map(([k, v]) => `${v} ${k}`).join(', ')}`);
times.sort((a, b) => a - b); console.log(`time of one reading: middle ${Math.round(times[times.length >> 1])} ms, longest ${Math.round(times[times.length - 1])} ms`);
const quiet = ['one face twice', 'a face of another cube'].reduce((t, k) => t + sum[k].n - sum[k].said, 0); console.log(quiet > 2 ? `WRONG: ${quiet} times a cube that nobody holds` : `all right (${quiet} times a cube that nobody holds)`); console.log(named.length ? `WRONG, other photos are named: ${named.join('; ')}` : 'when it says "twice", it names the two photos of that face (#209)'); process.exit(quiet > 2 || named.length ? 1 : 0);
