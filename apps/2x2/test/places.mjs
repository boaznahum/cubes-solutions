// Step 2 over every arrangement of the four yellow corners, each turned in every way it can be: 24 x 27 = 648 cubes, each in four holds, both ways. The engine gets only what a reader sees.
// It must end with all four in their places and the white layer whole; it prints how often each case comes, and the turns.
//   node test/places.mjs            with the cases of the guide's page
//   node test/places.mjs --own      with the three sequences written here (until the page has them)
import { readPage } from '../src/page.js';
import { next } from '../src/engine.js';
import { Cube, SOLVED } from '../src/cube.js';
import fs from 'node:fs';
const CYCLE = "U R U' L' U R' U' L", OWN = { places: CYCLE, 'places-parity': `${CYCLE} U2 ${CYCLE} U'`, 'places-swap': "R' F R' B2 R F' R' B2 R2 U'" };
const cases = process.argv.includes('--own') ? Object.entries(OWN).map(([c, m]) => ({ case: c, ...(c !== 'places-swap' ? { at: 'UFR' } : {}), moves: m.split(' '), parts: [m.split(' ')] })) : readPage(fs.readFileSync(new URL('../../../guides/2x2/index.html', import.meta.url), 'utf8')).cases;
const key = c => JSON.stringify(Object.entries(c.colours).sort()), LAST = [CYCLE, OWN['places-swap'], 'U', "R' D' R D R' D' R D U' R' D' R D R' D' R D R' D' R D R' D' R D U"], all = new Map(), todo = [new Cube(SOLVED)];
all.set(key(todo[0]), todo[0]);
while (todo.length) { const c = todo.pop(); for (const s of LAST) { const n = c.copy().turn(s); if (!all.has(key(n))) { all.set(key(n), n); todo.push(n); } } }      // every cube with the white layer done, white at the bottom
let bad = 0;
if (all.size !== 648) { bad++; console.log(`WRONG: ${all.size} cubes, and there are 648`); }
for (const way of ['beginner', 'advanced']) {
  const seen = {}, turns = [];
  for (const start of all.values()) for (const y of ['', 'y', 'y2', "y'"]) {
    const cube = start.copy().turn(y), plays = []; let mine = null, n = 0, count = 0, holds = 0, held = false, hit;
    do { hit = next('places', cases, (at, f) => cube.see(at, f), mine, way); mine = hit.mine || null; if (hit.do === 'case') plays.push(hit.rule.case); if (hit.do === 'hold') held ||= holds++ > 0 || plays.length > 0; cube.turn((hit.moves || []).join(' ')); count += (hit.moves || []).filter(m => !/[xyz]/.test(m)).length; } while (!['done', 'none'].includes(hit.do) && ++n < 30);
    const low = [...'FRBL'].every((f, k) => cube.see('D' + ['FR', 'BR', 'BL', 'FL'][k], 'D') === 'W'), parity = plays.filter(c => c === 'places-parity').length;
    const once = way === 'advanced' ? plays.length <= 2 : parity <= 1 && plays.length - parity <= 2 && (!parity || plays[0] === 'places-parity') && !held;      // beginner: parity at most once and first, then the cycle, once or twice; one turn of the whole cube at most, and none after the first case
    if (hit.do !== 'done' || !low || !once) { if (bad++ < 5) console.log(`WRONG, ${way}: ${hit.do}, ${plays}, layer ${low}`); }
    const k = plays.join(' + ') || 'nothing to do'; seen[k] = (seen[k] || 0) + 1; turns.push(count);
  }
  console.log(`${way}: ${turns.length} cubes; ${Object.entries(seen).map(([k, v]) => `${k}: ${v}`).join('; ')}; turns: ${(turns.reduce((a, b) => a + b) / turns.length).toFixed(1)} on average, ${Math.max(...turns)} at most`);
}
console.log(bad ? `${bad} WRONG` : 'ok: every arrangement comes out, in both ways'); process.exit(bad ? 1 : 0);
