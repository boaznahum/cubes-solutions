// Is there a cube that six photos, or its colours alone (entered by hand), can't tell from another one, whichever way round each side was held? All 1,108,800 are compared. No: so the app needs no page "Which one is your cube?".
//   node test/all_cubes.mjs [lines]      without `lines` only the colours; about 20 seconds
import { FACES } from '../src/cube.js';
import { LINES, WAY, cell, real } from '../src/real.js';
import { SOLVED } from './_solved.mjs';
const cubes = real(SOLVED()), lines = process.argv[2] === 'lines', orders = [], C = 'WBOYGR';
(function put(o, odd) { if (o.length === 7) { orders.push([o, !odd]); return; } for (let j = 0; j < 7; j++) if (!o.includes(j)) put([...o, j], odd ^ (o.filter(x => x > j).length & 1)); })([], 0);
const colours = cubes.pairs.map(p => p.map(id => C.indexOf(SOLVED().colours[id]))), seen = new Set(), NR = Object.fromEntries([...FACES].flatMap((f, i) => WAY[0].map(k => [cell(f, k), i * 9 + k])));
let n = 0, twice = 0;
for (const s of cubes.shapes) {
  const look = new Uint8Array(54), slots = s.slots.map(l => l.map(id => NR[id])), joined = [...FACES].map(f => WAY.map(w => LINES.map(([a, b]) => { const at = LINES.findIndex(([c, d]) => c === Math.min(w[a], w[b]) && d === Math.max(w[a], w[b])); return s.lines[f] >> at & 1; }).join('')));
  for (const [id, c] of s.rest) look[NR[id]] = C.indexOf(c);
  for (const [o, even] of orders) {
    if (even !== s.even) continue; slots.forEach((l, i) => l.forEach((at, k) => { look[at] = colours[o[i]][k]; }));
    let key = ''; for (let f = 0; f < 6; f++) { let least = Infinity; for (let w = 0; w < 4; w++) { let v = 0; for (let k = 0; k < 9; k++) v = v * 6 + look[f * 9 + WAY[w][k]]; if (lines) v = v * 4096 + parseInt(joined[f][w], 2); if (v < least) least = v; } key += least.toString(36) + ' '; }
    n++; if (seen.has(key)) twice++; else seen.add(key);
  }
}
console.log(`${n} cubes, ${twice} look like another one (${lines ? 'colours and long tiles' : 'colours alone'})`); process.exit(n === 1108800 && !twice ? 0 : 1);
