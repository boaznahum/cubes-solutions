// "Scramble a cube": each kind really meets what it says, in both ways; the turns can be done by hand, and the cube is the one they make.   node test/scramble.mjs [N]
import { KINDS, after, mixed, scramble } from '../src/scramble.js';
import { rulesOf, WAYS } from '../src/simple.js';
import { met, solve } from '../src/solve.js';
import { pages } from './pages.mjs';
const all = pages(), n = +(process.argv[2] || 15), bad = [], ups = { 1: 0, 3: 0 }; let longest = 0;
let seed = 99; const random = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) / 32768; };
for (const way of WAYS) for (const kind of Object.keys(KINDS)) for (let i = 0; i < n; i++) {
  const rules = rulesOf(all, way), t = Date.now(), { moves, cube } = scramble(kind, rules, random); longest = Math.max(longest, Date.now() - t);
  if (moves.length !== 40 || moves.some((m, k) => !/^[UDLRFB]w?['2]?$/.test(m) || k && m[0] === moves[k - 1][0])) bad.push(`${kind}: these turns: ${moves.join(' ')}`);
  if (Object.entries(after(moves).colours).some(([id, c]) => cube.colours[id] !== c)) bad.push(`${kind}: another cube than its turns make`);
  const c = cube.copy(), m = met(solve(c, rules)), want = KINDS[kind];
  if (!c.solved() || want && (m.A !== want[0] || m.B !== want[1])) bad.push(`${kind}, ${way}: A ${m.A}, B ${m.B}: ${moves.join(' ')}`);
  if (m.up) ups[m.up]++;
}
if (!ups[1] || !ups[3]) bad.push('A came only with one or only with three pairs up');
try { scramble('C', rulesOf(all, 'beginner')); bad.push('a kind that there isn\'t was taken'); } catch { /* right */ }
console.log(bad.length ? bad.slice(0, 5).join('\n') : `${n} scrambles of each of the ${Object.keys(KINDS).length} kinds in both ways are right; A with one pair up ${ups[1]} times, with three ${ups[3]}; the slowest took ${longest} ms`);
process.exit(bad.length ? 1 : 0);
