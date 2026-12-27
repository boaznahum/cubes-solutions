// The app's side of photo_count.py: six photos of each cube as letters (JSON on stdin), in plain colours -> every cube that the app would show, as 24 letters, U R F D L B, each face row by row.
import fs from 'node:fs';
import { pathToFileURL } from 'node:url';
import path from 'node:path';
const { assemble } = await import(pathToFileURL(path.join(process.argv[2], 'apps/2x2/src/assemble.js')));
const RGB = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 100, 205], G: [50, 165, 80], R: [195, 40, 52], O: [244, 125, 38] };
const out = JSON.parse(fs.readFileSync(0)).map(photos => {
  const r = assemble(photos.map(p => ({ squares: [...p].map(c => RGB[c]) })));
  return r.error ? { error: r.error } : { solvable: r.solvable, cubes: r.cubes.map(c => [...'URFDLB'].map(f => ['11', '12', '21', '22'].map(k => c.colours[f + k]).join('')).join('')) };
});
fs.writeFileSync(1, JSON.stringify(out));
