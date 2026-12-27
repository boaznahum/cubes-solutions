// The reader turned a layer (one to three turns) after some of the photos: the six photos are then no real cube. The app must say so, never make another cube of them in silence.   node test/turned_between.mjs [N], PART=0..3: other cubes, so that four can run at once
// The squares are a little uneven, as in a real photo: each photo and each square brighter or darker. Written for the shared photo reader (#140), which looks for the nearest real cube when a lamp shines on the stickers.
import { assemble, COLOUR_OF, fits } from '../src/assemble.js';
import { CELLS, Cube } from '../src/cube.js';
const N = +(process.argv[2] || 40), RGB = { Y: [228, 223, 53], W: [220, 218, 216], B: [90, 164, 216], G: [47, 159, 80], R: [189, 47, 69], O: [238, 122, 44] };
let seed = 7 + 1000 * +(process.env.PART || 0); const rnd = n => { seed = (seed * 48271) % 2147483647; return seed % n; }, spin = k => (k % 5) * 5 + 4 - Math.floor(k / 5);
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
const look = c => CELLS.map(id => c.colours[id]).join('') + c.look().sort().join(), uneven = f => { const p = .8 + rnd(40) / 100; return { ...f, squares: f.squares.map(q => { const k = p * (.9 + rnd(21) / 100); return q.map(v => Math.min(255, v * k + rnd(9) - 4)); }) }; };
let silent = 0, noticed = 0, right = 0, same = 0, good = 0, blamed = 0;
for (let i = 0; i < N; i++) {
  const a = scrambled(i % 3 ? 120 : i % 20), b = a.copy(), ways = [0, 1, 2, 3, 4, 5].map(() => rnd(4)); for (let t = 0; t < 1 + i % 3;) { const m = TURNS[rnd(36)]; if (!b.blocked(m)) { b.turn(m); t++; } }
  const A = photos(a, ways).map(uneven), B = photos(b, ways).map(uneven), first = 1 + rnd(5), mix = A.map((f, k) => (k < first ? f : B[k]));
  const was = [a, b].map(c => { const d = c.copy(); return look(d); }), all = r => (r.cube ? fits(r.cube).map(look) : []);
  const w = assemble(A); if (w.error || w.bad || w.unsure || !all(w).includes(was[0])) { blamed++; } else good++;      // the photos of one cube, uneven: still right?
  const r = assemble(mix); if (r.error || r.bad || r.badTiles || r.unsure) noticed++; else if (all(r).some(x => was.includes(x))) right++; else {
    // a real cube that is neither: only a fault if the photos show something else
    const seen = mix.map(f => f.squares.length), cube = r.cube, ids = f => CELLS.filter(id => id[0] === f).sort().map(id => cube.colours[id]).join(''), turn = s => [...s].map((_, k) => s[(4 - k % 5) * 5 + Math.floor(k / 5)]).join('');
    const shown = mix.map((_, k) => { const f = 'LUBDRF'[k], c = k < first ? a : b; let s = CELLS.filter(id => id[0] === f).sort().map(id => c.colours[id]).join(''); return [0, 1, 2].reduce(l => [...l, turn(l[l.length - 1])], [s]); });
    if (shown.every(l => [...'UDFBRL'].some(f => l.includes(ids(f))))) same++; else { silent++; if (silent < 6) console.log(`SILENT: cube ${i}, ${1 + i % 3} turns after photo ${first}`); }
  }
}
console.log(`${N} cubes: photos of one cube, uneven light: ${good} right, ${blamed} blamed or wrong. A layer turned between the photos: ${noticed} noticed, ${right} still the right cube, ${same} real cubes with exactly these six faces, ${silent} wrong in silence`);
process.exit(silent ? 1 : 0);
