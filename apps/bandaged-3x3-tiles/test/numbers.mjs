// The numbers on the cube in the loop and the top loop (Boaz, 2027-01-01): played on the cube, the corner at each place is at the launch position, or home, after exactly so many times and not before; the sentence says the number of the corner that is looked at; the 0 stands where the page's goal is; every number is on a side that is seen.   node test/numbers.mjs
import { SOLVED, anyCube, random } from './_solved.mjs';
import { PAIRS, engine } from '../src/engine.js';
import { numbers, page, standing } from '../src/guide.js';
import { pagesOf } from '../src/parts.js';
const E = engine(SOLVED()), rnd = random(23), bad = new Set(), seen = {}; let pages = 0;
for (let i = 0; i < 250; i++) for (const p of pagesOf(E, anyCube(rnd), [{ way: 'beginner' }])) {
  const l = numbers(p, E); if (p.kind !== 'loop') { if (l.length) bad.add(`${p.sub} ${p.kind}: a number on a page without a loop`); continue; }
  pages++; (seen[p.sub] ||= new Set()).add(p.times); if (l.length !== (p.name === 'top' ? 3 : 5)) bad.add(`${p.sub}: ${l.length} numbers`);
  for (const { place, number, ids, colour } of l) {
    const c = p.before.copy(), pair = PAIRS.find(x => E.whereIs(c, x) === place); let n = 0; while (E.whereIs(c, pair) !== p.goal && n < 9) { c.turn(p.moves.join(' ')); n++; }
    if (n !== number) bad.add(`${p.sub}: at ${place} stands ${number}, it takes ${n}`); if (!'UFR'.includes(ids[0][0])) bad.add(`${p.sub}: the number at ${place} is on a hidden side`);
    if (place === p.from && (number !== p.times || colour !== 'orange' || !['en', 'he'].every(x => page(p, x).lines[2][1].includes(`: ${number}.`)))) bad.add(`${p.sub}: the corner at ${place}: ${number}, the page says ${p.times}`); if ((number === 0) !== (place === p.goal)) bad.add(`${p.sub}: 0 at ${place}`);
  }
  if (standing(p, E, 1).some(s => s.number !== undefined)) bad.add(`${p.sub}: numbers while it is played`); const at = standing(p, E, 0).map(s => s.place || E.whereIs(p.before, s.pair)); if (new Set(at).size !== at.length) bad.add(`${p.sub}: two signs at one place`);
}
if (Object.keys(seen).sort().join() !== '2.1.2,2.2.1,2.3,2.4.1,3') bad.add(`steps ${Object.keys(seen)}`);
console.log([...bad].slice(0, 12).map(t => 'WRONG ' + t).join('\n') || `ok  ${pages} pages of a loop, ${Object.entries(seen).map(([s, n]) => `${s}: 1 to ${Math.max(...n)}`).join(', ')}`); process.exit(bad.size ? 1 : 0);
