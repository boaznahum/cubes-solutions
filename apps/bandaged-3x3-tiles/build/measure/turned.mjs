// The real photos of hard_faces.py as if a layer had been turned after the first three: every reading (colour, line) moves with its square. None of them may be read as a cube without a word.   node build/measure/turned.mjs FACES.json [OTHER_APP_FOLDER]
import fs from 'node:fs';
import { FACES, carry } from '../../src/cube.js';
import { LINES, WAY, cell } from '../../src/real.js';
import { SOLVED } from '../../test/_solved.mjs';
import { reader } from '../../src/assemble.js';
const { assemble, fits } = reader(SOLVED()), other = process.argv[3] ? (await import(process.argv[3] + '/src/assemble.js')).reader(SOLVED()).assemble : assemble, n = {};
for (const { kind, faces } of JSON.parse(fs.readFileSync(process.argv[2]))) {
  const r = assemble(faces); if (!r.sure) continue;
  const colour = {}, join = {}, at = {};
  for (const f of FACES) { const { photo } = r.seen[f], w = WAY[r.ways[f]]; at[f] = photo; w.forEach((k, i) => { colour[cell(f, k)] = faces[photo].squares[i]; }); for (const [a, b, ...x] of faces[photo].joins) join[[cell(f, w[a]), cell(f, w[b])].sort()] = x; }
  for (const m of [...'UDFBRL'].flatMap(f => [f, f + '2']).filter(m => !r.cube.blocked(m))) {
    const from = Object.fromEntries(Object.entries(carry(m)).map(([a, b]) => [b, a])), cube = r.cube.copy().turn(m);
    const made = [...FACES].map((f, i) => ({ f, i })).map(({ f }) => { const late = at[f] > 2, src = id => (late ? from[id] : id);
      return { squares: WAY[0].map(k => colour[src(cell(f, k))]), joins: LINES.map(([a, b]) => [a, b, ...(join[[src(cell(f, a)), src(cell(f, b))].sort()] || [.1, [20, 20, 20]])]) }; });
    const x = other(made), is = x.error || !x.sure ? 'said' : x.odd.length ? 'framed' : [r.cube, cube].some(c => fits(c).some(k => k.look() === x.cube.look())) ? 'one of the two' : 'SILENT';
    n[kind] ??= { bent: [] }; n[kind][is] = (n[kind][is] || 0) + 1; if (x.bent !== undefined) n[kind].bent.push(Math.round(x.bent));
  }
}
for (const [k, { bent, ...v }] of Object.entries(n)) console.log(k.padEnd(34), JSON.stringify(v), 'bent least', bent.sort((a, b) => a - b).slice(0, 12).join(' '));
