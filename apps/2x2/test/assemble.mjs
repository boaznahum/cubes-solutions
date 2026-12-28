// Six faces with plain colours, in any order and any way round: is the true cube found, and are as many found as fit the photos?   node test/assemble.mjs [N, 300 if left out]
// How many cubes fit, counted another way: python3 tools/2x2/qa/photo_fits.py (about 94 of 100 cubes: only one).
import { Cube, SOLVED } from '../src/cube.js';
import { assemble, oneName } from '../src/assemble.js';
import { legal } from '../src/legal.js';
import { scramble } from './solve.mjs';
const N = +(process.argv[2] || 300), RGB = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 100, 205], G: [50, 165, 80], R: [195, 40, 52], O: [244, 125, 38] }, bad = {}, many = {}; let seed = 3, ms = 0, longest = 0;
const rnd = k => { seed = (seed * 48271) % 2147483647; return seed % k; }, wrong = t => { bad[t] = (bad[t] || 0) + 1; }, spin = s => [s[2], s[0], s[3], s[1]];
/** The six photos of a cube: any order, any way round, each square a little other than plain. */
export const photos = colours => { const l = [...'UDFBRL'].map(f => { let s = ['11', '12', '21', '22'].map(k => RGB[colours[f + k]].map(v => Math.max(0, Math.min(255, v + rnd(17) - 8)))); for (let w = rnd(4); w; w--) s = spin(s); return { squares: s }; }); for (let i = 5; i; i--) { const j = rnd(i + 1); [l[i], l[j]] = [l[j], l[i]]; } return l; };
for (let k = 0; k < N; k++) {
  const c = new Cube(SOLVED).turn(scramble(k + 1, k % 9 ? 20 : k % 5)), t = performance.now(), r = assemble(photos(c.colours)), took = performance.now() - t; ms += took; longest = Math.max(longest, took);
  if (r.error) { wrong('no cube: ' + r.error); continue; }
  if (!r.cubes.some(x => oneName(x.colours) === oneName(c.colours))) wrong('the true cube is not among them'); if (r.cubes.some(x => !legal(x.colours).ok)) wrong('a cube that cannot be'); many[r.cubes.length] = (many[r.cubes.length] || 0) + 1;
}
// a corner twisted in its place; two photos of one face; a layer turned between the photos
for (let k = 0; k < 60; k++) {
  const c = new Cube(SOLVED).turn(scramble(k + 1000)).colours, t = { ...c, U22: c.F12, F12: c.R11, R11: c.U22 }, r = assemble(photos(t)); if (r.error || r.solvable && r.cubes.every(x => oneName(x.colours) !== oneName(t)) === false) wrong('a twisted corner: ' + (r.error || 'said to be all right'));
  const l = photos(c); l[5] = l[0]; const q = assemble(l), said = q.error || (q.solvable ? `a cube, bend ${Math.round(q.bend)}, ${q.unsure.length} hard to read` : 'cannot be solved'); many['twice: ' + said] = (many['twice: ' + said] || 0) + 1;
  const a = photos(c), d = photos(new Cube(c).turn('R').colours), m = assemble([...a.slice(0, 3), ...d.slice(3)]), n = 'a layer turned: ' + (m.error || (m.solvable ? 'a cube' : 'cannot be solved')); many[n] = (many[n] || 0) + 1;
}
console.log(`${N} cubes, ${Math.round(ms / N)} ms each, ${Math.round(longest)} at most; so many cubes fit: ${JSON.stringify(many)}`); console.log(Object.keys(bad).length ? 'WRONG ' + JSON.stringify(bad) : 'all right'); process.exit(Object.keys(bad).length ? 1 : 0);
