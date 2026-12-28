// How many of the 78 fields of a cube entered by hand are already sure from the sides before (#188), for mixed cubes.   node build/hand_taps.mjs [HOW_MANY]
// A corner: from two of its colours. A leaf and a star: when only one real piece is left for the place.
import { solved, step } from '../src/cube.js';
import { mix } from '../src/live.js';
import { SIDES, SPOTS, HOME, read } from '../src/hand.js';
import { OPEN } from '../src/way.js';
const N = +process.argv[2] || 200, fits = (cols, know) => cols.every((k, i) => !know[i] || know[i] === k), corner = SIDES.map(() => 0), other = SIDES.map(() => 0), GROUP = Object.fromEntries(SPOTS.map(s => [s.q, s.group]));
for (let n = 0; n < N; n++) {
  const all = read(step(mix(40).reduce((c, m) => step(c, m).next, step(solved(), OPEN).next), { kind: 'all', what: -60 }).next), got = {};
  SIDES.forEach((s, i) => {
    const mine = Object.fromEntries(s.cells.map(([id]) => [id, 1])), full = SPOTS.find(x => x.kind === 'leaf' && x.fields.every(id => got[id])), side = full && +(GROUP[HOME.get('leaf' + full.fields.map(id => got[id]).join(''))] !== full.group);
    const can = Object.fromEntries(SPOTS.map(x => [x.q, [...HOME].filter(([k, p]) => k.startsWith(x.kind) && (x.kind === 'star' || full && +(GROUP[p] !== x.group) === side)).map(([k, p]) => [[...k.slice(x.kind.length)], p]).filter(([cols]) => fits(cols, x.fields.map(id => got[id])))]));
    for (let more = true; more;) { more = false; for (const x of SPOTS) { const left = new Set(can[x.q].map(c => c[1])); if (left.size === 1) for (const y of SPOTS) if (y !== x && can[y.q].some(c => left.has(c[1]))) { can[y.q] = can[y.q].filter(c => !left.has(c[1])); more = true; } } }
    for (const x of SPOTS) if (can[x.q].length === 1) for (const id of x.fields) if (mine[id] && !got[id]) (x.kind === 'corner' ? corner : other)[i] += 1 / N;
    s.cells.forEach(([id]) => { got[id] = all[id]; });
  });
}
const show = l => l.map(x => x.toFixed(1)).join('  '); console.log(`sure when each of the six sides begins, of its 13:\n  corners ${show(corner)}\n  leaves and star ${show(other)}`);
