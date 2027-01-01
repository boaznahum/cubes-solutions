// The hidden faces of each page, and the room of the cube (src/view.js, #258, #268), on 200 mixed cubes, both ways, and in all lessons:   node test/view.mjs [show]
// The faces change only where a new corner or step begins; every outline and both ends of every arrow are seen somewhere; a corner that the page speaks of shows two of its colours; the cube with its faces is whole, on no button, and never smaller than with all three. (In a room narrower than 250 px the cube of 0.16 lay under the buttons: there it may be smaller than that one.)
import { SOLVED, anyCube, random } from './_solved.mjs';
import { engine } from '../src/engine.js';
import { flight, marks } from '../src/guide.js';
import { LESSONS, lesson } from '../src/lesson.js';
import { cubeAt, pagesOf, starts } from '../src/parts.js';
import { PLACE, SPIN, kind } from '../src/cube.js';
import { OUT, hidden } from '../src/render.js';
import { needed, place } from '../src/view.js';
const solved = SOLVED(), E = engine(solved), rnd = random(258), bad = {}, wrong = t => { bad[t] = (bad[t] || 0) + 1; }, count = {}; let pages = 0, changes = 0, cubes = 0;
const near = (pt, f) => { const i = [0, 1, 2].find(i => SPIN[f + '22'][i]); return Math.abs(pt[i] - SPIN[f + '22'][i] * (1.5 + OUT)) < .5; };
function look(l, name) {
  const f = needed(l, E); cubes++; if (f.length !== l.length || f.some(x => x === undefined)) wrong('a page without an answer');
  l.forEach((p, i) => {
    pages++; count[f[i] || 'none'] = (count[f[i] || 'none'] || 0) + 1; if (i && f[i] !== f[i - 1]) { changes++; if (!starts(l, i)) wrong(`${name}: other faces inside ${p.sub}`); } if (process.argv[2] === 'show' && cubes < 3) console.log(`${name} ${p.sub || p.stage} ${p.kind} ${p.pair || ''}: ${f[i] || 'none'}`);
    for (let n = 0; n <= p.moves.length; n++) for (const m of marks(p, cubeAt(p, n), E, n)) { const c = m.ids.filter(id => kind(id) === 'corner'); if (c.length && !m.ids.some(id => !hidden(id) || f[i].includes(id[0]))) { if (n === 0 || n === p.moves.length) wrong(`${name}: an outline that nobody sees, ${p.sub} ${p.kind}`); } if (c.length && m.colour === 'orange' && (n === 0 || n === p.moves.length) && c.length > 1 && c.filter(id => !hidden(id) || f[i].includes(id[0])).length < 2) wrong(`${name}: only one colour of the corner is seen, ${p.sub} ${p.kind}`); }
    const fl = flight(p, E, -1, f[i]); if (fl.length !== flight(p, E).length) wrong(`${name}: no arrow with these faces, ${p.sub}`);
    for (const a of fl) for (const pt of [a.pts[0], a.pts.at(-1)]) for (const h of 'LBD') if (near(pt, h) && !f[i].includes(h)) wrong(`${name}: an arrow on a face that is not there, ${p.sub}`);
  });
}
for (let i = 0; i < 200; i++) { const c = anyCube(rnd); for (const way of ['beginner', 'advanced']) look(pagesOf(E, c, [{ way }]), way); }
const mixed = { pages, changes, each: changes / cubes }; for (const n of LESSONS) look(lesson(n, E, solved), `lesson ${n}`);
console.log(`${pages} pages, ${mixed.each.toFixed(1)} changes in a solution, faces: ${JSON.stringify(count)}`);
// the room on the phones of the tests, with the buttons on it, at either side
const size = [];
for (const [w, h] of [[358, 290], [358, 335], [288, 205], [315, 305], [236, 269], [300, 270], [398, 480], [520, 560]]) for (const he of [0, 1]) {
  const low = Math.max(0, h - 92), free = [[0, low, 64, h], [w - 64, low, w, h]], all = place(w, h, 'LBD', free).s, was = Math.min(w, h * .98, 520) / 10.44; if (all < was * (w < 250 ? .85 : .995)) wrong(`${w} x ${h}: smaller than before`);
  for (const f of ['', 'L', 'B', 'D', 'LB', 'LD', 'BD', 'LBD']) { const { s, ox, oy } = place(w, h, f, free); if (s < all * .98) wrong(`${w} x ${h}: with "${f}" smaller than with all`); if (ox - 2.6 * s < 0 || ox + 2.6 * s > w || oy - 3 * s < 0 || oy + 3 * s > h) wrong(`${w} x ${h}: "${f}" is cut off`);
    for (const [l, t, r, b] of free) for (let k = 0; k <= 1600; k++) { const u = (l + (r - l) * (k % 41) / 40 - ox) / s, v = (t + (b - t) * (k / 41 | 0) / 39 - oy) / s; if (Math.abs(u) < 2.598 && Math.abs(v) < 3 - Math.abs(u) / Math.sqrt(3)) { wrong(`${w} x ${h}: "${f}", the cube is under a button`); break; } } if (!he) size.push(`${w}x${h} ${f || 'none'} ${Math.round(s / was * 100)}%`); }
}
console.log(size.join(', ')); const l = Object.entries(bad); console.log(l.map(([t, n]) => `WRONG ${t} (${n} times)`).join('\n') || 'ok'); process.exit(l.length ? 1 : 0);
