// The other half of hand.mjs: is every cube that possible() lets through really one that can be solved?   node test/hand_any.mjs [HOW_MANY]
// The cubes here are never mixed by turning: the pieces are put into their groups at random, with an even number of swaps, each corner twisted at random.
// entered() solves the cube and makes it again from the way back; it throws if that isn't the same cube. One swap more in any group must be refused.
import { SPOTS, entered, possible, read, same } from '../src/hand.js';
import { solved } from '../src/cube.js';
const N = +process.argv[2] || 200, HOME = read(solved()); let seed = 77, bad = 0; const random = () => (seed = seed * 48271 % 2147483647) / 2147483647;
const groups = [['star', 0], ['corner', 0], ['corner', 1], ['leaf', 0], ['leaf', 1]].map(([k, g]) => SPOTS.filter(s => s.kind === k && s.group === g));
const shuffle = (n, even) => { const l = [...Array(n).keys()]; let swaps = 0; for (let i = n - 1; i > 0; i--) { const j = Math.floor(random() * (i + 1)); if (j !== i) { [l[i], l[j]] = [l[j], l[i]]; swaps++; } } if ((swaps % 2 === 0) !== even) [l[0], l[1]] = [l[1], l[0]]; return l; };
const cube = odd => { const c = {}; groups.forEach((g, i) => shuffle(g.length, i !== odd).forEach((from, to) => { const t = g[to].kind === 'corner' ? Math.floor(random() * 3) : 0, f = g[from].fields; g[to].fields.forEach((id, k) => { c[id] = HOME[f[(k + t) % f.length]]; }); })); return c; };
if (Object.keys(HOME).length !== 78 || Object.keys(cube(-1)).length !== 78) { console.log('WRONG: not 78 fields'); process.exit(1); }
for (let n = 0; n < N; n++) {
  const c = cube(-1), p = possible(c); let why = p.why;
  if (!why) try { if (!same(read(entered(c)), c)) why = 'another cube'; } catch (e) { why = e.message; }
  if (why && bad++ < 5) console.log(`WRONG: cube ${n}: ${why}`);
  if (!possible(cube(n % 5)).why && bad++ < 5) console.log(`WRONG: cube ${n}: one swap in group ${n % 5} was not found`);
}
console.log(bad ? `WRONG ${bad} times` : `ok    ${N} cubes put together at random can all be solved; one swap too many is always refused`); process.exit(bad ? 1 : 0);
