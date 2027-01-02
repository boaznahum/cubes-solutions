// Entered by hand (#189, #203), without a page: the sides, the check after each square, and sides held any way round.   node test/hand.mjs [CUBES]
import { SIDES, check, cubes, heldNow, possible, upTo } from '../src/hand.js';
import { CELLS, Cube, SOLVED } from '../src/cube.js';
import { NAMES, RING, SPOTS, legal } from '../src/legal.js';
import { oneName } from '../src/assemble.js';
import { T, page } from '../src/words.js';
import { scramble } from './solve.mjs';
const N = +process.argv[2] || 500; let bad = 0, seed = 7, made = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
const rnd = n => { seed = (seed * 48271) % 2147483647; return seed % n; }, shuffled = l => { l = [...l]; for (let i = l.length; i > 1;) { const j = rnd(i--); [l[i], l[j]] = [l[j], l[i]]; } return l; }, texts = new Set(), cube = () => new Cube(SOLVED).turn(scramble(++made)).colours, look = (c, f = possible) => { const r = f(c); if (r.why) texts.add(r.why); return r; };
const ids = SIDES.map(s => s.cells.map(c => c[0])), all = ids.flat(); ok(all.length === 32 && new Set(all).size === 32, 'the six sides have each square once: four of six squares, two of four');
{ let wrong = 0; for (let k = 0; k < 50; k++) { const c = cube(); SIDES.forEach((s, n) => { const h = new Cube(c).turn(upTo(n)); s.cells.forEach(([id], i) => { const k = ['11', '12', '21', '22', '31', '32'][i]; if (h.colours[(s.small ? 'U' : 'F') + k] !== c[id]) wrong++; }); }); } ok(!wrong, 'each side is what the reader sees after the turns that are told'); }
let alarms = 0; for (let k = 0; k < N; k++) { const c = cube(), part = {}; for (const id of shuffled(CELLS)) { part[id] = c[id]; if (possible(part).why || check(part).why) alarms++; } } ok(!alarms, `${N} random cubes, squares in any order: ${alarms} false alarms after ${N * 32} taps`);
// held any way round, sides in any order: the true cube is always among those that fit, and nothing is said against it
const turnOver = (c, small, n) => (small ? [[0, 1, 2, 3], [2, 0, 3, 1], [3, 2, 1, 0], [1, 3, 0, 2]][n % 4].map(i => c[i]) : n % 2 ? [...c].reverse() : c); let lost = 0, several = 0, grips = 0, said = 0;
for (let k = 0; k < N; k++) { const c = cube(), sides = ids.map((l, n) => turnOver(l.map(id => c[id]), SIDES[n].small, rnd(4))), put = {}, order = [...shuffled(sides.slice(0, 4)), ...shuffled(sides.slice(4))]; ids.forEach((l, n) => l.forEach((id, i) => { put[id] = order[n][i]; })); const r = cubes(put); if (check(put).why) said++; if (!r.cubes.some(x => oneName(x.colours) === oneName(c))) lost++; else if (r.cubes.length > 1) several++; else for (let n = 0; n < 6; n++) { const h = heldNow(put, n), f = SIDES[n].small ? 'U' : 'F'; if (!h || ids[n].some((id, i) => h.colours[f + ['11', '12', '21', '22', '31', '32'][i]] !== put[id])) grips++; } }
ok(!lost && !said && !grips, `${N} cubes with sides held any way round: ${lost} lost, ${said} called wrong, ${grips} told to be held another way than they were entered; ${several} fit more than one cube`);
// One square wrong, two squares changed, a corner twisted, a middle piece the wrong way round, a piece there twice: what is full and wrong is always caught, with a reason
let missed = 0, blank = 0, tries = 0, caught = 0; const full = c => { tries++; const r = look(c); if (!r.why) missed++; if (r.why && !r.wrong.length && !/middle piece/.test(r.why)) blank++; const q = look(c, check); if (q.why) caught++; else if (!cubes(c).cubes.length) missed++; };
for (let k = 0; k < 60; k++) { const c = cube(); for (const id of CELLS) full({ ...c, [id]: shuffled(Object.keys(NAMES).filter(n => n !== c[id]))[0] }); for (const [a, b, d] of SPOTS) { full({ ...c, [a]: c[b], [b]: c[d], [d]: c[a] }); if (c[b] !== c[d]) full({ ...c, [b]: c[d], [d]: c[b] }); } for (const [a, b] of RING) full({ ...c, [a]: c[b], [b]: c[a] }); const [p, q] = shuffled(SPOTS), twice = { ...c }; p.forEach((id, i) => { twice[id] = c[q[i]]; }); if (!legal(twice).ok) full(twice); }
ok(!missed && !blank, `${tries} cubes with a fault: ${missed} missed, ${blank} without a square; ${caught} can be no cube however the sides are held`);
page.lang = 'he'; const english = [...texts, ...SIDES.map(s => s.how)].filter(t => T(t) === t || /[A-Za-z]{2}/.test(T(t))); ok(!english.length, `${texts.size} reasons and the six turns in Hebrew ${english.slice(0, 5).join(' | ')}`);
process.exit(bad ? 1 : 0);
