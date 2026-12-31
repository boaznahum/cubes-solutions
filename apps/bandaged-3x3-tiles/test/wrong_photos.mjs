// Six photos that can't be right: the page must say so.
//   node test/wrong_photos.mjs [PART OF 4]    Exit 1: a wrong cube without a word
import { reader } from '../src/assemble.js';
import { SOLVED, anyCube, random } from './_solved.mjs';
import { shoot } from './_shoot.mjs';
const part = +(process.argv[2] || 0), rnd = random(100 + part), pick = l => l[Math.floor(rnd() * l.length)], { assemble, fits, cubes } = reader(SOLVED()), N = 40; let bad = 0;
const swap = (c, a, b) => { const x = c.copy(); a.forEach((id, i) => { [x.colours[id], x.colours[b[i]]] = [c.colours[b[i]], c.colours[a[i]]]; }); return x; }, one = c => Object.keys(c.colours).filter(id => !c.long()[id] && id.slice(1) !== '22');
const KINDS = {
  'two long tiles changed places': c => { const a = pick(c.tiles), b = pick(c.tiles.filter(t => c.colours[t[0]] !== c.colours[a[0]])); const x = swap(c, a, b); return [x, shoot(x, rnd)]; },
  'two small tiles changed places': c => { const l = one(c), a = pick(l), b = pick(l.filter(t => c.colours[t] !== c.colours[a])); const x = swap(c, [a], [b]); return [x, shoot(x, rnd)]; },
  'one face twice': (c, o) => { const p = shoot(c, rnd, o); p[1] = p[0]; return [null, p]; },
  'a layer turned between the photos': (c, o) => { const x = c.copy(); x.turn(pick([...'UDFBRL'].flatMap(f => [f, f + "'", f + '2']).filter(m => !c.blocked(m)))); const a = shoot(c, rnd, o), b = shoot(x, rnd, o); return [null, a.map((p, k) => (k < 3 ? p : b[k]))]; },
};
for (const kind of ['one face twice', 'a layer turned between the photos']) KINDS[kind + ', with a lamp'] = c => KINDS[kind](c, { own: true, shine: true });
for (const [kind, make] of Object.entries(KINDS)) {
  const n = { said: 0, framed: 0, real: 0, SILENT: 0 };                // said: not sure, or an error; framed: only the squares are framed; real: it looks like a real cube now
  for (let i = 0; i < N; i++) { const [x, photos] = make(anyCube(rnd)), r = assemble(photos); n[r.error || !r.sure ? 'said' : r.odd.length ? 'framed' : x && fits(r.cube).some(k => k.look() === x.look()) ? 'real' : 'SILENT']++; }
  if (n.SILENT) { bad++; } console.log(kind.padEnd(50), JSON.stringify(n));
}
if (cubes.count !== 1108800) { bad++; console.log('not 1,108,800 cubes'); }
process.exit(bad ? 1 : 0);
