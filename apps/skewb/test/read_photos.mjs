// The whole way: six drawn photos -> the faces -> their colours -> the Skewb.   node test/read_photos.mjs [scrambles of each kind, 6] [WORD: only kinds with it] [seed] [plastic]
// plastic: a stickerless Skewb, as the real one: no black lines, so the reader taps the four corners, up to 4% of a side beside them.
// Right: the Skewb is found, alone or among those that the reader is asked about. Asked for new photos: allowed, but counted. A wrong Skewb without a word: never.
import { CELLS, Cube, FACES, SOLVED } from '../src/cube.js';
import { assemble } from '../src/assemble.js';
import { findFace, readFace } from '../src/photos.js';
import { KINDS, draw, random } from './draw_photo.mjs';
const S = { U: ['UULB', 'UURB', 'UURF', 'UULF'], F: ['FULF', 'FURF', 'FDRF', 'FDLF'], R: ['RURF', 'RURB', 'RDRB', 'RDRF'], B: ['BURB', 'BULB', 'BDLB', 'BDRB'], L: ['LULB', 'LULF', 'LDLF', 'LDLB'], D: ['DDLF', 'DDRF', 'DDRB', 'DDLB'] };
const N = +process.argv[2] || 6, word = process.argv[3] || '', r = random(+process.argv[4] || 11), n = k => Math.floor(r() * k), held = c => { const all = []; for (const a of ['', 'y', 'y2', "y'"]) for (const b of ['', 'side', 'side side', 'side side side', 'y side', "y' side"]) { const x = c.copy().turn(`${b} ${a}`); all.push(CELLS.map(id => x.colours[id]).join('')); } return all.sort()[0]; };
const plastic = process.argv[5] === 'plastic'; let bad = 0, slow = 0; const wrong = t => { bad++; console.log('WRONG', t); }, mixed = () => new Cube(SOLVED).turn(Array.from({ length: 40 }, () => ['R', "R'", 'L', "L'", 'y', 'side'][n(6)]).join(' '));
const photos = c => [...FACES].map(f => { const w = n(4); return [c.colours[f], ...S[f].map((_, k) => c.colours[S[f][(k + w) % 4]])]; }).map(x => [r(), x]).sort((a, b) => a[0] - b[0]).map(x => x[1]);
let faces = 0, all = 0; const read = (six, of) => six.map(face => { const { img, q } = draw(face, { ...of(), plastic }, r), side0 = Math.hypot(q[0][0] - q[1][0], q[0][1] - q[1][1]), g = plastic ? { sure: true, q: q.map(p => { const a = r() * 7, d = r() * .04 * side0; return [p[0] + d * Math.cos(a), p[1] + d * Math.sin(a)]; }) } : findFace(img), side = Math.hypot(q[0][0] - q[1][0], q[0][1] - q[1][1]); all++; if (g.sure && [0, 1, 2, 3].some(w => q.every((p, k) => Math.hypot(p[0] - g.q[(k + w) % 4][0], p[1] - g.q[(k + w) % 4][1]) < side * .08))) faces++; return readFace(img, g.q); });
const solve = (f) => { const t = performance.now(), x = assemble(f); slow = Math.max(slow, performance.now() - t); return x; };
for (const [kind, make] of Object.entries(KINDS)) if (kind.includes(word) && !(plastic && kind.includes('lines'))) {
  let alone = 0, among = 0, again = 0, silent = 0, warned = 0, framed = 0; faces = all = 0;
  for (let i = 0; i < N; i++) { const c = mixed(), x = solve(read(photos(c), make(r))); if (x.error) again++; else if (x.cubes.some(y => held(y) === held(c))) { x.cubes.length > 1 ? among++ : alone++; if (x.unsures[0].length) framed++; } else if (x.unsures[0].length || x.cubes.length > 1) warned++; else silent++; }
  console.log(`${kind}: ${faces} of ${all} faces found; the right Skewb ${alone}, among several ${among} (with orange frames ${framed}); new photos ${again}; wrong with a warning ${warned}, wrong without a word ${silent}`); if (silent) wrong(kind);
}
if (!word) {
  const plain = KINDS['a warm lamp'];
  { let ok = 0; for (let i = 0; i < N; i++) { const six = photos(mixed()), a = n(6), b = (a + 1 + n(5)) % 6, missing = six[b][0]; six[b] = [six[a][0], ...[1, 2, 3, 0].map(k => six[a][k + 1])]; const x = solve(read(six, plain(r))); if (x.error === 'twice' && x.twice.join() === six[a][0] && x.missing.join() === missing) ok++; else if (!x.error && !x.unsures[0].length && x.cubes.length === 1) wrong('one face twice, and it says nothing'); } console.log(`one face photographed twice: said so, with the right colours, ${ok} of ${N}`); }
  { let said = 0, one = 0; for (let i = 0; i < N; i++) { const c = mixed(), a = photos(c), b = photos(c.copy().turn(['R', 'L'][n(2)])), x = solve(read(a.map(f => (r() < .5 ? f : b.find(g => g[0] === f[0]))), plain(r))); if (x.error || x.cubes.length > 1 || x.unsures[0].length) said++; else one++; } console.log(`turned between the photos: noticed ${said} of ${N}; in ${one} the photos are those of a real Skewb`); }
}
console.log(`the slowest took ${Math.round(slow)} ms`, bad ? `\n${bad} wrong` : '\nall right'); process.exit(bad ? 1 : 0);
