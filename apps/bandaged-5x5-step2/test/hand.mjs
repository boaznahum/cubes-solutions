// Entered by hand (#188), without a page: the sides, where the long tiles lie, and the check after each tap.   node test/hand.mjs [CUBES]
import { CENTRES, SIDES, check, cubes, heldAt, possible, tilesIn, tilesOf } from '../src/hand.js';
import { judge, NAMES } from '../src/assemble.js';
import { CELLS, Cube, kind, PIECES } from '../src/cube.js';
import { scramble } from '../src/scramble.js';
import { missing, setLang, show } from '../src/words.js';
const N = +process.argv[2] || 300; let bad = 0, seed = 7; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
const random = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; }, rnd = n => Math.floor(random() * n), shuffled = l => { l = [...l]; for (let i = l.length; i > 1;) { const j = rnd(i--); [l[i], l[j]] = [l[j], l[i]]; } return l; };
const OPEN = CELLS.filter(id => !CENTRES[id]), texts = new Set(), look = c => { const r = possible(c); if (r.why) texts.add(r.why); return r; }, both = l => l.map(t => [...t].sort().join()).sort().join(' ');
const other = k => shuffled(Object.keys(NAMES).filter(n => n !== k))[0], swap = (c, a, b) => { const x = { ...c }; a.forEach((id, i) => { x[id] = c[b[i]]; x[b[i]] = c[id]; }); return x; };

possible(CENTRES); const all = SIDES.flatMap(s => s.cells.map(x => x[0])); ok(all.length === 150 && new Set(all).size === 150, 'the six sides have each square once');
ok(SIDES.map((_, n) => heldAt(n).F33 + heldAt(n).U33).join() === 'U33B33,F33U33,R33U33,B33U33,L33U33,D33L33', 'yellow in front and green on top; then blue, red, green, orange with yellow on top; then white'); ok(!possible(CENTRES).why, 'only the middle squares: no fault');

// a reader who taps right, square by square in any order: no false alarm
let alarms = 0, tiles = 0;
for (let k = 0; k < N; k++) {
  const { cube } = scramble(random, 60), c = cube.colours, part = { ...CENTRES };
  if (both(tilesOf(c) || []) !== both(cube.tiles) && both(Object.entries(new Cube(c, tilesOf(c)).long())) !== both(Object.entries(cube.long()))) tiles++;
  for (const id of shuffled(OPEN)) { part[id] = c[id]; if (possible(part).why) alarms++; }
}
ok(!alarms && !tiles, `${N} scrambled cubes: ${alarms} false alarms, the long tiles wrong on ${tiles}`);

// each kind of fault on a full cube is noticed, and a wrong square is among the framed ones
const kinds = {}, full = (kind, c, says, touched) => { const k = kinds[kind] ||= { n: 0, missed: 0, other: 0 }, r = look(c); k.n++; if (!r.why) k.missed++; else if (!says.test(r.why) || r.wrong.some(id => CENTRES[id]) || touched && !touched.some(id => r.wrong.includes(id))) { k.other++; k.last = r.why; } };
const of = t => PIECES.filter(p => kind(p[0]) === t), corners = of('corner'), midges = of('midge'), wings = of('wing');
for (let k = 0; k < 25; k++) {
  const cube = scramble(random, 60).cube, c = cube.colours, long = cube.long(), free = l => shuffled(l.filter(p => !p.some(id => long[id])));
  for (const id of OPEN) full('one wrong square', { ...c, [id]: other(c[id]) }, /./, null);
  for (const [a, b, d] of free(corners).slice(0, 2)) { const x = { ...c, [a]: c[b], [b]: c[d], [d]: c[a] }; full('a twisted corner', x, /^One corner is twisted: no turns/); full('two colours of a corner changed', { ...c, [a]: c[b], [b]: c[a] }, /wrong way round/, [a, b, d]); }
  for (const [a, b] of free(midges).slice(0, 2)) full('a flipped edge middle', { ...c, [a]: c[b], [b]: c[a] }, /^One edge middle is flipped: no turns/);
  for (const [a, b] of free(wings).slice(0, 3)) full('a flipped edge half', { ...c, [a]: c[b], [b]: c[a] }, /mirror each other/, [a, b]);
  { const [p, q] = free(midges); full('two swapped edge middles', swap(c, p, q), /^Two pieces are swapped: no turns/); }
  { const x = shuffled(OPEN.filter(id => kind(id) === 'x' && !long[id])), t = OPEN.find(id => kind(id) === 't' && !long[id] && c[id] !== c[x[0]]); full('an X-centre and a T-centre swapped', swap(c, [x[0]], [t]), /centres/, [x[0], t]); }
  for (const t of cube.tiles.slice(0, 6)) full('a long tile with two colours', { ...c, [t[1]]: other(c[t[1]]) }, /./, null);
}
for (const [name, k] of Object.entries(kinds)) ok(!k.missed && !k.other, `${name}: ${k.n} cubes, ${k.missed} missed, ${k.other} with another reason or other squares ${k.last || ''}`);
// half full: a tile with two colours, and two tiles on one square, are told before the cube is full
ok(/^A long tile has one colour, but this one is blue and red/.test(look({ ...CENTRES, U52: 'Y', F12: 'B', F22: 'R' }).why), 'half full: a long tile with two colours'); { const r = look({ ...CENTRES, U52: 'Y', F12: 'B', F22: 'B', L25: 'Y', F21: 'B' }); ok(/^Two long tiles can't share a square/.test(r.why) && r.wrong.includes('F22'), 'half full: two long tiles on one square'); }
// a full cube with any mistakes: the check never says yes to a cube that the check of the photos refuses, or whose long tiles aren't clear
let differ = 0; for (let k = 0; k < 3000; k++) { let c = scramble(random, 20).cube.colours; for (let n = 1 + rnd(3); n--;) { const [a, b] = shuffled(OPEN); c = swap(c, [a], [b]); } const t = tilesOf(c), r = possible(c); if (!r.why && (!t || judge(new Cube(c, t)).unsure)) differ++; } ok(!differ, `3000 cubes with a few squares swapped: ${differ} accepted that aren't this cube`);
let turned = 0, noticed = 0; for (let k = 0; k < 200; k++) { const c = scramble(random, 60).cube.colours, at = heldAt(rnd(6)), x = { ...c }; for (let r = 1; r < 6; r++) for (let q = 1; q < 6; q++) x[at[`F${r}${q}`]] = c[at[`F${6 - q}${r}`]]; if (CELLS.every(id => x[id] === c[id])) continue; turned++; if (look(x).why) noticed++; } ok(noticed === turned, `one side entered a quarter turned: noticed in ${noticed} of ${turned}`);

// each side held any way round (#203): never a fault on the way, the cube is among the answers, and every answer has exactly these squares on each side
const round = (c, f, by) => { const out = {}; for (const id of CELLS) if (id[0] === f) { let a = +id[1], b = +id[2]; for (let n = by; n--;) [a, b] = [6 - b, a]; out[id] = c[f + a + b]; } return out; }, anyhow = c => Object.assign({}, ...[...'UFRBLD'].map(f => round(c, f, rnd(4)))), key = c => CELLS.map(id => c[id]).join('');
{ let early = 0, lost = 0, several = 0, most = 1, wrong = 0; for (let k = 0; k < 150; k++) { const c = scramble(random, k % 3 ? 60 : 1 + rnd(12)).cube.colours, x = anyhow(c), part = { ...CENTRES }; for (const s of SIDES) for (const [id] of s.cells) { part[id] = x[id]; if (check(part).why) early++; }
  const all = cubes(x); if (!all.some(y => key(y.colours) === key(c))) lost++; if (all.length > 1) several++; most = Math.max(most, all.length); if (all.some(y => possible(y.colours).why || y.tiles.length !== 16 || [...'UFRBLD'].some(f => ![0, 1, 2, 3].some(by => Object.entries(round(y.colours, f, by)).every(([id, v]) => v === x[id]))))) wrong++; }
  ok(!early && !lost && !wrong, `150 cubes, each side held any way round: ${early} false alarms, the cube missing ${lost} times, ${wrong} wrong answers; more than one fits ${several} times, at most ${most}`); }
// a fault among turned sides: told, as a fault of the cube and not of how a side was held
{ let n = 0, quiet = 0, near = 0, slow = 0; for (let k = 0; k < 150; k++) { const c = scramble(random, 60).cube.colours, x = anyhow(c), [a, b] = shuffled(OPEN.filter(id => ['corner', 'midge', 'wing'].includes(kind(id)))); if (x[a] === x[b]) continue; const y = swap(x, [a], [b]), t = performance.now(), r = check(y); slow = Math.max(slow, performance.now() - t); n++; if (r.why) texts.add(r.why); if (!r.why) quiet++; else if (r.wrong.includes(a) || r.wrong.includes(b)) near++; }
  ok(quiet <= n * .05 && near > (n - quiet) * .9, `two squares changed places, all sides turned anyhow: told in ${n - quiet} of ${n}, one of the two is framed in ${near}; the slowest ${Math.round(slow)} ms`); }
{ const c = scramble(random, 60).cube.colours, id = OPEN.find(id => c[id] !== 'W'), r = check(anyhow({ ...c, [id]: 'W' })); ok(/^There are 26 white squares/.test(r.why) && r.wrong.length === 25, `a colour too often: "${r.why}"`); }

setLang('he'); for (const s of SIDES) texts.add(s.how); const plain = new Map([...texts].map(t => [t.replace(/[a-z]+(-[a-z]+)+/, 'X').replace(/\b(?:white|yellow|blue|green|red|orange)\b/gi, 'c').replace(/\d+/, 'n'), t])), broken = [...texts].filter(t => /undefined|[a-z]/.test(show(t)) || missing.has(t)); ok(!broken.length, `${texts.size} different texts, all of them in Hebrew ${broken.slice(0, 2).join(' | ')}`);
if (process.argv.includes('show')) for (const t of plain.values()) console.log(`${t}\n    ${show(t)}`); process.exit(bad ? 1 : 0);
