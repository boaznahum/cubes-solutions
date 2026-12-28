// By hand, each side held any way round (#203): the right cube is found, and only that one; as the reader holds it; and wrong cubes are still refused, with the fault framed.   node test/hand_turned.mjs [HOW_MANY]
import { solved, step } from '../src/cube.js';
import { mix } from '../src/live.js';
import { FIELDS, SIDES, SPOTS, asHeld, check, cubes, entered, possible, read, same } from '../src/hand.js';
import { OPEN } from '../src/way.js';
const N = +process.argv[2] || 200, bad = {}, wrong = t => { bad[t] = (bad[t] || 0) + 1; }; let seed = +process.argv[3] || 9; const random = () => (seed = seed * 48271 % 2147483647) / 2147483647, pick = l => l[Math.floor(random() * l.length)];
// the turn of a side, worked out here from the outlines on the page and not from the app's own table
const mid = SIDES.map(s => s.cells.map(([id, x, y, w, h, shape]) => { const l = [...shape.matchAll(/([\d.]+)% ([\d.]+)%/g)].map(m => [x + m[1] / 100 * w, y + m[2] / 100 * h]), at = k => l.reduce((a, v) => a + v[k], 0) / l.length - .5; return [id, at(0), at(1)]; }));
const TURN = mid.map(l => { const m = Object.fromEntries(l.map(([id, x, y]) => [id, l.map(([j, a, b]) => [Math.hypot(a + y, b - x), j]).sort((a, b) => a[0] - b[0])[0]])); if (Object.values(m).some(v => v[0] > .02) || new Set(Object.values(m).map(v => v[1])).size !== 13) wrong('a side is not the same after a quarter turn'); return m; });
const ids = SIDES.map(s => s.cells.map(c => c[0])), turn = (c, ks) => { const o = {}; ks.forEach((k, n) => { for (const id of ids[n]) { let to = id; for (let i = 0; i < k; i++) to = TURN[n][to][1]; if (c[id]) o[to] = c[id]; } }); return o; }, anyhow = () => SIDES.map(() => pick([0, 1, 2, 3]));
const real = moves => read(step([...mix(moves, random)].reduce((c, m) => step(c, m).next, step(solved(), OPEN).next), { kind: 'all', what: -60 }).next);
let before = 0, several = 0, other = 0, ms = 0, slow = 0; const timed = f => { const t = performance.now(), r = f(), d = performance.now() - t; ms += d; slow = Math.max(slow, d); return r; };
for (let n = 0; n < N; n++) {
  const c = real([0, 1, 2, 3, 4, 6, 10, 40][n % 8]), ks = anyhow(), x = turn(c, ks); if (possible(x).why) before++;
  const says = timed(() => check(x)), all = cubes(x); if (says.why || says.wrong.length) wrong(`a right cube is refused: ${says.why}`); if (!all.some(a => same(a.colours, c))) wrong('the right cube is not found'); if (all.length > 1) several++;
  const part = Object.fromEntries(FIELDS.filter(() => random() < .7).map(id => [id, x[id]])); if (check(part).why) wrong('a part of a right cube is refused');
  const side = n % 6, one = all.find(a => same(a.colours, c)); if (one) { const h = asHeld(one, side); if (!ids[side].every(id => h[id] === x[id])) wrong('the side in front is not as it was entered'); if (possible(h).why) wrong('as held: refused'); else if (n % 10 === 0) entered(h, side); }
  // wrong ones
  const c2 = { ...c }, id = pick(FIELDS); c2[id] = pick([...'OWYRGB'].filter(k => k !== c[id])); const y = turn(c2, ks), r = timed(() => check(y)), at = turn({ [id]: 'X' }, ks), there = Object.keys(at)[0]; if (!r.why) wrong('one wrong colour: not found'); else if (!r.wrong.includes(there)) wrong('one wrong colour: another place is framed');
  const kind = ['star', 'corner', 'leaf'][n % 3], l = SPOTS.filter(s => s.kind === kind), a = pick(l), b = pick(l.filter(s => s !== a && s.group === a.group)), z = { ...c }; a.fields.forEach((f, i) => { z[f] = c[b.fields[i]]; z[b.fields[i]] = c[f]; }); if (!same(z, c)) { const e = turn(z, ks); if (!timed(() => check(e)).why) { if (possible(z).why && cubes(e).every(o => { try { return !same(o.colours, z) && same(read(entered(o.colours)), o.colours) && ids.every((l, s) => [0, 1, 2, 3].some(k => { const b = turn(o.colours, ids.map((_, i) => (i === s ? k : 0))); return l.every(f => b[f] === e[f]); })); } catch { return false; } })) other++; else wrong(`two ${kind}s swapped: not found`); } }      // the same six sides, one of them turned, can be another real cube: then that one is shown, and the reader says no
}
console.log(`${N} right cubes, every side turned anyhow: ${before} of them were refused before #203; more than one cube fits: ${several}; a check takes ${Math.round(ms / N / 3 * 10) / 10} ms, at most ${Math.round(slow)}; two pieces swapped, and it is another real cube: ${other}`);
for (const [t, n] of Object.entries(bad)) console.log(`WRONG ${n} times: ${t}`); process.exit(Object.keys(bad).length ? 1 : 0);
