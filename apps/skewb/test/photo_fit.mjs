// How many Skewbs fit the same six photos (#149)? The centres move, so a centre doesn't say which face a photo shows. Each photo is taken as read without a mistake.
// Three ways to take them: "free" = any order, any way round; "order" = it is known which face each photo shows, not which way round; "held" = also the way round of all but one of them.
//   node test/photo_fit.mjs [scrambles, 300]        (about a minute: it first finds all 3,149,280 Skewbs)
import { together } from '../src/assemble.js';
import { AXIS, CELLS, CORNERS, Cube, FACES, SOLVED } from '../src/cube.js';
const N = +process.argv[2] || 300, MOVES = ['R', 'L'], at = Object.fromEntries(CELLS.map((id, i) => [id, i])), code = Object.fromEntries('WYGBRO'.split('').map((c, i) => [c, i]));
/** The squares that a move brings to each square. */
const perm = moves => { const from = {}, c = new Cube(SOLVED); for (const id of CELLS) c.colours[id] = id; const t = c.turn(moves); return CELLS.map(id => at[t.colours[id]]); };
const then = (a, p) => { const o = new Uint8Array(30); for (let i = 0; i < 30; i++) o[i] = a[p[i]]; return o; };
const turns = []; for (const m of MOVES) for (const y of ['', 'y', 'y2', "y'"]) for (const t of [m, m + "'"]) turns.push(perm(`${y} ${t}`.trim()));
const spins = new Map(); { let row = [Uint8Array.from({ length: 30 }, (_, i) => i)]; const key = a => a.join(); spins.set(key(row[0]), row[0]); while (row.length) { const next = []; for (const a of row) for (const m of ['y', 'side']) { const b = then(a, perm(m)); if (!spins.has(key(b))) { spins.set(key(b), b); next.push(b); } } row = next; } }
const SPIN = [...spins.values()]; if (SPIN.length !== 24) throw new Error('24 ways to hold it, not ' + SPIN.length);
/** One name for a Skewb, however it is held: the corner white-green-red goes to one place. */
const det = ([a, b, c]) => a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
const corner = CORNERS.map(c => { const f = [...c]; return (det(f.map(x => AXIS[x])) > 0 ? f : [f[0], f[2], f[1]]).map(x => at[x + c]); }), solved = Uint8Array.from(CELLS, id => code[SOLVED[id] ?? new Cube(SOLVED).colours[id]]);
// each corner's squares, all the same way round
const home = corner[0], first = home.map(i => solved[i]);
const name = a => { for (const s of SPIN) if (first.every((c, k) => a[s[home[k]]] === c)) { let hi = 0, lo = 0; for (let i = 0; i < 15; i++) { hi = hi * 6 + a[s[i]]; lo = lo * 6 + a[s[i + 15]]; } return `${hi.toString(36)}.${lo.toString(36)}`; } return null; };
const held = a => { for (const s of SPIN) if (first.every((c, k) => a[s[home[k]]] === c)) return then(a, s); };
const all = new Set([name(solved)]); let row = [solved]; while (row.length) { const next = []; for (const a of row) for (const t of turns) { const b = then(a, t), n = name(b); if (!all.has(n)) { all.add(n); next.push(held(b)); } } row = next; }
console.log(`${all.size} Skewbs in all`); if (all.size !== 3149280) process.exit(1);
/** The four quarter turns of one photo: the squares of a face, clockwise. */
const Y = perm('y'), top = [CELLS.findIndex(id => id.length > 1 && id[0] === 'U')]; while (top.length < 4) top.push(Y[top[top.length - 1]]);
const CLOCK = CELLS[top[(top.findIndex(i => CELLS[i] === 'UULB') + 1) % 4]] === 'UURB';      // the squares of a face as seen from outside
const face = FACES.split('').map(f => { const s = SPIN.find(s => s[at.U] === at[f]); return { centre: at[f], ring: top.map(i => s[i]) }; }); if (face.some(f => new Set(f.ring).size !== 4 || f.ring.some(i => CELLS[i][0] !== CELLS[f.centre]))) throw new Error('a face');
const real = new Set(CORNERS.flatMap((_, k) => { const [a, b, c] = corner[k].map(i => solved[i]); return [[a, b, c], [b, c, a], [c, a, b]].map(x => x.join('')); })), any = t => [...t].sort().join('');
/** All Skewbs that these photos can be. ways(face, photo): which quarter turns are possible, [] for none. */
function fits(photos, ways) {
  const out = new Set(), a = new Uint8Array(30).fill(9);
  const go = (f, used) => {
    if (f === 6) { const n = name(a); if (n && all.has(n)) out.add(n); return; }
    for (let p = 0; p < 6; p++) if (!(used >> p & 1)) for (const w of ways(f, p)) {
      a[face[f].centre] = photos[p][0]; for (let k = 0; k < 4; k++) a[face[f].ring[k]] = photos[p][1 + (k + w) % 4];
      const seen = new Set(); if (corner.every(c => { const t = c.map(i => a[i]); if (t.includes(9)) return new Set(t.filter(x => x < 9)).size === t.filter(x => x < 9).length; if (!real.has(t.join('')) || seen.has(any(t))) return false; seen.add(any(t)); return true; })) go(f + 1, used | 1 << p);
      for (const i of [face[f].centre, ...face[f].ring]) a[i] = 9;
    }
  };
  go(0, 0); return out;
}
const Q = [0, 1, 2, 3], WAYS = { free: (f, p) => (p === 0 && f ? [] : f ? Q : p ? [] : [0]), order: (f, p) => (f === p ? Q : []), held: (f, p) => (f === p ? (f ? [0] : Q) : []) };
const M = ['R', "R'", 'L', "L'", 'y', "y'"], count = Object.fromEntries(Object.keys(WAYS).map(k => [k, []]));
for (let n = 0; n < N; n++) {
  let a = solved; for (let k = 0; k < 40; k++) a = then(a, perm(M[Math.floor(Math.random() * 6)]));
  const photos = face.map(f => [a[f.centre], ...f.ring.map(i => a[i])]);
  for (const [k, ways] of Object.entries(WAYS)) { const r = fits(photos, ways); if (!r.has(name(a))) throw new Error('the right Skewb is not among them: ' + k); count[k].push(r.size);
    if (k === 'free') { const L = [...'WYGBRO'], found = together(photos.map(([c, ...ring]) => [c, ...(CLOCK ? ring : ring.reverse())].map(q => Object.fromEntries(L.map((c, i) => [c, i === q ? 0 : 30])))), photos.map(p => L[p[0]])), mine = found.cubes.map(x => name(Uint8Array.from(CELLS, id => code[x.colours[id]]))); if (found.strain || mine.length !== r.size || mine.some(x => !r.has(x))) throw new Error(`src/assemble.js finds ${mine.length} Skewbs, and there are ${r.size}`); } }
}
for (const [k, c] of Object.entries(count)) { const s = c.slice().sort((x, y) => x - y); console.log(`${k.padEnd(5)}: only one Skewb fits in ${Math.round(100 * c.filter(x => x === 1).length / N)} of 100; 2 to 4 in ${Math.round(100 * c.filter(x => x > 1 && x < 5).length / N)}; half of them up to ${s[N >> 1]}, the most ${s[N - 1]}`); }
console.log('src/assemble.js finds the same Skewbs, each time');
