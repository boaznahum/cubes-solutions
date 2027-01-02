// The numbers of "Play with the cube" (#279), without a page: src/touch.js against the cube.   node test/touch.mjs
// For every square that is seen, from many sides, a finger along each layer gives the move that takes this square the way of the finger; the letters on the buttons mean the sides as they are seen, and back again.
import { CELLS, Cube, PLACE, SOLVED, SPIN, carry, quarters } from '../src/cube.js';
import { angle, asCube, asSeen, held, inverse, look, meant, quartersAt, round, touched } from '../src/touch.js';
const dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0); let bad = 0; const ok = (what, yes, more = '') => { if (!yes) bad++; console.log(yes ? 'ok   ' : 'WRONG', what, more); };
let n = 0, wrong = 0, unclear = 0;
for (let yaw = 5; yaw < 360; yaw += 20) for (const pitch of [-60, -35, 15, 35.26, 60]) { const v = { yaw, pitch }, L = look(v);
  for (const id of CELLS) { const s = SPIN[id], axis = s.findIndex(Boolean); if (dot(s, L.eye) < .2) continue;
    const P = PLACE[id].map((x, i) => x + s[i] * .5), to = p => [dot(p, L.right), dot(p, L.up)], hit = touched(to(P), v, 1.5); if (!hit || hit.axis !== axis || hit.side !== s[axis]) { wrong++; continue; }
    for (const a of [0, 1, 2].filter(a => a !== axis)) for (const sign of [1, -1]) { n++; const e = [0, 0, 0]; e[a] = sign; const way = [e[1] * s[2] - e[2] * s[1], e[2] * s[0] - e[0] * s[2], e[0] * s[1] - e[1] * s[0]], d = to(way), m = meant(hit, d, v, 3); if (!m) { unclear++; continue; } if (m.axis !== a || m.layer - 1 !== PLACE[id][a] || Math.sign(angle(m, d)) !== sign) wrong++; } } }
ok('every finger along a layer means that layer, that way', n > 8000 && !wrong && unclear < n / 10, `${n} swipes, ${wrong} wrong, ${unclear} not clear`);
const ALL = [...'UDFBRLMESxyz'].flatMap(c => ['', "'", '2'].map(t => c + t)), same = (a, b) => CELLS.every(id => a.colours[id] === b.colours[id]), at = c => new Cube(Object.fromEntries(CELLS.map(id => [id, id]))).turn(c);
// the cube turned k quarters under the eye: what the reader sees as `m` is the move of the cube asCube(m, k): turning the whole cube first and doing m, or doing asCube(m, k) first, gives the same
const k0 = [0, 1, 2, 3].map(k => ['', 'y', 'y2', "y'"].find(y => [0, 1, 2, 3].includes(k) && ALL.every(m => same(at(`${asCube(m, k)} ${y}`), at(`${y} ${m}`)))));
ok('the letters follow the eye, for all 36 moves from all four sides', k0.every(y => y !== undefined) && new Set(k0).size === 4, JSON.stringify(k0));
ok('and written back they are the same', [0, 1, 2, 3].every(k => ALL.every(m => asSeen(asCube(m, k), k) === m)));
ok('a row written back takes the cube back', same(at("R U2 F' M S2 x y' " + inverse("R U2 F' M S2 x y'")), at('')));
ok('M goes as L, S as F, E as D', quarters('M') === quarters('L') && quarters('S') === quarters('F') && quarters('E') === quarters('D') && same(at("L' M' R"), at('x')) && same(at("F S B'"), at('z')) && same(at("U E' D'"), at('y')) && carry('M').F11 === 'F11');
ok('a little goes back, a flick counts, past the half goes on', quartersAt(.5, 0) === 0 && quartersAt(.3, .004) === 1 && quartersAt(.3, -.004) === 0 && quartersAt(-1, 0) === -1 && quartersAt(3, 0) === 2);
ok('the first view turns nothing', held({ yaw: 45, pitch: 35.26438968 }).every((v, i) => Math.abs(v - (i % 4 ? 0 : 1)) < 1e-6) && round(45) === 0 && round(-45) === 3 && new Cube(SOLVED).solved());
process.exit(bad ? 1 : 0);
