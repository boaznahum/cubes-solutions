// Six photos, each face any way round: does the app put the one real cube together? Perfect colours, so only assemble.js is tested (#53).   node test/ways_round.mjs [N]
// The ready cubes, and N cubes turned at random from the solved one (a full scramble), each with other faces turned.
import fs from 'node:fs';
import { ready } from '../src/bank.js';
import { assemble, COLOUR_OF, judge, fits } from '../src/assemble.js';
import { CELLS, Cube, kind, pieceOf } from '../src/cube.js';
const N = +(process.argv[2] || 60), RGB = { Y: [228, 223, 53], W: [220, 218, 216], B: [90, 164, 216], G: [47, 159, 80], R: [189, 47, 69], O: [238, 122, 44] };
let seed = 7; const rnd = n => { seed = (seed * 48271) % 2147483647; return seed % n; }, spin = k => (k % 5) * 5 + 4 - Math.floor(k / 5);
const TURNS = [...'UDFBRL'].flatMap(f => [f, f + 'w']).flatMap(m => ['', "'", '2'].map(t => m + t));
/** turns: 120 = a full scramble; few: near the solved cube, where many faces look the same after a turn. */
function scrambled(turns = 120) {
  const c = new Cube(Object.fromEntries(CELLS.map(id => [id, COLOUR_OF[id[0]]])), [...'FRBL'].flatMap(f => ['1', '2', '3', '4'].map(k => [`${f}1${k}`, `${f}2${k}`])));      // column 5 is the next face's column 1
  for (let n = 0; n < turns;) { const m = TURNS[rnd(36)]; if (!c.blocked(m)) { c.turn(m); n++; } }
  for (const m of ['', 'z', "z'", 'z2', 'x', "x'"]) if (c.copy().turn(m).colours.U33 === 'Y') { c.turn(m); break; }
  while (c.colours.F33 !== 'B') c.turn('y');
  return c;
}
/** The six photos as readFace gives them, face f turned by a quarter `ways[f]` times, in a mixed order. */
function photos(cube, ways) {
  const long = cube.long(), joins = [];
  return [...'LUBDRF'].map((f, i) => {
    let ids = [...Array(25)].map((_, k) => `${f}${Math.floor(k / 5) + 1}${k % 5 + 1}`);
    for (let n = 0; n < ways[i]; n++) { const o = []; ids.forEach((id, k) => { o[spin(k)] = id; }); ids = o; }
    const pairs = []; ids.forEach((id, k) => [k % 5 < 4 ? k + 1 : -1, k + 5].forEach(j => { if (j > 0 && j < 25) pairs.push([k, j, long[id] === ids[j] ? 1 : 0]); }));
    return { squares: ids.map(id => RGB[cube.colours[id]]), joins: pairs };
  });
}
const look = c => CELLS.map(id => c.colours[id]).join('') + c.look().sort().join();
let bad = 0, n = 0; const asked = new Map(), ready22 = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))).length;
const cubes = [...JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))).map(ready).map(c => { while (c.colours.F33 !== 'B') c.turn('y'); return c; }), ...Array.from({ length: N }, () => scrambled()), ...Array.from({ length: N }, (_, i) => scrambled(i % 8))];
for (const [i, cube] of cubes.entries()) for (const k of [0, 1, 2]) {
  n++; const ways = [0, 1, 2, 3, 4, 5].map(j => (k ? rnd(4) : j === 1 ? i % 4 : 0)), got = assemble(photos(cube, ways));
  // more than one cube fits: the reader sees them all and taps the right one, so it must be there
  const all = got.cube ? fits(got.cube) : []; if (all.length > 1) { const what = i < ready22 ? 'ready cubes' : i < ready22 + N ? 'full scrambles' : 'near solved', f = [...'UDFBRL'].filter(f => new Set(all.map(c => CELLS.filter(id => id[0] === f).map(id => c.colours[id]).join(''))).size > 1).join(''), t = `${what}: ${all.length} cubes, face ${f}`; asked.set(t, (asked.get(t) || 0) + 1); }
  if (got.error || got.bad || got.badTiles || got.unsure || !all.some(c => look(c) === look(cube))) { bad++; if (bad < 9) console.log(`cube ${i}, turned ${ways}: ${got.error || `bad ${got.bad}, ${CELLS.filter(id => got.cube.colours[id] !== cube.colours[id]).length} squares wrong`}`); }
}
for (const [i, c] of cubes.entries()) for (const q of [c, c.copy().turn('y')]) { const j = judge(q); if (j.bad || j.unsure) { bad++; console.log(`cube ${i}: a good cube is blamed, bad ${j.bad}, ${j.odd}`); } }      // also not from photos
console.log(`${n} sets of six photos, ${bad} put together wrongly; the reader is asked:\n${[...asked].sort().map(([t, n]) => `  ${n} times, ${t}`).join('\n')}`);
process.exit(bad ? 1 : 0);
