// Does the finder of src/plain.js find the same as an older version of it, and how much faster? For a change that should only make it faster (#174).
//   git show COMMIT:apps/2x2/src/plain.js > src/old_plain.js; node test/plain_same.mjs LIST.json; rm src/old_plain.js      LIST: [[file, w, h, name], ...], raw RGB, as plain_numbers.py makes them (--keep DIR)
// Where does the time go? node --cpu-prof --cpu-prof-dir=DIR test/read.mjs W H a.raw ... f.raw, and open the file in the browser's tools (Performance)
import fs from 'node:fs'; import { findPlain } from '../src/plain.js'; import { findPlain as before } from '../src/old_plain.js';
let same = 0, all = 0, now = 0, old = 0;
for (const [f, w, h, name] of JSON.parse(fs.readFileSync(process.argv[2]))) {
  const b = fs.readFileSync(f), data = new Uint8ClampedArray(w * h * 4); for (let i = 0, j = 0; i < b.length; i += 3, j += 4) { data[j] = b[i]; data[j + 1] = b[i + 1]; data[j + 2] = b[i + 2]; data[j + 3] = 255; }
  let t = performance.now(); const x = findPlain({ data, w, h }); now += performance.now() - t; t = performance.now(); const y = before({ data, w, h }); old += performance.now() - t; all++;
  const far = x && y ? Math.max(...x.q.map((p, k) => Math.hypot(p[0] - y.q[k][0], p[1] - y.q[k][1]))) : x || y ? 999 : 0, good = far < .01 && x?.sure === y?.sure && Math.abs((x?.fit ?? 0) - (y?.fit ?? 0)) < 1e-6; same += good;
  if (!good) console.log('OTHER', name, 'corners', far.toFixed(2), 'points away, sure', y?.sure, '->', x?.sure, 'fit', y?.fit.toFixed(3), '->', x?.fit.toFixed(3));
}
console.log(`${same} of ${all} the same; ${(old / all).toFixed(0)} -> ${(now / all).toFixed(0)} ms for a photo`); process.exit(same === all ? 0 : 1);
