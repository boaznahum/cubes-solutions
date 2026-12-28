// Entered by hand (#190), without a page: the sides, and the check after each square.   node test/hand.mjs [CUBES]
import { CENTRES, SIDES, TURNS, check, cubes, possible, upTo } from '../src/hand.js';
import { CELLS, Cube, SOLVED } from '../src/cube.js';
import { NAMES, SPOTS, legal } from '../src/legal.js';
import { T, page } from '../src/words.js';
const N = +process.argv[2] || 500; let bad = 0, seed = 7; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 2147483648 * n); }, shuffled = l => { l = [...l]; for (let i = l.length; i > 1;) { const j = rnd(i--); [l[i], l[j]] = [l[j], l[i]]; } return l; };
const cube = () => new Cube(SOLVED).turn(Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' ')).colours, texts = new Set(), OPEN = CELLS.filter(id => !CENTRES[id]);
const look = c => { const r = possible(c); if (r.why) texts.add(r.why); return r; }, moved = (c, a, b) => { const x = { ...c }; a.forEach((id, i) => { x[id] = c[b[i]]; x[b[i]] = c[id]; }); return x; };

const all = SIDES.flatMap(s => s.cells.map(c => c[0])); ok(all.length === 54 && new Set(all).size === 54 && Object.keys(CENTRES).length === 6, 'the six sides have each square once, six of them are there from the start'); ok(!possible(CENTRES).why, 'only the middle squares: no fault');
// The turn that is told and the side that is shown belong together. A side read off the held cube, row by row, is the side of the page; the middle square is the one that the sentence names
{ let wrong = 0; for (let k = 0; k < 50; k++) { const c = cube(), h = new Cube(c); SIDES.forEach((s, n) => { for (const m of TURNS[n][0]) h.turn(m); s.cells.forEach(([id], i) => { if (h.colours[`F${Math.floor(i / 3) + 1}${i % 3 + 1}`] !== c[id]) wrong++; }); if (n ? !s.how.includes(`the ${NAMES[h.colours.F22]} middle square comes to the front`) : h.colours.U22 + h.colours.F22 !== 'WB') wrong++; }); } ok(!wrong, 'each side is what the reader sees in front after the turns that are told, and its middle square is the one that is named'); }
ok(upTo(5) === "z2 y y y x' x' x'", 'three turns to the left, then tilted three times');

let alarms = 0, unlike = 0;
for (let k = 0; k < N; k++) { const c = cube(), part = { ...CENTRES }; for (const id of shuffled(OPEN)) { part[id] = c[id]; if (possible(part).why) alarms++; } if (!legal(c).ok) unlike++; }
ok(!alarms && !unlike, `${N} random cubes, squares in any order: ${alarms} false alarms after ${N * 48} taps`);

// Every kind of fault, on a full cube: always caught, with a reason that says it, and the squares belong to it
const kinds = {}, full = (kind, c, says, touched = null) => { const k = kinds[kind] ||= { n: 0, missed: 0, other: 0 }, r = look(c); k.n++; if (!r.why) k.missed++; else if (!says.test(r.why) || !/no turns/.test(r.why) && !r.wrong.length || r.wrong.some(id => CENTRES[id]) || touched && !touched.some(id => r.wrong.includes(id))) k.other++; };
const corners = SPOTS.filter(p => p.length === 3), edges = SPOTS.filter(p => p.length === 2);
for (let k = 0; k < 60; k++) {
  const c = cube();
  for (const id of OPEN) full('one wrong square', { ...c, [id]: shuffled(Object.keys(NAMES).filter(n => n !== c[id]))[0] }, /squares|twice|never|wrong way/);
  for (const [a, b, d] of corners) { full('a twisted corner', { ...c, [a]: c[b], [b]: c[d], [d]: c[a] }, /^One corner is twisted in its place: no turns/); full('two colours of a corner changed', { ...c, [a]: c[b], [b]: c[a] }, /wrong way round/, [a, b, d]); }
  for (const [a, b] of edges) full('a flipped edge', { ...c, [a]: c[b], [b]: c[a] }, /^One edge is flipped: no turns/);
  { const [p, q] = shuffled(edges); full('two swapped edges', moved(c, p, q), /^Two pieces are swapped: no turns/); } { const [p, q] = shuffled(corners); full('two swapped corners', moved(c, p, q), /^Two pieces are swapped: no turns/); }
  for (const l of [edges, corners]) { const [p, q] = shuffled(l), twice = { ...c }; p.forEach((id, i) => { twice[id] = c[q[i]]; }); full('a piece twice', twice, /there twice|There are 1\d/); const part = Object.fromEntries([...Object.entries(CENTRES), ...[...p, ...q].map(id => [id, twice[id]])]), r = look(part); ok2(/there twice/.test(r.why) && [...p, ...q].every(id => r.wrong.includes(id))); }
}
function ok2(is) { const k = kinds['a piece twice, a cube half full'] ||= { n: 0, missed: 0, other: 0 }; k.n++; if (!is) k.missed++; }
for (const [name, k] of Object.entries(kinds)) ok(!k.missed && !k.other, `${name}: ${k.n} cubes, ${k.missed} missed, ${k.other} with another reason or other squares`);
let differ = 0; for (let k = 0; k < 5000; k++) { const bag = shuffled([...'WYBGRO'].flatMap(x => Array(8).fill(x))), c = { ...CENTRES, ...Object.fromEntries(OPEN.map((id, i) => [id, bag[i]])) }; if (legal(c).ok !== !possible(c).why) differ++; } ok(!differ, '5000 cubes with 9 of each colour in any places: the same answer as the check of the photos');
// a whole side entered turned: that is what a reader does who holds the cube wrong
let turned = 0, asks = 0; for (let k = 0; k < 300; k++) { const c = cube(), s = SIDES[rnd(6)].cells.map(x => x[0]), x = { ...c }; [6, 3, 0, 7, 4, 1, 8, 5, 2].forEach((from, i) => { x[s[i]] = c[s[from]]; }); if (s.every(id => x[id] === c[id])) continue; turned++; const r = look(x); if (r.why && r.wrong.length) asks++; } ok(asks === turned, `one side entered a quarter turned: noticed in ${asks} of ${turned}`);

// Boaz's cube (#203), as he entered it: each side held some other way round. Never a fault on the way, and at the end his cube; the same for random cubes with the sides turned anyhow
{ const boaz = ['WBYBBYOGG', 'YOROOOGGB', 'RGORGBOWW', 'BRRRRORRO', 'BWYWWWWYY', 'GYGGYYWBB'], c = Object.fromEntries(SIDES.flatMap((s, n) => s.cells.map(([id], i) => [id, boaz[n][i]]))), part = { ...CENTRES }; let alarms = 0; for (const s of SIDES) for (const [id] of s.cells) { part[id] = c[id]; if (check(part).why) alarms++; } const all = cubes(c); ok(possible(c).why && !alarms && all.length === 1 && legal(all[0].colours).ok, `the cube of #203: ${alarms} false alarms, ${all.length} cube fits`); }
{ let alarms = 0, lost = 0, several = 0; for (let k = 0; k < 60; k++) { const c = cube(), x = {}, part = { ...CENTRES }; for (const s of SIDES) { let w = s.cells.map(([id]) => c[id]); for (let j = rnd(4); j--;) w = [6, 3, 0, 7, 4, 1, 8, 5, 2].map(i => w[i]); s.cells.forEach(([id], i) => { x[id] = w[i]; }); } for (const s of SIDES) for (const [id] of s.cells) { part[id] = x[id]; if (check(part).why) alarms++; } const all = cubes(x); if (all.length > 1) several++; if (!all.some(y => CELLS.every(id => y.colours[id] === c[id]))) lost++; } ok(!alarms && !lost, `60 cubes, each side held any way round: ${alarms} false alarms, the cube missing ${lost} times, more than one fits ${several} times`); }
{ let quiet = 0, n = 0; for (let k = 0; k < 4; k++) { const c = cube(); for (const id of OPEN) { n++; if (!check({ ...c, [id]: shuffled(Object.keys(NAMES).filter(q => q !== c[id]))[0] }).why) quiet++; } for (const l of [edges, corners]) { const [p, q] = shuffled(l); n++; if (!check(moved(c, p, q)).why) quiet++; } for (const [a, b] of edges) { n++; if (!check({ ...c, [a]: c[b], [b]: c[a] }).why) quiet++; } } ok(quiet < 3, `a fault in a full cube is still told: ${n} cubes, ${quiet} that are a right cube when sides are turned`); }

page.lang = 'he'; const english = [...texts, ...TURNS.map(t => t[1])].filter(t => /[a-z]/i.test(T(t))); ok(!english.length, `${texts.size} different reasons, all of them in Hebrew ${english.slice(0, 2).join(' | ')}`);
const plain = new Map([...texts].map(t => [t.replace(/[a-z]+(-[a-z]+)+/, 'X').replace(/\b(?:white|yellow|blue|green|red|orange)\b/gi, 'c').replace(/\d+/, 'n'), t])); for (const t of plain.values()) console.log(`${t}\n    ${T(t)}`); for (const [, t] of TURNS) console.log(`${t}\n    ${T(t)}`); process.exit(bad ? 1 : 0);
