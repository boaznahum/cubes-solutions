// Six raw photos -> the cube, as JSON. For photos.py, which makes them raw.   node test/read.mjs W H a.raw ... (6 files; each W x H, RGB)
import fs from 'node:fs';
import { findFace, readFace } from '../src/photos.js';
import { assemble, seen } from '../src/assemble.js';
import { legal } from '../src/legal.js';
const [w, h] = process.argv.slice(2, 4).map(Number), files = process.argv.slice(4, 10), t0 = Date.now();
const imgs = files.map(f => { const b = fs.readFileSync(f), data = new Uint8ClampedArray(w * h * 4); for (let i = 0, j = 0; i < b.length; i += 3, j += 4) { data[j] = b[i]; data[j + 1] = b[i + 1]; data[j + 2] = b[i + 2]; data[j + 3] = 255; } return { data, w, h }; });
const found = imgs.map(i => findFace(i)), faces = imgs.map((im, i) => readFace(im, found[i].q)), r = assemble(faces);
console.log(JSON.stringify({ ...(process.env.FACES && { faces: faces.map(f => f.squares.map(q => q.map(v => Math.round(v * 10) / 10))), deep: faces.map(f => f.deep.map(q => q.map(Math.round))) }), seen: seen(faces), sure: found.map(f => f.sure), fit: found.map(f => +f.fit.toFixed(2)), corners: found.map(f => f.q.map(p => p.map(Math.round))), strain: r.strain, photos: r.photos?.map(i => i + 1), error: r.error, twice: r.twice, missing: r.missing, cubes: r.cubes?.map(c => c.colours), solvable: r.solvable, moved: r.moved, cost: r.cost && Math.round(r.cost), unsure: r.unsure, why: r.cubes?.[0] && legal(r.cubes[0].colours).why, ms: Date.now() - t0 }));
