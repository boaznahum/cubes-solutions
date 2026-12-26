// The table of #139 from stored readings: how many cubes are read right, wrong with a word of the page, wrong in silence.
//   node tools/cube-infra/shine_try.mjs FACES.json [APP_FOLDER]        FACES.json: from shine_faces.py. MORE=1: every case that isn't right
// MOVED=1: two stickers have changed places on top of the shine. "right" is then the bad word: the cube with the stickers put back, and nobody is told.
import fs from 'node:fs';
import { resolve } from 'node:path';
const app = resolve(process.argv[3] || new URL('../../apps/bandaged-5x5-step2', import.meta.url).pathname), { assemble } = await import(app + '/src/assemble.js');
const all = JSON.parse(fs.readFileSync(process.argv[2])), seen = {};      // the squares of each photo without shine: the reading that most cases of a set share
for (const c of all) c.got.forEach((g, i) => { const k = `${c.set} ${i}`, j = JSON.stringify(g); (seen[k] = seen[k] || {})[j] = (seen[k][j] || 0) + 1; });
const plain = (c, i) => JSON.parse(Object.entries(seen[`${c.set} ${i}`]).sort((a, b) => b[1] - a[1])[0][0]), far = (a, b) => Math.hypot(...a.map((v, k) => v - b[k]));
let seed = 5; const rnd = n => { seed = (seed * 48271) % 2147483647; return seed % n; };
/** Two single small stickers of clearly different colours change places. */
function moved(c) {
  const got = c.got.map(g => ({ ...g, squares: g.squares.slice() }));
  for (;;) {
    const [i, j] = [rnd(6), rnd(6)], [k, l] = [rnd(25), rnd(25)], free = (p, q) => q !== 12 && !c.got[p].joins.some(([a, b, v]) => v > .75 && (a === q || b === q));
    if (!free(i, k) || !free(j, l) || far(plain(c, i).squares[k], plain(c, j).squares[l]) < 90) continue;
    [got[i].squares[k], got[j].squares[l]] = [got[j].squares[l], got[i].squares[k]]; return { ...c, got };
  }
}
const sum = {}, t0 = Date.now(); let slow = 0;
for (const one of all) {
  const c = process.env.MOVED ? moved(one) : one;
  const t = Date.now(), r = assemble(c.got); slow = Math.max(slow, Date.now() - t);
  const off = r.cube ? Object.keys(c.right).filter(k => r.cube.colours[k] !== c.right[k]) : ['all'], tiles = r.cube && JSON.stringify(r.cube.look().sort()) === JSON.stringify(c.look), word = r.error || r.bad || r.unsure || c.lost;
  const what = !off.length && tiles && !c.lost ? 'right' : word ? 'noticed' : 'SILENT', s = sum[c.kind] = sum[c.kind] || { right: 0, noticed: 0, SILENT: 0 }; s[what]++;
  if (what === 'SILENT' || process.env.MORE && what !== 'right') console.log(what, `set ${c.set}`, c.kind, c.col, off.slice(0, 8).join(' '), r.error || '', r.bad || '', c.lost ? 'face not found' : '');
}
const total = { right: 0, noticed: 0, SILENT: 0 };
for (const k of Object.keys(sum).sort()) { for (const w in total) total[w] += sum[k][w]; console.log(k.padEnd(34), ...Object.values(sum[k]).map(v => String(v).padStart(5))); }
console.log('all: right, noticed, in silence'.padEnd(34), ...Object.values(total).map(v => String(v).padStart(5)), ` ${Math.round((Date.now() - t0) / all.length)} ms a cube, the slowest ${slow}`);
