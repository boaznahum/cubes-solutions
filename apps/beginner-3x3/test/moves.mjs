// The list "Moves" (#257) and the ring of a whole turn (#260):   node test/moves.mjs [N]      Has the list every letter that the steps of N random cubes use, in both ways, each once, and no other? Does each arrow go the way of its move?
import fs from 'node:fs';
import { Cube, SOLVED, spec } from '../src/cube.js';
import { MOVES, whole } from '../src/moves.js';
import { ring, drawn } from '../src/arrows.js';
import { script } from '../src/guide.js';
import { readPage } from '../src/page.js';
import { simple } from '../src/simple.js';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/beginner-3x3/index.html', import.meta.url), 'utf8')), ALL = ['', "'", '2'], used = new Set(); let bad = 0; const ok = (is, t) => { console.log(`${is ? 'ok' : 'WRONG'}: ${t}`); if (!is) bad++; };
for (let n = 0; n < +(process.argv[2] || 150); n++) { const mix = Array.from({ length: 25 }, () => 'UDFBRL'[Math.random() * 6 | 0] + ALL[Math.random() * 3 | 0]).join(' '); for (const [way, rules] of [['beginner', simple(cases)], ['advanced', cases]]) for (const s of script(new Cube(SOLVED).turn(mix), rules, way)) s.turn.forEach(m => used.add(m)); }
const letters = new Set([...used].map(m => m[0])); console.log('used:', [...used].sort().join(' '));
ok([...letters].every(l => MOVES.some(m => m[0] === l)), 'every letter of the steps is in the list'); ok(MOVES.every(m => letters.has(m[0])), 'no other is'); ok(new Set(MOVES.map(m => m[0])).size === MOVES.length, 'each once');
ok([...used].filter(whole).every(m => m[0] !== 'x' || m === 'x2'), 'x only as x2');
/** The turn of the arrow about the axis of its move, in radians: below 0 clockwise for who looks along the axis at the cube. */
const about = (pts, ax) => { const [i, j] = [[1, 2], [2, 0], [0, 1]][ax]; let s = 0; pts.forEach((p, n) => { if (!n) return; const q = pts[n - 1]; s += Math.atan2(q[i] * p[j] - q[j] * p[i], q[i] * p[i] + q[j] * p[j]); }); return s; };
for (const m of [...new Set([...MOVES, ...[...used].filter(whole)])]) { const [ax, , k] = spec(m), want = k === 2 ? (spec(m[0])[2] === 3 ? -1 : 1) : k === 3 ? -1 : 1, l = whole(m) ? ring(m) : drawn([['layer', m]]); ok(l.every(a => Math.sign(about(a.pts, ax)) === want), `${m}: the arrow goes its way`); }
process.exit(bad ? 1 : 0);
