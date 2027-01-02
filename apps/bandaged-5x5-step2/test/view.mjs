// The hidden faces of each page, and the room of the cube (src/view.js, #258, #268), in all ready cubes, both ways:   node test/view.mjs
// The faces change only where a new round, hold or step begins; every outlined square is seen, before the turns and after them; both ends of every arrow too; the cube with its faces is whole, on no button, and never smaller than with all three.
import fs from 'node:fs';
import { ready } from '../src/bank.js';
import { pieceOf } from '../src/cube.js';
import { script } from '../src/guide.js';
import { readLater, readPage } from '../src/page.js';
import { needed, place } from '../src/view.js';
const read = f => fs.readFileSync(new URL('../../../guides/' + f, import.meta.url), 'utf8'), page = read('bandaged-5x5/index.html'), { cases } = readPage(page), later = readLater(page, JSON.parse(read('bandaged-5x5/algs.json')), read('beginner-3x3/index.html'));
const bad = {}, wrong = (t, eg = '') => { (bad[t] ??= [0, eg])[0]++; }, count = {}, hidden = id => 'LBD'.includes(id[0]); let pages = 0, squares = 0, changes = 0, cubes = 0;
for (const c of JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url)))) for (const way of ['learn', 'quick']) {
  const steps = script(ready(c), cases, way, 'bank', later), faces = needed(steps); cubes++;
  steps.forEach((s, i) => {
    const f = faces[i], eg = `${c.name}, ${way}, ${i}: ${s.title}`; pages++; if (f === undefined) return wrong('a page without an answer', eg); count[f || 'none'] = (count[f || 'none'] || 0) + 1;
    if (i && f !== faces[i - 1]) { changes++; const was = steps[i - 1]; if (s.sequence && s.place?.part !== 1 && was.round === s.round && was.place?.number === s.place?.number) wrong('other faces before a row of moves, in the middle of a case', eg); if (s.more) wrong('other faces between two parts of a case', eg); }
    const seen = m => { const [a, ...more] = m.place.split(' '); for (const id of [a, ...more, ...(m.colour !== 'red' && !m.only ? pieceOf(a) : [])]) { squares++; if (hidden(id) && !f.includes(id[0])) wrong(`an outlined square that nobody sees, step ${s.place?.part || s.part || 2}`, `${eg}: ${m.colour} ${id}, faces "${f}"`); } };
    const first = s.acts.findIndex(a => a.move), lists = [s.before, s.open, s.marks, ...s.acts.filter(a => a.marks && !a.flash).map(a => a.marks), ...(s.tries || []).map(t => t.all), ...s.lines.map(l => l.marks), (s.tiles || (s.tile ? [s.tile] : [])).map(place => ({ place, colour: 'orange' })), first < 0 ? [] : s.acts[first].along];
    for (const l of lists) (l || []).forEach(seen);
    for (const a of s.acts) for (const x of a.arrows || []) if (x[0] === 'tile' || x[0] === 'to') for (const t of x.slice(1, 3)) if (hidden(t) && !f.includes(t[0])) wrong('an arrow on a face that is not there', `${eg}: ${x.join(' ')}`);
  });
}
console.log(`${cubes} cubes and ways, ${pages} pages, ${squares} outlined squares, ${(changes / cubes).toFixed(1)} changes in a solution, faces: ${JSON.stringify(count)}`);
// the room on the phones of the tests, with the buttons on it, at either side
const C30 = Math.cos(Math.PI / 6);
for (const [w, h] of [[358, 283], [288, 222], [315, 305], [236, 269], [300, 270], [398, 480], [520, 560]]) for (const he of [0, 1]) {
  const low = Math.max(0, h - 92), auto = he ? [w - 64, low, w, h] : [0, low, 64, h], moves = he ? [0, h - 46, 64, h] : [w - 64, h - 46, w, h], free = [auto, moves], all = place(w, h, 'LBD', free).s;
  for (const f of ['', 'L', 'B', 'D', 'LB', 'LD', 'BD', 'LBD']) { const { s, ox, oy } = place(w, h, f, free), name = `${w} x ${h}, "${f}"`; if (s < all * .98) wrong(`${name}: smaller than with all`); if (ox - 3 * C30 * s < 0 || ox + 3 * C30 * s > w || oy - 3 * s < 0 || oy + 3 * s > h) wrong(`${name}: cut off`);
    const on = ([x, y]) => Math.abs(x - ox) <= 3 * C30 * s && Math.abs(y - oy) <= 3 * s - Math.abs(x - ox) / C30 / 2; for (const [l, t, r, b] of free) for (const x of [l, (l + r) / 2, r]) for (const y of [t, (t + b) / 2, b]) if (on([x, y])) wrong(`${name}: the cube lies on a button`); }
}
for (const [t, [n, eg]] of Object.entries(bad)) console.log(`WRONG ${n} times: ${t}${eg ? ` (${eg})` : ''}`);
if (!Object.keys(bad).length) console.log('ok'); process.exit(Object.keys(bad).length ? 1 : 0);
