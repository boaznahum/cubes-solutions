// Can this Skewb be? Every turned Skewb: yes. One with a corner twisted in its place, two centres exchanged, or a wrong colour: no.   node test/legal.mjs
import { CELLS, CORNERS, Cube, SOLVED, squares } from '../src/cube.js';
import { legal } from '../src/legal.js';
let seed = 3, bad = 0, wrongColour = 0; const n = k => { seed = (seed * 48271) % 2147483647; return seed % k; }, ok = (is, what) => { if (!is && bad++ < 5) console.log('WRONG', what); };
for (let i = 0; i < 1000; i++) {
  const c = new Cube(SOLVED).turn(Array.from({ length: 40 }, () => ['R', "R'", 'L', "L'", 'y', 'side'][n(6)]).join(' ')); ok(legal(c.colours).ok, 'a turned Skewb');
  const t = { ...c.colours }, s = squares(CORNERS[n(8)]); [t[s[0]], t[s[1]], t[s[2]]] = [t[s[1]], t[s[2]], t[s[0]]]; ok(legal(t).unsolvable, 'one corner twisted');
  const m = { ...c.colours }; [m.U, m.F] = [m.F, m.U]; ok(legal(m).unsolvable, 'two centres exchanged');
  const w = { ...c.colours }, id = CELLS[n(30)]; w[id] = 'WYBGRO'.replace(w[id], '')[n(5)]; const l = legal(w); ok(!l.ok && l.squares.includes(id), `a wrong colour at ${id}`); wrongColour++;
}
console.log(bad ? `${bad} wrong` : `ok: 1000 turned Skewbs are possible; twisted, exchanged and ${wrongColour} wrong colours are not`); process.exit(bad ? 1 : 0);
