// Raw photos -> what the page reads on them, as JSON, for hard_faces.py.
import fs from 'node:fs';
import { findFace, readFace } from '../../src/photos.js';
console.log(JSON.stringify(process.argv.slice(2).map(f => { const b = fs.readFileSync(f), im = { data: b.subarray(8), w: b.readUInt32LE(0), h: b.readUInt32LE(4) }, a = findFace(im); return { sure: a.sure, ...readFace(im, a.q) }; })));
