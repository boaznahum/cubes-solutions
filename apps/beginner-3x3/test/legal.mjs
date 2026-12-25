// Is the check of a cube right?  node test/legal.mjs     Scrambled cubes pass; a twisted corner, a flipped edge, two swapped pieces and wrong squares don't.
import { Cube, SOLVED, squares } from '../src/cube.js';
import { SPOTS, legal } from '../src/legal.js';
const bad = [], pick = l => l[Math.floor(Math.random() * l.length)];
const cycle = (c, ids, by) => ids.forEach((id, i) => { c.colours[ids[(i + by) % ids.length]] = c.was[id]; });
for (let n = 0; n < 300; n++) {
  const c = new Cube(SOLVED).turn(Array.from({ length: 30 }, () => pick([...'UDFBRL']) + pick(['', "'", '2'])).join(' '));
  if (!legal(c.colours).ok) bad.push('a real cube is refused');
  const no = (what, change) => { const x = c.copy(); x.was = { ...x.colours }; change(x); const r = legal(x.colours); if (r.ok || !r.why) bad.push(`${what} is not found`); return r; };
  no('a twisted corner', x => cycle(x, pick(SPOTS.filter(p => p.length === 3)), 1 + n % 2));
  no('a flipped edge', x => cycle(x, pick(SPOTS.filter(p => p.length === 2)), 1));
  no('two swapped edges', x => { const [a, b] = [squares('UF'), squares('UB')]; a.forEach((id, i) => { x.colours[id] = x.was[b[i]]; x.colours[b[i]] = x.was[id]; }); });
  no('a wrong square', x => { const id = pick(pick(SPOTS)); x.colours[id] = pick([...'YWBGRO'].filter(k => k !== x.colours[id])); });
}
console.log(bad.length ? [...new Set(bad)].join('\n') : '300 real cubes pass, 1200 wrong ones are found');
process.exit(bad.length ? 1 : 0);
