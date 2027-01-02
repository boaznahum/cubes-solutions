// Six faces with plain colours, in any order and any way round: is the true cube found, and does the page say how to hold it?   node test/assemble.mjs [N, 300 if left out]
import { Cube, SOLVED } from '../src/cube.js';
import { assemble, oneName } from '../src/assemble.js';
import { legal } from '../src/legal.js';
import { scramble } from './solve.mjs';
const N = +(process.argv[2] || 300), RGB = { Y: [236, 222, 50], W: [226, 224, 222], B: [40, 100, 205], G: [50, 165, 80], R: [195, 40, 52], O: [244, 125, 38] }, bad = {}, many = {}, clear = {}; let seed = 3, ms = 0, longest = 0;
const rnd = k => { seed = (seed * 48271) % 2147483647; return seed % k; }, wrong = t => { bad[t] = (bad[t] || 0) + 1; }, TALL = ['11', '12', '21', '22', '31', '32'], HOLDS = ['', 'z2'].flatMap(a => ['', ' y', ' y2', " y'"].map(b => (a + b).trim()));
/** A face one quarter clockwise: [columns, squares]. */
const spin = ([w, s]) => { const h = s.length / w, o = []; for (let r = 0; r < w; r++) for (let c = 0; c < h; c++) o.push(s[(h - 1 - c) * w + r]); return [h, o]; };
/** The six photos of a cube: any order, any way round, each square a little other than plain, and each photo in its own light. */
export const photos = colours => { const l = [...'UDFBRL'].map(f => { const ids = 'UD'.includes(f) ? TALL.slice(0, 4) : TALL, lamp = [0, 1, 2].map(() => .9 + rnd(21) / 100); let q = [2, ids.map(k => RGB[colours[f + k]].map((v, i) => Math.max(0, Math.min(255, (v + rnd(17) - 8) * lamp[i]))))], name = [2, ids.map(k => colours[f + k])]; for (let w = rnd(4); w; w--) { q = spin(q); name = spin(name); } return { cols: q[0], squares: q[1], name: name[1] }; }); for (let i = 5; i; i--) { const j = rnd(i + 1); [l[i], l[j]] = [l[j], l[i]]; } return l; };
for (let k = 0; k < N; k++) {
  const c = new Cube(SOLVED).turn(k % 9 ? scramble(k + 1) : scramble(k + 1).split(' ').slice(0, k % 5).join(' ')), l = photos(c.colours), t = performance.now(), r = assemble(l), took = performance.now() - t; ms += took; longest = Math.max(longest, took);
  if (r.error) { wrong('no cube: ' + r.error); continue; }
  if (!r.cubes.some(x => oneName(x.colours) === oneName(c.colours))) wrong('the true cube is not among them'); if (r.cubes.some(x => !legal(x.colours).ok)) wrong('a cube that cannot be'); many[r.cubes.length] = (many[r.cubes.length] || 0) + 1;
  // the photo that is in front: upright, or after half a turn; and "clear" is true
  const { photo, clear: how } = r.front, f = l[photo], up = f.cols === 2 ? f.name : spin([3, f.name])[1], looks = x => TALL.every((k, i) => x.colours['F' + k] === up[i]); if (r.cubes.length > 1) clear[how] = (clear[how] || 0) + 1;
  for (const x of r.cubes) { const ways = HOLDS.filter(m => looks(x.copy().turn(m))).length; if (!looks(x)) wrong('the photo is not in front'); if (how === 'yes' && r.cubes.length > 1 && ways !== 1 || how === 'half' && ways !== 2 || how === 'no' && ways < 2) wrong(`"${how}", but there are ${ways} ways to hold it`); }
}
for (let k = 0; k < 40; k++) {
  const c = new Cube(SOLVED).turn(scramble(k + 1000)), l = photos(c.colours), side = l.findIndex(f => f.squares.length === 6), q = assemble(l.map((f, i) => (i === l.findLastIndex(x => x.squares.length === 6) ? l[side] : f))); many['a side twice: ' + (q.error || 'a cube')] = (many['a side twice: ' + (q.error || 'a cube')] || 0) + 1;
  const small = assemble(l.map((f, i) => (i === side ? l.find(x => x.squares.length === 4) : f))); if (small.error !== 'kinds' || small.small !== 3) wrong('three small faces are not noticed');
  const twist = { ...c.colours, U22: c.colours.F12, F12: c.colours.R11, R11: c.colours.U22 }, r = assemble(photos(twist)); if (!r.error && r.solvable && r.cubes.some(x => oneName(x.colours) === oneName(twist))) wrong('a twisted corner said to be all right');
}
console.log(`${N} cubes, ${Math.round(ms / N)} ms each, ${Math.round(longest)} at most; so many cubes fit: ${JSON.stringify(many)}; how clear the photo in front is: ${JSON.stringify(clear)}`); console.log(Object.keys(bad).length ? 'WRONG ' + JSON.stringify(bad) : 'all right'); process.exit(Object.keys(bad).length ? 1 : 0);
