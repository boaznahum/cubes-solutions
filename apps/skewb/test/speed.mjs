// How long the search for a face takes, on the six photos of the real scrambled Skewb, as large as the page makes them. A phone is about 4 to 6 times slower.   node test/speed.mjs
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { findFace } from '../src/photos.js';
const DIR = fileURLToPath(new URL('../../../tools/skewb/photos/', import.meta.url)), ms = [];
for (const c of ['red', 'white', 'green', 'orange', 'yellow', 'blue']) { const img = { w: 900, h: 1200, data: new Uint8ClampedArray(execFileSync('python3', ['-c', 'import sys; from PIL import Image; sys.stdout.buffer.write(Image.open(sys.argv[1]).convert("RGBA").resize((900, 1200)).tobytes())', `${DIR}scrambled-${c}.jpg`], { maxBuffer: 1e8 })) }, t = performance.now(), f = findFace(img); ms.push(Math.round(performance.now() - t)); if (!f.sure) { console.log('WRONG not found:', c); process.exitCode = 1; } }
console.log(`six photos: ${ms.reduce((a, b) => a + b, 0)} ms (${ms.join(', ')})`);
