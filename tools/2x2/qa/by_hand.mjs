// Entering a cube by hand (#189), tried as a person does it: a 2x2 built here from its eight corners, looked at side by side as the page says, and typed in.
// How the cube is held, what a corner is and what a legal cube is, is written anew here, not taken from the app.
//   node tools/2x2/qa/by_hand.mjs [APP_ROOT]
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const root = path.resolve(process.argv[2] || '.'), load = f => import(pathToFileURL(path.join(root, 'apps/2x2/src', f)));
const { SIDES, possible } = await load('hand.js'), { readPage } = await load('page.js'), { script } = await load('guide.js'), { Cube } = await load('cube.js');
const { cases } = readPage(fs.readFileSync(path.join(root, 'guides/2x2/index.html'), 'utf8'));
let seed = 7; const rnd = n => (seed = (seed * 48271) % 2147483647) % n, shuffle = l => { for (let i = l.length - 1; i > 0; i--) { const j = rnd(i + 1); [l[i], l[j]] = [l[j], l[i]]; } return l; };

// A net: each side seen from outside, squares 0 1 / 2 3. U with B above it, D with F above it, the others with U above them. Each corner: its squares clockwise.
const CORNER = ['U3 R0 F1', 'U2 F0 L1', 'U0 L0 B1', 'U1 B0 R1', 'D1 F3 R2', 'D0 L3 F2', 'D2 B3 L2', 'D3 R3 B2'].map(c => c.split(' ')), HOME = { U: 'W', D: 'Y', F: 'G', B: 'B', R: 'R', L: 'O' };
function net(order, twist) { const f = {}; CORNER.forEach((at, i) => at.forEach((sq, k) => { f[sq] = HOME[CORNER[order[i]][(k + twist[i]) % 3][0]]; })); return f; }
function random() { const t = Array.from({ length: 7 }, () => rnd(3)); return net(shuffle([...Array(8).keys()]), [...t, (3 - t.reduce((a, b) => a + b) % 3) % 3]); }
// What the person sees: front; turned to the left three times: right, back, left; tilted with the left side in front: the top, its left edge below; twice more: the bottom, its left edge above
const VIEW = [['F', [0, 1, 2, 3]], ['R', [0, 1, 2, 3]], ['B', [0, 1, 2, 3]], ['L', [0, 1, 2, 3]], ['U', [1, 3, 0, 2]], ['D', [2, 0, 3, 1]]];
const typed = (f, view = VIEW) => Object.fromEntries(view.flatMap(([s, l], n) => l.map((q, k) => [SIDES[n].cells[k][0], f[s + q]])));

let bad = 0; const say = (ok, text) => { console.log(`${ok ? 'ok   ' : 'WRONG'} ${text}`); bad += !ok; };
let alarms = 0, unsolved = 0;
for (let k = 0; k < 1000; k++) {
  const c = typed(random()), part = {}; for (const id of shuffle(Object.keys(c))) { part[id] = c[id]; if (possible(part).why) { alarms++; break; } }
  if (k < 200) { const s = script(new Cube(c), cases, k % 2 ? 'advanced' : 'beginner'); if (!/solved/i.test(JSON.stringify(s.at(-1)))) unsolved++; }
}
say(!alarms, `1000 random cubes, checked after every square: ${alarms} false alarms`); say(!unsolved, `200 of them guided to the end: ${unsolved} not solved`);
const tries = (name, make) => { let missed = 0; for (let k = 0; k < 500; k++) if (!possible(make()).why) missed++; say(!missed, `${name}: 500 cubes, ${missed} not noticed`); };
const order = () => shuffle([...Array(8).keys()]), zero = Array(8).fill(0);
tries('one corner turned', () => { const t = [...zero]; t[rnd(8)] = 1 + rnd(2); return typed(net(order(), t)); });
tries('a corner twice', () => { const o = order(); o[0] = o[1]; return typed(net(o, zero)); });
tries('a corner the wrong way round', () => { const f = random(), [a, b] = CORNER[rnd(8)]; [f[a], f[b]] = [f[b], f[a]]; return typed(f); });
tries('two squares exchanged', () => { let f, a, b; do { f = random(); [a, b] = shuffle(Object.keys(f)); } while (f[a] === f[b]); [f[a], f[b]] = [f[b], f[a]]; return typed(f); });
// Boaz's scrambled cube, from the six photos of 2026-12-27
const PHOTOS = { U: 'BYBG', R: 'YBYR', F: 'ROWO', D: 'GBRW', L: 'WWGO', B: 'ROGY' }, real = typed(Object.fromEntries(Object.entries(PHOTOS).flatMap(([s, l]) => [...l].map((x, i) => [s + i, x]))));
say(!possible(real).why && /solved/i.test(JSON.stringify(script(new Cube(real), cases, 'beginner').at(-1))), `the cube of the photos: ${possible(real).why || 'fits, and is solved'}`);
// A quarter turned side can by chance be another legal cube; the app can't know that, the page after it asks "Is this your cube?"
let quiet = 0; for (let k = 0; k < 500; k++) { const v = VIEW.map(([s, l]) => [s, [...l]]), n = rnd(6), l = v[n][1]; v[n][1] = [l[2], l[0], l[3], l[1]]; const f = random(); if (new Set(l.map(q => f[v[n][0] + q])).size > 1 && !possible(typed(f, v)).why) quiet++; }
console.log(`      one side typed a quarter turned: ${quiet} of 500 not noticed (they are other legal cubes)`);
process.exit(bad ? 1 : 0);
