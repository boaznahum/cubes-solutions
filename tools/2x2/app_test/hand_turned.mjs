// "By hand" with sides that were entered turned (#203): how often does the check for sides held as in the picture refuse a right cube, and how many cubes fit the same six sides?
//   node tools/2x2/app_test/hand_turned.mjs [CUBES]
import { SIDES, possible } from '../../../apps/2x2/src/hand.js';
import { CELLS, Cube, SOLVED } from '../../../apps/2x2/src/cube.js';
import { oneName, together } from '../../../apps/2x2/src/assemble.js';
import { legal } from '../../../apps/2x2/src/legal.js';
const N = +process.argv[2] || 300, rnd = n => Math.floor(Math.random() * n), CS = [...'YWBGRO'], turn = f => [f[2], f[0], f[3], f[1]];
const cube = () => new Cube(SOLVED).turn(Array.from({ length: 25 }, () => 'UDFBRLxyz'[rnd(9)] + ['', "'", '2'][rnd(3)]).join(' ')).colours;
const sides = c => SIDES.map(s => s.cells.map(([id]) => c[id])), put = l => Object.fromEntries(SIDES.flatMap((s, n) => s.cells.map(([id], i) => [id, l[n][i]])));
const fits = l => together(l.flatMap(f => f.map(k => CS.map(c => (c === k ? 0 : 100)))), 1);
/** The same with every side in its own place, only turned: all 4 ** 6 ways */
const inPlace = l => { const all = l.map(s => { const r = [s]; for (let k = 0; k < 3; k++) r.push(turn(r[k])); return r; }), names = new Set(); for (let n = 0; n < 4096; n++) { const c = put(all.map((s, i) => s[n >> 2 * i & 3])); if (legal(c).ok) names.add(oneName(c)); } return names.size; };
for (const [name, how] of [['held as in the picture', () => 0], ['one side turned', (n, one) => (n === one ? 1 + rnd(3) : 0)], ['each side any way round', () => rnd(4)]]) {
  let refused = 0, lost = 0, ms = 0; const any = {}, own = {};
  for (let k = 0; k < N; k++) {
    const c = cube(), one = rnd(6), l = sides(c).map((s, n) => { for (let t = how(n, one); t--;) s = turn(s); return s; }); if (possible(put(l)).why) refused++;
    const t = performance.now(), r = fits(l); ms += performance.now() - t; if (!r?.solvable || !r.cubes.some(x => oneName(x.colours) === oneName(c))) lost++; const a = r?.cubes.length || 0; any[a] = (any[a] || 0) + 1; if (k < 100) { const b = inPlace(l); own[b] = (own[b] || 0) + 1; }
  }
  console.log(`${name}: refused as entered ${refused} of ${N}; the true cube is missing ${lost} times; cubes that fit:`, any, `(sides only turned, first ${Math.min(N, 100)}:`, own, `) ${(ms / N).toFixed(1)} ms`);
}
