// Six photos -> the Skewb (src/assemble.js), with made-up readings: right photos in any order and any way round, unclear colours, squares read wrong, and Skewbs that turning can't give.   node test/assemble.mjs [scrambles, 60]
import { CELLS, Cube, FACES, SOLVED } from '../src/cube.js';
import { together } from '../src/assemble.js';
const N = +process.argv[2] || 60, rnd = n => Math.floor(Math.random() * n), CS = [...'WYGBRO'], SQUARE = { U: ['UULB', 'UURB', 'UURF', 'UULF'], F: ['FULF', 'FURF', 'FDRF', 'FDLF'], R: ['RURF', 'RURB', 'RDRB', 'RDRF'], B: ['BURB', 'BULB', 'BDLB', 'BDRB'], L: ['LULB', 'LULF', 'LDLF', 'LDLB'], D: ['DDLF', 'DDRF', 'DDRB', 'DDLB'] };
let bad = 0; const wrong = t => { bad++; console.log('WRONG', t); }; if (Object.values(SQUARE).flat().some(id => !CELLS.includes(id))) wrong('a square that is not there');
// how far the colours are from each other, about as light.js finds it
const PLACE = { W: [47, 0, 0], Y: [43, -8, 75], G: [29, -48, 30], B: [20, 20, -58], R: [21, 58, 28], O: [32, 45, 62] }, gauss = () => Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(2 * Math.PI * Math.random()), dist = p => Object.fromEntries(CS.map(c => [c, Math.min(45, Math.hypot(...p.map((v, k) => v - PLACE[c][k])))]));
const mixed = () => new Cube(SOLVED).turn(Array.from({ length: 40 }, () => ['R', "R'", 'L', "L'", 'y', 'side'][rnd(6)]).join(' '));
/** Six photos of it, in any order and any way round: [[colour of the centre, four triangles], ...] */
const photos = c => [...FACES].map(f => { const w = rnd(4); return [c.colours[f], ...SQUARE[f].map((_, k) => c.colours[SQUARE[f][(k + w) % 4]])]; }).sort(() => Math.random() - .5);
const read = (six, off = 0) => six.map(p => p.map((c, k) => (k ? dist(PLACE[c].map(v => v + off * gauss())) : Object.fromEntries(CS.map(x => [x, x === c ? 0 : 45]))))), ask = (six, d = read(six)) => together(d, six.map(p => p[0]));
const held = c => { const all = []; for (const a of ['', 'y', 'y2', "y'"]) for (const b of ['', 'side', 'side side', 'side side side', 'y side', "y' side"]) all.push(c.copy().turn(`${b} ${a}`)); return all.map(x => CELLS.map(id => x.colours[id]).join('')); }, key = c => held(c).sort()[0];
{ const s = new Set(held(mixed())); if (s.size !== 24) wrong(`24 ways to hold it, not ${s.size}`); }

{ const r = ask(photos(new Cube(SOLVED))); if (r.cubes.length !== 1 || !r.cubes[0].solved()) wrong(`the solved Skewb: ${r.cubes.length} fit`); for (let n = 0; n < 9; n++) { const c = new Cube(SOLVED).turn(['R', "L'", "R L"][n % 3]), r = ask(photos(c)); if (new Set(r.cubes.map(key)).size !== r.cubes.length || !r.cubes.some(x => key(x) === key(c))) wrong('few turns from solved'); } }
let many = 0, most = 0, time = 0;
for (let n = 0; n < N; n++) {
  const c = mixed(), six = photos(c), t = performance.now(), r = ask(six); time = Math.max(time, performance.now() - t);
  if (r.strain > 1e-6 || r.bent.length) wrong('clear photos, and it bends them'); if (!r.cubes.some(x => key(x) === key(c))) wrong('the right Skewb is not there'); if (new Set(r.cubes.map(key)).size !== r.cubes.length) wrong('one Skewb twice'); if (r.cubes.length > 1) many++; most = Math.max(most, r.cubes.length);
  for (const x of r.cubes) if (six[0][0] !== x.colours.F || SQUARE.F.some((id, k) => x.colours[id] !== six[0][k + 1])) wrong('the first photo is not in front as it was taken');
}
console.log(`clear photos: ${N} of ${N} found${bad ? ', but' : ''}; more than one Skewb fits ${many} times, at most ${most}; the slowest took ${Math.round(time)} ms`);
for (const off of [6, 10, 14]) { let ok = 0, each = 0, silent = 0; for (let n = 0; n < N; n++) { const c = mixed(), six = photos(c), d = read(six, off), r = ask(six, d), all = d.every((p, i) => p.every((q, k) => CS.reduce((a, b) => (q[b] < q[a] ? b : a)) === six[i][k])); if (all) each++; if (r.cubes.some(x => key(x) === key(c))) ok++; else if (r.gap > 10) silent++; } console.log(`unclear colours (${off}): right ${ok} of ${N}; square by square it would be ${each}; wrong and sure of it ${silent}`); if (ok < each) wrong('worse than square by square'); if (off === 6 && ok < N * .95) wrong('it must bear a little'); }
{ let ok = 0; for (let n = 0; n < N; n++) { const c = mixed(), six = photos(c), d = read(six), i = rnd(6), k = 1 + rnd(4), to = CS.filter(x => x !== six[i][k])[rnd(5)]; d[i][k] = dist(PLACE[to]); const r = ask(six, d); if (r.strain < 1e-6) wrong('a square read wrong, and nothing is bent'); if (r.cubes.some(x => key(x) === key(c))) ok++; } console.log(`one square of 24 read wrong: right ${ok} of ${N}, and it always shows`); }
{ let twisted = 0, swapped = 0; for (let n = 0; n < N; n++) {
  const c = mixed(), a = c.copy(), [x, y, z] = ['UURF', 'RURF', 'FURF']; [a.colours[x], a.colours[y], a.colours[z]] = [c.colours[y], c.colours[z], c.colours[x]]; if (ask(photos(a)).strain > 1e-6) twisted++;
  const b = c.copy(); [b.colours.U, b.colours.F] = [c.colours.F, c.colours.U]; if (ask(photos(b)).strain > 1e-6) swapped++;
} console.log(`no real Skewb: one corner twisted, noticed ${twisted} of ${N}; two centres exchanged, noticed ${swapped} of ${N}`); }
console.log(bad ? `${bad} wrong` : 'all right'); process.exit(bad ? 1 : 0);
