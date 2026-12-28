// Entered by hand (#188), without a page: the sides, and the check after each square.   node test/hand.mjs [SKEWBS]
import { HOMES, SPOTS } from '../src/assemble.js';
import { CELLS, Cube, FACES, SOLVED } from '../src/cube.js';
import { SIDES, TURNS, possible, upTo } from '../src/hand.js';
import { NAMES, legal } from '../src/legal.js';
import { T, page } from '../src/words.js';
const N = +process.argv[2] || 500; let bad = 0, seed = 7; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 2147483648 * n); }, shuffled = l => { l = [...l]; for (let i = l.length; i > 1;) { const j = rnd(i--); [l[i], l[j]] = [l[j], l[i]]; } return l; };
const some = () => new Cube(SOLVED).turn(Array.from({ length: 40 }, () => ['R', "R'", 'L', "L'", 'y', "y'", 'side'][rnd(7)]).join(' ')).colours, texts = new Set();      // held any way: any side may be the first
const look = c => { const r = possible(c); if (r.why) texts.add(r.why); return r; }, moved = (c, a, b) => { const x = { ...c }; a.forEach((id, i) => { x[id] = c[b[i]]; x[b[i]] = c[id]; }); return x; };

const all = SIDES.flatMap(s => s.cells.map(c => c[0])); ok(all.length === 30 && new Set(all).size === 30 && SIDES.every(s => s.cells.filter(c => c[0].length === 1).length === 1), 'the six sides have each square once, a centre and four corners each'); ok(!possible({}).why, 'an empty one: no fault');
// The side that is shown is what the reader sees in front after the turns that are told. Where a square is drawn is worked out here from its place in space, not from hand.js
{ let wrong = 0; const see = (c, f, right, down) => c.colours[f + 'UD'[down] + 'LR'[right] + 'F'];
  for (let k = 0; k < 50; k++) { const c = some(), h = new Cube(c); SIDES.forEach((s, n) => { for (const m of TURNS[n][0]) h.turn(m); for (const [id, x, y, w] of s.cells) if (c[id] !== (w === 1 ? h.colours.F : see(h, 'F', x ? 1 : 0, y ? 1 : 0))) wrong++; }); } ok(!wrong, 'each side is what the reader sees in front after the turns that are told'); }
{ const h = new Cube(SOLVED), f = TURNS.map(([m]) => { for (const x of m) h.turn(x); return h.colours.F; }).join(''); ok(f === 'BRGOYW' && upTo(5) === "y y y x' x' x'", 'a solved one: blue, red, green, orange, yellow, white, as the sentences say it'); }

let alarms = 0, unlike = 0;
for (let k = 0; k < N; k++) { const c = some(), part = {}; for (const id of shuffled(CELLS)) { part[id] = c[id]; if (possible(part).why) alarms++; } if (!legal(c).ok) unlike++; }
ok(!alarms && !unlike, `${N} random Skewbs, squares in any order: ${alarms} false alarms after ${N * 30} taps`);

// Every kind of fault, on a full Skewb: always caught, with a reason that says it, and the squares belong to it
const kinds = {}, count = (kind, good, missed = false) => { const k = kinds[kind] ||= { n: 0, missed: 0, other: 0 }; k.n++; if (missed) k.missed++; else if (!good) k.other++; }, full = (kind, c, says, touched) => { const r = look(c); count(kind, says.test(r.why) && r.wrong.length && (!touched || touched.every(id => r.wrong.includes(id))), !r.why); };
const group = i => [...CELLS.find(id => id === SPOTS[i][0]).slice(1)].filter(f => 'DBL'.includes(f)).length % 2;
for (let k = 0; k < 100; k++) {
  const c = some(), two = shuffled([0, 1, 2, 3, 4, 5, 6, 7]);
  for (const id of CELLS) full('one wrong square', { ...c, [id]: shuffled(Object.keys(NAMES).filter(n => n !== c[id]))[0] }, /squares|twice|never|wrong way|centres are/);
  for (const [a, b, d] of SPOTS) { full('a twisted corner', { ...c, [a]: c[b], [b]: c[d], [d]: c[a] }, /^One of these corners is twisted in its place: no turns/, [a, b, d]); full('two colours of a corner changed', { ...c, [a]: c[b], [b]: c[a] }, /wrong way round/, [a, b, d]); }
  for (const [p, q] of [[two[0], two.find(i => i !== two[0] && group(i) === group(two[0]))], [two[0], two.find(i => group(i) !== group(two[0]))]]) full(`two swapped corners of ${group(p) === group(q) ? 'one group' : 'both groups'}`, moved(c, SPOTS[p], SPOTS[q]), group(p) === group(q) ? /^Two of these corners have changed places: no turns/ : /^Two corners have changed places: no turns/, [...SPOTS[p], ...SPOTS[q]]);
  { const [a, b] = shuffled(FACES); full('two swapped centres', moved(c, [a], [b]), /^Two centres have changed places: no turns/, [a, b]); full('a centre twice', { ...c, [a]: c[b] }, /There are 6|2 centres are/, [a, b]); const r = look({ [a]: c[b], [b]: c[b] }); count('a centre twice, the rest empty', /^2 centres are \w+\. Each/.test(r.why) && r.wrong.length === 2); }
  { const [p, q] = two.map(i => SPOTS[i]), twice = { ...c }; p.forEach((id, i) => { twice[id] = c[q[i]]; }); full('a corner twice', twice, /there twice|There are 6/, [...p, ...q]); const r = look(Object.fromEntries([...p, ...q].map(id => [id, twice[id]]))); count('a corner twice, the rest empty', /there twice/.test(r.why) && r.wrong.length === 6); }
}
for (const [name, k] of Object.entries(kinds)) ok(!k.missed && !k.other, `${name}: ${k.n}, ${k.missed} missed, ${k.other} with another reason or other squares`);
// Real pieces in any places: the same answer as the check of the photos
{ let differ = 0, good = 0; for (let k = 0; k < 20000; k++) { const c = {}, h = shuffled([0, 1, 2, 3, 4, 5, 6, 7]), f = shuffled(FACES); SPOTS.forEach((s, i) => { const t = rnd(3); s.forEach((id, n) => { c[id] = HOMES[h[i]][(t + n) % 3]; }); }); [...FACES].forEach((x, i) => { c[x] = SOLVED[f[i]]; }); const r = look(c); if (legal(c).ok !== !r.why || r.why && !r.wrong.length) differ++; }
  for (let k = 0; k < 20000; k++) { const c = some(), f = shuffled(FACES), x = { ...c }; [...FACES].forEach((id, i) => { x[id] = c[f[i]]; }); if (legal(x).ok) good++; if (legal(x).ok !== !possible(x).why) differ++; } ok(!differ && good > 5000, `40000 Skewbs of real pieces in any places, ${good} of them possible: the same answer as the check of the photos`); }
// a whole side entered turned: that is what a reader does who holds it wrong
{ let turned = 0, seen = 0; for (let k = 0; k < 300; k++) { const c = some(), s = SIDES[rnd(6)].cells.filter(x => x[0].length > 1).map(x => x[0]), x = { ...c }; [2, 0, 3, 1].forEach((from, i) => { x[s[i]] = c[s[from]]; }); if (s.every(id => x[id] === c[id])) continue; turned++; const r = look(x); if (r.why && r.wrong.length) seen++; } ok(seen === turned, `one side entered a quarter turned: noticed in ${seen} of ${turned}`); }

page.lang = 'he'; const english = [...texts, ...TURNS.map(t => t[1])].filter(t => /[a-z]/i.test(T(t))); ok(!english.length, `${texts.size} different reasons, all of them in Hebrew ${english.slice(0, 2).join(' | ')}`);
const plain = new Map([...texts].map(t => [t.replace(/[a-z]+(-[a-z]+)+/, 'X').replace(/\b(?:white|yellow|blue|green|red|orange)\b/gi, 'c').replace(/\d+/, 'n'), t])); for (const t of [...plain.values(), ...TURNS.map(x => x[1])]) console.log(`${t}\n    ${T(t)}`); process.exit(bad ? 1 : 0);
