// Can the six photos of a set be one real cube? For a set in the folder "Photos of the cubes" (Drive, My-Videos-ai/3x3): its truth.json has "seen", the nine squares of each photo as a person sees them.
//   node test/photo_fit.mjs truth.json ...      exit 0: each set is exactly one real cube
// If no real cube fits: was one layer turned between two photos? Then it says which turn, and between which photos.
import fs from 'node:fs';
import { CELLS, Cube, FACES } from '../src/cube.js';
import { SPOTS, legal, pieceIn } from '../src/legal.js';
const FACE_OF = { Y: 'U', W: 'D', B: 'F', G: 'B', R: 'R', O: 'L' }, QUARTER = [6, 3, 0, 7, 4, 1, 8, 5, 2];
const around = s => [0, 1, 2, 3].reduce(l => [...l, QUARTER.map(i => l[l.length - 1][i]).join('')], [s]).slice(0, 4);
const squares = (face, s) => [...s].map((c, k) => [face + (Math.floor(k / 3) + 1) + (k % 3 + 1), c]), key = c => CELLS.map(id => c[id]).join('');
/** Real pieces only, each once; squares that no photo shows may be anything. */
function possible(c) {
  const used = new Set();
  for (const p of SPOTS) { const cols = p.map(id => c[id]); if (cols.includes(undefined)) continue; const x = pieceIn(cols); if (!x || used.has(x.home)) return false; used.add(x.home); }
  return true;
}
/** All cubes that these photos can be; from photo `split` on, the cube has been turned by `move`. The faces are laid down one after the other, so that a wrong one is seen early. */
function cubes(seen, split = 6, move = '') {
  const from = new Cube(Object.fromEntries(CELLS.map(id => [id, id]))).turn(move).colours, found = new Map();
  const lay = (i, c) => {
    if (!possible(c)) return;
    if (i === 6) { found.set(key(c), c); return; }
    for (const s of around(seen[i])) { const d = { ...c }; if (squares(FACE_OF[s[4]], s).every(([id, col]) => { const at = i < split ? id : from[id]; if (d[at] && d[at] !== col) return false; d[at] = col; return true; })) lay(i + 1, d); }
  };
  lay(0, {}); return [...found.values()];
}
let bad = 0;
for (const file of process.argv.slice(2)) {
  const { seen } = JSON.parse(fs.readFileSync(file, 'utf8')), real = cubes(seen).filter(c => legal(c).ok);
  console.log(`${file}: ${real.length} real cube${real.length === 1 ? '' : 's'}`);
  if (real.length === 1) continue;
  bad++;
  if (real.length) continue;
  const almost = cubes(seen); if (almost.length) console.log('  every piece is there, but:', legal(almost[0]).why);
  for (let split = 1; split < 6; split++) for (const f of FACES) for (const t of ['', "'", '2']) for (const c of cubes(seen, split, f + t)) {
    const whole = CELLS.every(id => c[id]);
    if (!whole || legal(c).ok) console.log(`  one layer turned between photo ${split} and photo ${split + 1}: the ${{ Y: 'yellow', W: 'white', B: 'blue', G: 'green', R: 'red', O: 'orange' }[Object.keys(FACE_OF).find(k => FACE_OF[k] === f)]} one, ${f + t}${whole ? '' : ' (some squares are on no photo)'}`);
  }
}
process.exit(bad ? 1 : 0);
