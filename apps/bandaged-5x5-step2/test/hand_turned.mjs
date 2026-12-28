// By hand, the sides held any way round (#203): nobody has to hold a side as in the picture.   node test/hand_turned.mjs [CUBES]
// Asks of src/hand.js what the 3x3 app has: check(colours) -> {wrong, why} after each tap, and cubes(colours) -> the cubes that have exactly these squares.
import * as hand from '../src/hand.js';
import { CELLS } from '../src/cube.js';
import { scramble } from '../src/scramble.js';
const N = +process.argv[2] || 100; let seed = 203, refused = 0, lost = 0, early = 0, slow = 0; const check = hand.check || hand.possible, { CENTRES, SIDES, heldAt, cubes } = hand;
const random = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; }, rnd = n => Math.floor(random() * n), key = c => CELLS.map(id => c[id]).join('');
/** The squares of side n as they are stored, the cube held `by` quarter turns round from the picture */
const turned = (c, n, by) => { const at = heldAt(n); let now = {}; for (let r = 1; r < 6; r++) for (let q = 1; q < 6; q++) now[`${r}${q}`] = c[at[`F${r}${q}`]]; while (by--) { const next = {}; for (let r = 1; r < 6; r++) for (let q = 1; q < 6; q++) next[`${r}${q}`] = now[`${6 - q}${r}`]; now = next; } return Object.fromEntries(Object.entries(now).map(([p, v]) => [at['F' + p], v])); };
for (let k = 0; k < N; k++) {
  const c = scramble(random, 60).cube.colours, part = { ...CENTRES };
  for (let n = 0; n < 6; n++) { Object.assign(part, turned(c, n, k ? rnd(4) : 0)); if (n < 5 && check(part).why) early++; }
  const t = performance.now(), why = check(part).why, all = !why && cubes ? cubes(part) : []; slow = Math.max(slow, performance.now() - t);
  if (why) refused++; else if (cubes && !all.some(x => key(x.colours || x) === key(c))) lost++;
}
const ok = (is, what) => console.log(`${is ? 'ok' : 'WRONG'}: ${what}`);
ok(!early, `${N} cubes, sides held any way: ${early} complaints before all squares are there`);
ok(!refused, `${refused} of ${N} right cubes refused`);
ok(cubes && !lost, cubes ? `the cube entered is among the answers: ${N - refused - lost} of ${N}; the slowest check ${Math.round(slow)} ms` : 'there is no cubes()');
process.exit(early || refused || !cubes || lost ? 1 : 0);
