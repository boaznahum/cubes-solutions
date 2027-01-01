// The signs travel with their piece (#276), on 200 mixed cubes, both ways: after every turn each sign stands on its own corner, on a side that is seen if it has one; while the layer turns it goes from there to there without a jump, and it says the same until the row is over.   node test/travel.mjs
import { SOLVED, anyCube, random } from './_solved.mjs';
import { engine } from '../src/engine.js';
import { signs, signsAt } from '../src/guide.js';
import { cubeAt } from '../src/parts.js';
import { Drawing } from '../src/draw.js';
import { PLACE, SPIN, carry, quarters, spec } from '../src/cube.js';
import { hidden } from '../src/render.js';
const E = engine(SOLVED()), rnd = random(276); let rows = 0, rode = 0, seen = 0, gone = 0, bad = 0; const wrong = t => { if (bad++ < 10) console.log('WRONG', t); }, ride = Drawing.prototype.riding, apart = (a, b) => Math.hypot(...a.map((v, i) => v - b[i]));
for (let i = 0; i < 200; i++) { const c = anyCube(rnd); for (const way of ['beginner', 'advanced']) for (const p of E.solve(c, way)) {
  const first = signsAt(p, E, 0), name = `cube ${i} ${way} ${p.sub} ${p.kind}`; if (!first.length || !p.moves.length) continue; rows++;
  p.moves.forEach((m, k) => {
    const now = signsAt(p, E, k), next = signsAt(p, E, k + 1), cube = cubeAt(p, k + 1), [axis, layers] = spec(m), full = quarters(m) * Math.PI / 2, to = carry(m);
    now.forEach((s, n) => {
      const t = next[n]; if (t.pair !== s.pair || !t.ids.every(id => E.pairAt(cube, s.pair).includes(id))) wrong(`${name}, turn ${k + 1}: the sign of ${s.pair} is on another piece`);
      if (k + 1 < p.moves.length && t.kind !== s.kind) wrong(`${name}: ${s.pair} says something else in the middle of the row`); if (hidden(t.ids[0]) && E.pairAt(cube, s.pair).some(id => !hidden(id) && PLACE[id].join() === PLACE[t.ids.find(x => PLACE[x].every(v => v)) || t.ids[0]].join())) wrong(`${name}: ${s.pair} on a hidden side, though one is seen`);
      let was = null; const turns = layers.includes(PLACE[s.ids[0]][axis]); rode += turns; for (let f = 0; f <= 20; f++) { const { p: at, alpha } = ride(s.ids, { axis, layers, angle: full * f / 20 }); if (was && apart(at, was) > Math.abs(full) / 20 * 2.3) wrong(`${name}: ${s.pair} jumps`); was = at; alpha ? seen++ : gone++; if (!f && !hidden(s.ids[0]) && alpha < .99) wrong(`${name}: ${s.pair} goes out when the turn begins`); }
      const end = s.ids.map(id => to[id]); if (!hidden(end[0])) { const r = ride(s.ids, { axis, layers, angle: full }); if (!r.alpha) wrong(`${name}: ${s.pair} is not seen at the end of ${m}`); const mid = [0, 1, 2].map(i => (SPIN[end[0]][i] ? SPIN[end[0]][i] * 1.5 : end.reduce((v, id) => v + PLACE[id][i], 0) / end.length)); if (apart(r.p, mid) > .01) wrong(`${name}: ${s.pair} ends beside its tile after ${m}`); }
    });
  });
  const last = Object.fromEntries(signs(p, cubeAt(p), E).map(s => [s.pair, s.kind])); for (const s of signsAt(p, E, p.moves.length)) if (last[s.pair] !== s.kind) wrong(`${name}: after the row ${s.pair} says ${s.kind}`);
} }
console.log(`${bad ? 'WRONG' : 'ok'}  ${rows} rows; a sign rode with ${rode} turns; seen in ${Math.round(seen / (seen + gone) * 100)}% of the pictures in between`); process.exit(bad ? 1 : 0);
