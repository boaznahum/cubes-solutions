// For same_reader.py: two versions of one app's photo reader on the same six raw photos.   node same_reader.mjs OLD_APP NEW_APP A.raw ... F.raw
import fs from 'node:fs';
import { pathToFileURL } from 'node:url';
const [old, now, ...files] = process.argv.slice(2), load = async d => ({ ...(await import(pathToFileURL(`${d}/src/photos.js`).href)), ...(await import(pathToFileURL(`${d}/src/assemble.js`).href)) }), V = [await load(old), await load(now)];
const photos = files.map(f => { const b = fs.readFileSync(f); return { data: b.subarray(8), w: b.readUInt32LE(0), h: b.readUInt32LE(4) }; }), lit = l => photos.map(p => ({ ...p, data: p.data.map((v, i) => (i % 4 === 3 ? v : Math.min(255, Math.round(v * l[i % 4])))) }));
const out = { tried: 0, cubes: [], numbers: [], ms: [0, 0] }; let reads = 0;
/** What the reader sees of it: the cube or the cubes, and what is said about them. */
const cube = r => JSON.stringify([r.error, (r.cubes || [r.cube]).map(c => c && [c.colours, c.tiles]), r.solvable, r.moved, r.unsure, r.bad, r.odd]);
const compare = (what, faces) => { const r = V.map((v, i) => { const t = performance.now(), x = v.assemble(faces); out.ms[i] += performance.now() - t; return x; }); reads++; out.tried++; if (cube(r[0]) !== cube(r[1])) out.cubes.push(what); else if (JSON.stringify(r[0]) !== JSON.stringify(r[1])) out.numbers.push(what); };
let clean = null;
for (const [name, l] of Object.entries({ 'as it is': [1, 1, 1], warm: [1, .85, .6], cold: [.75, .9, 1], dark: [.45, .45, .45] })) {
  const im = lit(l), got = V.map(v => im.map(p => { const a = v.findFace(p); return [a, v.readFace(p, a.q)]; })), again = V.map((v, i) => im.map((p, k) => v.findFace(p, got[0][k][0].q.map(([x, y], n) => [x + 4 * (n % 2), y - 3])).q));
  if (JSON.stringify(got[0]) !== JSON.stringify(got[1]) || JSON.stringify(again[0]) !== JSON.stringify(again[1])) out.numbers.push(`${name}: the faces`); const faces = got[0].map(x => x[1]); clean = clean || faces; compare(name, faces);
}
let s = 7; const rnd = () => { s = Math.imul(s ^ (s >>> 15), s | 1) + 0x6d2b79f5 | 0; return ((s ^ (s >>> 14)) >>> 0) / 4294967296; }, lin = v => ((v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4), back = v => { v = Math.max(0, Math.min(1, v)); return Math.round(255 * (v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055)); };
for (let n = 0; n < (process.env.TIMES || 12); n++) compare(`made-up light ${n}`, clean.map(f => { const lamp = n % 2 ? [.6 + rnd() * .8, .7 + rnd() * .5, .4 + rnd()] : [1, 1, 1]; return { ...f, squares: f.squares.map(q => { const g = n % 4 !== 1 && rnd() < .12 ? rnd() * .5 : 0; return q.map((v, k) => back(lin(v) * lamp[k] + g)); }) }; }));
out.ms = out.ms.map(v => Math.round(v / reads)); console.log(JSON.stringify(out));
