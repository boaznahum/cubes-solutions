// Reads six photos (raw: width, height, RGBA) and prints the cube, for test/photos.py.
import fs from 'node:fs';
import { findFace, readFace } from '../src/photos.js';
import { reader } from '../src/assemble.js';
import { SOLVED } from './_solved.mjs';
const got = process.argv.slice(2).map(f => { const b = fs.readFileSync(f), im = { data: b.subarray(8), w: b.readUInt32LE(0), h: b.readUInt32LE(4) }, a = findFace(im); return [a.sure, readFace(im, a.q)]; });
const r = reader(SOLVED()).assemble(got.map(x => x[1]));
console.log(JSON.stringify({ found: got.map(x => x[0]), error: r.error, sure: r.sure, odd: r.odd, bent: r.bent, cubes: (r.cube ? [r.cube] : []).map(c => ({ colours: c.colours, tiles: c.tiles })) }));
