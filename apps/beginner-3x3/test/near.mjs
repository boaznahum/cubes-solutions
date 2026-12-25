// How near do two faces look, at their nearest way round? For SAME in src/assemble.js.   node test/near.mjs W H a.raw ... (raw RGB photos of one cube, as test/photos.py makes them)
import fs from 'node:fs';
import { findFace, readFace } from '../src/photos.js';
import { nearness } from '../src/assemble.js';
const [w, h] = process.argv.slice(2, 4).map(Number), faces = process.argv.slice(4).map(f => { const b = fs.readFileSync(f), data = new Uint8ClampedArray(w * h * 4); for (let i = 0, j = 0; i < b.length; i += 3, j += 4) for (let k = 0; k < 3; k++) data[j + k] = b[i + k]; const im = { data, w, h }; return readFace(im, findFace(im).q); });
console.log(Math.min(...faces.flatMap((a, i) => faces.slice(0, i).map(b => nearness(a, b)))).toFixed(1));
