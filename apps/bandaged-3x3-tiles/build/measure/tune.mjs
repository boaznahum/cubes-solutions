// How well the photo reader's numbers (src/photos.js) part long tiles from black lines on real photos: the weakest long tile, the brightest line. First raw.py. node build/measure/tune.mjs '{"worst":5,"between":false}' RAW_FOLDER
import fs from 'node:fs';
import { reader } from '../../../shared/net.js';
const o = JSON.parse(process.argv[2]), { findFace, readFace } = reader({ n: 3, around: 7, spot: .23, edge: .016, worst: 7, between: true, points: [3, .07], joins: true, ...o });
const out = []; let long = 1, dark = 0;
for (const f of fs.readdirSync(process.argv[3]).sort()) { const b = fs.readFileSync(process.argv[3] + '/' + f), im = { data: b.subarray(8), w: b.readUInt32LE(0), h: b.readUInt32LE(4) }, a = findFace(im), r = readFace(im, a.q);
 for (const j of r.joins) if (j[2] > .45) long = Math.min(long, j[2]); else dark = Math.max(dark, j[2]);
 const n = r.joins.filter(j => j[2] > .45).length; out.push(`${f.slice(0, -4).replace('scrambled', 's').replace('blurred', 'b')}:${a.fit.toFixed(2)}/${n}`); }
console.log(process.argv[2], 'long>=' + long.toFixed(2), 'dark<=' + dark.toFixed(2), out.join(' '));
