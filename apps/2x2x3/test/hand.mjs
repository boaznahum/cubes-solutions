// Entered by hand (#189, #203), without a page: the sides, the check after each square, and sides held any way round.   node test/hand.mjs [CUBES]
import { SIDES, TURNS, check, cubes, heldNow, possible, upTo } from '../src/hand.js';
import { CELLS, Cube, SOLVED } from '../src/cube.js';
import { NAMES, SPOTS, legal } from '../src/legal.js';
import { oneName } from '../src/assemble.js';
import { T, page } from '../src/words.js';
const N = +process.argv[2] || 1000; let bad = 0, seed = 7; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 2147483648 * n); }, shuffled = l => { l = [...l]; for (let i = l.length; i > 1;) { const j = rnd(i--); [l[i], l[j]] = [l[j], l[i]]; } return l; };
const cube = () => new Cube(SOLVED).turn(Array.from({ length: 25 }, () => 'UDFBRLxyz'[rnd(9)] + ['', "'", '2'][rnd(3)]).join(' ')).colours, texts = new Set();
const look = c => { const r = possible(c); if (r.why) texts.add(r.why); return r; };

const all = SIDES.flatMap(s => s.cells.map(c => c[0])); ok(all.length === 24 && new Set(all).size === 24, 'the six sides have each square once');
// The turn that is told and the side that is shown belong together: the corners say so. A side read off the held cube, row by row, is the side of the page
{ let wrong = 0; for (let k = 0; k < 50; k++) { const c = cube(); SIDES.forEach((s, n) => { const h = new Cube(c); for (let i = 0; i <= n; i++) for (const m of TURNS[i][0]) h.turn(m); s.cells.forEach(([id], i) => { if (h.colours['F' + ['11', '12', '21', '22'][i]] !== c[id]) wrong++; }); }); } ok(!wrong, 'each side is what the reader sees in front after the turns that are told'); }
ok(upTo(5) === "y y y x' x' x'", 'three turns to the left, then tilted three times');

let alarms = 0, unlike = 0, holds = new Set();
for (let k = 0; k < N; k++) { const c = cube(), part = {}; holds.add(c.F11 + c.R11 + k % 24); for (const id of shuffled(CELLS)) { part[id] = c[id]; if (possible(part).why) alarms++; } if (!legal(c).ok) unlike++; }
ok(!alarms && !unlike, `${N} random cubes, held any way, squares in any order: ${alarms} false alarms after ${N * 24} taps`);

// One square wrong, two squares changed, a corner twisted, mirrored, there twice, any colours at all: what is full and wrong is always caught, with a reason; the squares belong to it
let missed = 0, blank = 0, other = 0, tries = 0;
const full = (c, touched = null) => { tries++; const r = look(c); if (!r.why) missed++; if (r.why && !r.wrong.length && !/twisted/.test(r.why)) blank++; if (touched && r.wrong.length && !touched.some(id => r.wrong.includes(id)) && !/squares\./.test(r.why)) other++; };
for (let k = 0; k < 200; k++) {
  const c = cube();
  for (const id of CELLS) { const x = { ...c, [id]: shuffled(Object.keys(NAMES).filter(n => n !== c[id]))[0] }; full(x); }
  for (const p of SPOTS) { const [a, b, d] = p; full({ ...c, [a]: c[b], [b]: c[d], [d]: c[a] }); full({ ...c, [a]: c[b], [b]: c[a] }, p); }
  const [p, q] = shuffled(SPOTS), twice = { ...c }; p.forEach((id, i) => { twice[id] = c[q[i]]; }); full(twice);
}
ok(!missed && !blank && !other, `${tries} cubes with a fault: ${missed} missed, ${blank} without a square, ${other} with the wrong squares`);
let differ = 0; for (let k = 0; k < 20000; k++) { const bag = shuffled([...'WWWWYYYYBBBBGGGGRRRROOOO']), c = Object.fromEntries(CELLS.map((id, i) => [id, bag[i]])); if (legal(c).ok !== !possible(c).why) differ++; } ok(!differ, '20000 cubes of 24 squares in any places: the same answer as the check of the photos');
// a whole side entered turned: that is what a reader does who holds the cube wrong
let turned = 0, asks = 0, same = 0; for (let k = 0; k < 300; k++) { const c = cube(), s = SIDES[rnd(6)].cells.map(x => x[0]), x = { ...c }; [s[2], s[0], s[3], s[1]].forEach((from, i) => { x[s[i]] = c[from]; }); if (s.every(id => x[id] === c[id])) { same++; continue; } turned++; const r = look(x); if (r.why && r.wrong.length) asks++; } ok(asks === turned, `as if held as in the picture, one side a quarter turned: noticed in ${asks} of ${turned}`);

// Sides held any way round, and in any order (#203): never a fault on the way, the true cube is among those that fit, and in the hand the side is in front as it was entered
const spun = (f, k) => { for (; k--;) f = [f[2], f[0], f[3], f[1]]; return f; }, sides = c => SIDES.map(s => s.cells.map(([id]) => c[id])), put = l => Object.fromEntries(SIDES.flatMap((s, n) => s.cells.map(([id], i) => [id, l[n][i]])));
for (const [name, mess] of [['held as in the picture', l => l], ['one side turned', l => { const n = rnd(6); l[n] = spun(l[n], 1 + rnd(3)); return l; }], ['each side any way round', l => l.map(f => spun(f, rnd(4)))], ['in any order too', l => shuffled(l).map(f => spun(f, rnd(4)))]]) {
  let alarms = 0, lost = 0, held = 0, unlike = 0; const count = {};
  for (let k = 0; k < 300; k++) {
    const c = cube(), l = mess(sides(c)), x = put(l), part = {}; for (const id of shuffled(CELLS)) { part[id] = x[id]; if (check(part).why) alarms++; } const r = cubes(x), n = rnd(6); count[r.cubes.length] = (count[r.cubes.length] || 0) + 1;
    if (!r.cubes.some(y => oneName(y.colours) === oneName(c))) lost++; const front = (y, f) => ['11', '12', '21', '22'].every((q, i) => y.colours['F' + q] === f[i]);
    if (r.cubes.length === 1 ? !front(heldNow(x, n), l[n]) : !r.cubes.every(y => front(y, l[r.front.photo]))) held++; if (r.cubes.length === 1 && name[0] === 'h' && CELLS.some(id => heldNow(x, n).colours[id] !== new Cube(c).turn(upTo(n)).colours[id])) unlike++;
  }
  ok(!alarms && !lost && !held && !unlike, `300 cubes, ${name}: ${alarms} false alarms, the true cube missing ${lost} times, in the hand another way ${held + unlike} times; how many fit: ${JSON.stringify(count)}`);
}
{ // really wrong, and the sides turned anyhow: still refused, with a reason and squares; a full check stays quick enough for a tap
  let quiet = 0, blank = 0, n = 0, slow = 0; const no = c => { n++; const t = performance.now(), r = check(put(sides(c).map(f => spun(f, rnd(4))))); slow = Math.max(slow, performance.now() - t); if (r.why) texts.add(r.why); if (!r.why) quiet++; else if (!r.wrong.length && !/twisted/.test(r.why)) blank++; };
  for (let k = 0; k < 8; k++) { const c = cube(); for (const id of shuffled(CELLS).slice(0, 6)) no({ ...c, [id]: shuffled(Object.keys(NAMES).filter(q => q !== c[id]))[0] }); for (const [a, b, d] of SPOTS) { no({ ...c, [a]: c[b], [b]: c[a] }); no({ ...c, [a]: c[b], [b]: c[d], [d]: c[a] }); } }
  ok(quiet < n * .05 && !blank, `${n} cubes with a fault, the sides turned anyhow: ${quiet} are a right cube when sides are turned, ${blank} without a square; the longest check ${Math.round(slow)} ms`);
}

page.lang = 'he'; const english = [...texts, ...TURNS.map(t => t[1])].filter(t => /[a-z]/i.test(T(t))); ok(!english.length, `${texts.size} different reasons, all of them in Hebrew ${english.slice(0, 2).join(' | ')}`);
const names = [...texts].map(t => t.replace(/[a-z]+-[a-z]+-[a-z]+/, 'X').replace(/\b(?:white|yellow|blue|green|red|orange)\b/gi, 'c').replace(/\d/, 'n')); console.log([...new Set(names)].join('\n')); process.exit(bad ? 1 : 0);
