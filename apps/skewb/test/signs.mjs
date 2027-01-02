// The signs on the pieces (#266, #276), on all ready Skewbs, both ways:   node test/signs.mjs
// Each says what is true (counted here again, from the squares), stands on its own square, and goes with that square through every turn; none in Steps 1 and 3; one lock or none, and it doesn't move during the star algorithm.
import fs from 'node:fs';
import { ready } from '../src/bank.js';
import { AXIS, CELLS, PLACE, SPIN, carry } from '../src/cube.js';
import { script } from '../src/guide.js';
import { readPage } from '../src/page.js';
import { ridden, standing } from '../src/signs.js';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/skewb/index.html', import.meta.url), 'utf8')), all = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))), bad = {}, seen = { yes: 0, no: 0, safe: 0 };
const wrong = t => { bad[t] = (bad[t] || 0) + 1; }, near = (a, b) => a.every((v, i) => Math.abs(v - b[i]) < 1e-6);
/** The square that a sign lies on: the nearest one on the face that it looks at. */
const on = s => CELLS.filter(id => near(SPIN[id], s.n)).map(id => [id, Math.hypot(...PLACE[id].map((v, i) => v * (id.length === 1 ? 1 : .68) * (SPIN[id][i] ? 1 / (id.length === 1 ? 1 : .68) : 1) - s.p[i]))]).sort((a, b) => a[1] - b[1])[0][0];
for (const c of all) for (const way of ['beginner', 'advanced']) {
  const steps = script(ready(c), cases, way, { from: 'bank' });
  steps.forEach((s, i) => {
    for (const [made, cube] of [[0, s.cube], [s.turn.length, s.after]]) {
      const l = standing(steps, i, made), inside = /^[23]/.test(s.sum || '') && !made || /^[12] of/.test(s.sum || '') && made; if (!['yellow', 'sides'].includes(s.stage) || s.done) { if (l.length) wrong(`signs in ${s.stage}`); continue; }
      if (l.length !== 4) wrong(`${s.stage}: ${l.length} signs`); if (inside) continue;
      for (const x of l) { const id = on(x); seen[x.kind]++; if (s.stage === 'yellow') { if (id[0] !== 'U' || id.length === 1 || (cube.colours[id] === 'Y') !== (x.kind === 'yes')) wrong(`Step 2: ${x.kind} on ${id}, ${cube.colours[id]}`); continue; }
        const round = CELLS.filter(q => q.length > 1 && q[0] === id[0]).every(q => cube.colours[q] === cube.colours[id]); if (id.length > 1 || 'WY'.includes(cube.colours[id]) || round !== (x.kind !== 'no')) wrong(`Step 4: ${x.kind} on ${id}`); if (x.kind === 'safe' && !(s.sequence && !made)) wrong('a lock outside the star algorithm'); }
    }
    let l = standing(steps, i, 0); s.turn.forEach((m, k) => { const was = l.map(on); l = ridden(l, m); l.forEach((x, n) => { if (on(x) !== carry(m)[was[n]]) wrong(`${m}: a sign left its square`); if (x.kind === 'safe' && /^[RL]/.test(m) && on(x) !== was[n]) wrong('the lock moved'); }); });
  });
}
console.log(`signs: ${JSON.stringify(seen)}`); if (!seen.yes || !seen.no || !seen.safe) wrong('a kind of sign never comes');
for (const [t, n] of Object.entries(bad)) console.log(`WRONG: ${t} (${n})`); if (!Object.keys(bad).length) console.log('ok: the signs are right, and go with their pieces'); process.exit(Object.keys(bad).length ? 1 : 0);
