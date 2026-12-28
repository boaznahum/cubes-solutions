// The ready cubes: each is solved to the end with the cases that build/bank.py says, and together they use every case.   node test/bank.mjs
import fs from 'node:fs';
import { readLater, readPage } from '../src/page.js';
import { about, ready } from '../src/bank.js';
import { script } from '../src/guide.js';
import { UP, pieceOf } from '../src/cube.js';
import { solved } from '../src/guide6.js';
const read = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), guide = '../../../guides/bandaged-5x5/', { cases } = readPage(read(guide + 'index.html')), later = readLater(read(guide + 'index.html'), JSON.parse(read(guide + 'algs.json')), read(guide + '../beginner-3x3/index.html'));
let bad = 0;
const seen = new Set();
const solves = s => { const up = c => c.look().filter(t => UP.includes(t)).length; return s.place.colour === 'green' && s.sequence.length === s.turn.length && up(s.after) > up(s.cube); };      // cases 9 and 11 only prepare
const orange = s => s.marks.filter(m => m.colour === 'orange');      // the cyan place stays there to the end of the row (#75)
// step 5: while a piece goes to its place, the outline ends on squares that fit the centres of their faces
const on5 = all => all.filter(s => s.part === 5 && s.place.stage === 'middle' && s.sequence && (s.at ?? s.sequence.length - 1) === s.sequence.length - 1 && s.place.id === 'middle-in').every(s => orange(s).length === 1 && pieceOf(orange(s)[0].place).every(q => s.after.colours[q] === s.after.colours[q[0] + '33']));
// step 6: the same for each half and each centre that goes to its place ("Good, it is in its place", or the case after a cyan outline)
const on6 = all => { let to = null; return all.filter(s => s.part === 6).every(s => {
  const cyan = s.marks.filter(m => m.colour === 'cyan').map(m => m.place);
  if (cyan.length && !s.sequence) to = cyan.length === 1 ? cyan[0] : null;
  if (!s.sequence || s.lines.some(l => /^Part [12] /.test(l.text)) || (s.at ?? s.sequence.length - 1) < s.sequence.length - 1 || !to) return true;
  const end = orange(s)[0].place, good = pieceOf(end).includes(to) && pieceOf(end).every(q => s.after.colours[q] === s.after.colours[q[0] + '33']); to = null; return good;
}); };
// steps 3 and 4: during a case's moves the orange outline ends where the cyan one was, and is on the face of its colour (4: on yellow)
const on34 = all => { let cyan; return all.filter(s => s.part > 2 && s.part < 5).every(s => {
  if (s.place.name && !s.tiles) cyan = s.marks.filter(m => m.colour === 'cyan').map(m => m.place).join();
  if (!s.tiles || (s.at !== undefined && s.at + 1 < s.sequence.length)) return true;
  const end = orange(s).map(m => m.place), c = s.after.colours;
  return end.join() === cyan && end.every(p => p.split(' ').every(q => c[q] === c[q[0] + '33']));
}); };
// the orange outline stays on one tile through the moves: it lies on a long tile before and after each of them, and at the end of a green case it is up
// no screen without a word or a turn
const speaks = all => all.every(s => s.acts.length || s.tries?.length || s.turn.length);
const follows = all => speaks(all) && on34(all) && on5(all) && on6(all) && all.filter(s => s.tile).every((s, i, l) => s.cube.look().includes(s.tile) && s.after.look().includes(orange(s)[0].place) && (l[i + 1] && s.at + 1 < s.sequence.length ? l[i + 1].tile === orange(s)[0].place : UP.includes(orange(s)[0].place) || !solves(s)));
for (const c of JSON.parse(read('../cubes.json'))) {
  const cube = ready(c), steps = script(cube, cases, 'quick', 'bank', later), a = about(cube, cases, later), done = !!steps[steps.length - 1].done && solved(steps[steps.length - 1].after);
  const later1 = steps.filter(s => s.sequence && s.part && !s.more && s.place.id !== 'set').map(s => s.place.id + (s.part === 5 && ['middle-in', 'cross-up', 'sides', 'twist'].includes(s.place.id) ? ' ' + s.sequence.join(' ') : '')); later1.forEach(id => seen.add(id));
  const used = a.part !== 2 ? a.used.map(u => u.id) : steps.filter(s => s.sequence && !s.part).map(s => { const k = cases.find(x => x.number === s.place.number); return s.place.number + (k.pictures[1].moves === s.sequence.join(' ') ? 'm' : ''); });
  used.forEach(u => seen.add(u));
  const stays = follows(steps) && follows(script(cube, cases, 'learn', 'bank', later)), ok = done && stays && used.join(' ') === c.needs;
  bad += !ok;
  console.log(ok ? 'ok ' : 'NOT', c.name, '|', a.part !== 2 ? `from step ${a.part}` : `${a.down} down | ${a.colours.map(x => x.colour + ' ' + x.cases.join(' ')).join(', ')}`, `| then ${later1.length} cases of the other steps`, ok ? '' : `| ${stays ? '' : 'the outline LEAVES the tile, '}${done ? 'solved' : 'NOT SOLVED'}, now ${used.join(' ')}, build/bank.py says ${c.needs}`);
}
const all = cases.flatMap(c => [c.number + '', c.number + 'm']), missing = all.filter(x => !seen.has(x));
for (const n of [3, 4]) for (const x of later[n]) if (!seen.has(x.id)) { bad++; console.log('no cube uses', x.id); }
for (const n of ['6a', '6b', '6c']) for (const x of later[6][n]) if (x.moves !== 'u' && !seen.has(x.id)) { bad++; console.log('no cube uses', x.id); }
for (const k of ['middle-in', 'middle-out', 'cross-up', 'sides', 'swap', 'places', 'places-none', 'twist']) if (![...seen].some(x => x.split(' ')[0] === k)) { bad++; console.log('no cube uses', k); }
if (cases.some(c => !seen.has(c.number + '') && !seen.has(c.number + 'm'))) bad++;
console.log('not used by any:', missing.join(' ') || 'none', '(m = the mirror)');
process.exit(bad ? 1 : 0);
