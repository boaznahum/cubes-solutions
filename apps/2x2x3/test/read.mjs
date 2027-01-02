// Six raw photos -> the cube, as JSON. For photos.py, which makes them raw.   node test/read.mjs W H a.raw ... (6 files; each W x H, RGB)
import fs from 'node:fs';
import { findFace, readFace } from '../src/photos.js';
import { assemble, oneName, seen } from '../src/assemble.js';
const [w, h] = process.argv.slice(2, 4).map(Number), files = process.argv.slice(4, 10), t0 = Date.now();
const imgs = files.map(f => { const b = fs.readFileSync(f), data = new Uint8ClampedArray(w * h * 4); for (let i = 0, j = 0; i < b.length; i += 3, j += 4) { data[j] = b[i]; data[j + 1] = b[i + 1]; data[j + 2] = b[i + 2]; data[j + 3] = 255; } return { data, w, h }; });
const found = []; for (const i of imgs) found.push(findFace(i));
const faces = imgs.map((im, i) => readFace(im, found[i])), t1 = Date.now(), r = assemble(faces), num = v => v === undefined ? v : Math.round(v * 10) / 10;
console.log(JSON.stringify({ ...(process.env.FACES && { faces: faces.map(f => f.squares), glare: faces.map(f => f.glare.map(v => +v.toFixed(3))) }), seen: r.error === 'kinds' ? null : seen(faces), sure: found.map(f => f.sure), kind: found.map(f => f.kind), fit: found.map(f => +f.fit.toFixed(2)), corners: found.map(f => f.q.map(p => p.map(Math.round))), error: r.error, photos: r.photos?.map(i => i + 1), small: r.small, names: r.cubes?.map(c => oneName(c.colours)), cubes: r.cubes?.map(c => c.colours), solvable: r.solvable, shine: r.shine, read: r.read, cost: num(r.cost), bend: num(r.bend), gap: num(r.gap), unsure: r.unsure, ms: [t1 - t0, Date.now() - t1] }));
