// Real photos in many lights: is the cube read right, does the page ask when several cubes fit, and is a wrong cube ever shown? (issue 134)
//   node test/colours_seen.mjs SEEN.json [ASSEMBLE.js] [all]      SEEN.json: from test/colours_seen.cjs; ASSEMBLE.js: another version, to compare; all: a line for each reading, not only for those that are not right
import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const args = process.argv.slice(2), every = args.includes('all'), [file, version = new URL('../src/assemble.js', import.meta.url).pathname] = args.filter(a => a !== 'all'), { assemble } = await import(pathToFileURL(path.resolve(version)).href);
const Q = [6, 3, 0, 7, 4, 1, 8, 5, 2], around = s => [0, 1, 2, 3].reduce(l => [...l, Q.map(i => l[l.length - 1][i]).join('')], [s]).slice(0, 4), sum = {};
for (const x of JSON.parse(fs.readFileSync(file))) {
  const seen = x.truth.seen || [...'UDFBRL'].map(f => [1, 2, 3].flatMap(r => [1, 2, 3].map(k => x.truth.squares[f + r + k])).join('')), { fits = true, cubes = 1 } = x.truth, r = assemble(x.faces.map((squares, i) => ({ squares, ...(x.deep && { deep: x.deep[i] }) })));
  const shown = !r.error && !r.moved && r.solvable, off = shown ? [...'UDFBRL'].filter(F => { const s = [1, 2, 3].flatMap(a => [1, 2, 3].map(k => r.cubes[0].colours[F + a + k])).join(''); return !around(s).includes(seen.find(t => t[4] === s[4])); }) : [];
  const is = !shown ? (fits ? 'the page asks for other photos' : 'right') : !fits || off.length ? 'A WRONG CUBE' : r.cubes.length !== cubes ? `right, but ${r.cubes.length} of ${cubes} cubes` : 'right';
  sum[is] = (sum[is] || 0) + 1; if (every || is !== 'right') console.log(`${is}: ${x.name}, ${x.light}${x.sure.includes(false) ? ', a face not found' : ''} | ${r.error || (r.moved ? 'moved' : '')} strain ${r.strain} cost ${r.cost} ${off.length ? `faces ${off}` : ''}`);
}
console.log(JSON.stringify(sum)); process.exit(sum['A WRONG CUBE'] ? 1 : 0);
