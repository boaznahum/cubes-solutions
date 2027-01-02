// What the photo reader sees in Boaz's 12 real photos, in detail, to find out why something is read wrong (#236): where each side is, its 13 colours, every reading with its cost, and the fields that were hard to read.   node test/photo_say.mjs [mixed | solved]
import { assemble } from '../src/assemble.js';
import { findFace, readFace } from '../src/photos.js';
import { COLOURS, load } from './load.mjs';
const SETS = { mixed: c => `mixed1-${c}-star-straight`, solved: c => `face-solved-${c}-straight` };
for (const [name, file] of Object.entries(SETS)) if (!process.argv[2] || process.argv[2] === name) {
  console.log(`\n${name}`);
  const faces = COLOURS.map(c => { const img = load(file(c)), f = findFace(img), read = readFace(img, f.q); console.log(c, f.sure ? 'sure' : 'NOT SURE', ['fit', 'low', 'inner', 'uneven'].map(k => `${k} ${f[k]?.toFixed(2)}`).join(' '), '| corners', f.q.map(p => p.map(Math.round).join()).join(' '), '|', read.squares.map(q => q.join()).join(' ')); return read; });
  const t = performance.now(), r = assemble(faces); console.log(`${Math.round(performance.now() - t)} ms`, r.error || `${r.cubes.length} cube(s)`, r.photos || '');
  for (const f of r.found || []) console.log(' ', f.way, `cost ${f.cost.toFixed(1)}, strain ${f.strain.toFixed(1)}, gap ${f.gap.toFixed(1)}, worth ${f.worth.toFixed(1)}, bent`, f.bent.map(b => b.join('')).join(' '));
  (r.cubes || []).forEach((c, n) => { const read = COLOURS.map(() => []); for (const [id, [p, k]] of Object.entries(c.at)) read[p][k] = c.colours[id]; console.log(COLOURS.map((k, i) => `${k} ${read[i].join('')}`).join(', ')); console.log('hard to read:', r.unsures[n].map(id => { const [p, k] = c.at[id]; return `${COLOURS[p]} place ${k} ${c.colours[id]} (${Object.entries(r.found[0].d[p][k]).sort((a, b) => a[1] - b[1]).slice(0, 2).map(([x, v]) => x + v.toFixed(0)).join(' ')})`; }).join(', ')); });
}
