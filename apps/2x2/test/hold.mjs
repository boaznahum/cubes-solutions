// "Which one is your cube?": does the photo there say how to hold the cube?   node test/hold.mjs [N]
// Every cube on the page has the photo's face in front as it was taken; when it is said to be clear, no other way to hold any of them looks like the photo; "half": just one other way, half round.
import { Cube, SOLVED } from '../src/cube.js';
import { assemble } from '../src/assemble.js';
import { scramble } from './solve.mjs';
const N = +(process.argv[2] || 300), RGB = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 100, 205], G: [50, 165, 80], R: [195, 40, 52], O: [244, 125, 38] }, K = ['11', '12', '21', '22'], TURN = [2, 0, 3, 1], MOVES = ['U', 'R', 'F'];
const HOLDS = ['', 'x', 'x2', "x'", 'z', "z'"].flatMap(a => ['', ' y', ' y2', " y'"].map(b => (a + b).trim())), count = {}, photo = {}; let bad = 0;
const short = []; for (const a of MOVES) for (const t of ['', '2', "'"]) { short.push(a + t); for (const b of MOVES) if (b !== a) for (const u of ['', '2', "'"]) short.push(`${a + t} ${b + u}`); }
const all = [...Array(N).keys()].map(k => ['any', scramble(k + 1)]).concat(short.map(s => ['nearly solved', s]));
all.forEach(([kind, s], n) => {
  const c = new Cube(SOLVED).turn(s).colours, faces = [...'UDFBRL'].sort((a, b) => ((a.charCodeAt() * 7 + n * 13) % 17) - ((b.charCodeAt() * 7 + n * 13) % 17)).map((f, i) => { let q = K.map(k => c[f + k]); for (let w = (n + i * 3) % 4; w; w--) q = TURN.map(j => q[j]); return q; });
  const r = assemble(faces.map(q => ({ squares: q.map(x => RGB[x]) }))); if (!r.cubes || r.cubes.length < 2) return;
  const { photo: p, clear } = r.front, key = `${kind}: ${clear}`; count[key] = (count[key] || 0) + 1; photo[p + 1] = (photo[p + 1] || 0) + 1;
  for (const cube of r.cubes) { const looks = t => K.every((k, i) => t.colours['F' + k] === faces[p][i]), ways = HOLDS.filter(m => looks(cube.copy().turn(m))).length; if (!looks(cube) || (clear === 'yes' && ways !== 1) || (clear === 'half' && ways !== 2) || (clear === 'no' && ways < 2)) { bad++; console.log('WRONG', s, clear, ways); } }
});
console.log(`of ${all.length} cubes, more than one fits:`, JSON.stringify(count), 'the photo that is shown:', JSON.stringify(photo)); console.log(bad ? `${bad} WRONG` : 'all right'); process.exit(bad ? 1 : 0);
