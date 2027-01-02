// #75: the cyan outline stays from the explanation to the end of the row, goes with the turns that take its place, and at the end the piece stands in it. In all ready cubes, both ways, every step.
//   node test/slot.mjs [-v]        -v: each kind of row once
import fs from 'node:fs';
import { readLater, readPage } from '../src/page.js';
import { script } from '../src/guide.js';
import { ready } from '../src/bank.js';
import { moved, pieceOf } from '../src/cube.js';
const read = f => fs.readFileSync(new URL('../../../guides/bandaged-5x5/' + f, import.meta.url), 'utf8'), { cases } = readPage(read('index.html')), later = readLater(read('index.html'), JSON.parse(read('algs.json')), read('../beginner-3x3/index.html'));
const bank = JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url))), of = (l, c) => (l || []).filter(m => m.colour === c), norm = m => [...new Set(m.place.split(' ').flatMap(id => (m.only || m.place.includes(' ') ? [id] : pieceOf(id))))].sort().join(' ');
const tab = {}, wrong = {}, add = (t, k, x) => { (t[k] = t[k] || []).push(x); };
for (const way of ['learn', 'quick']) for (const b of bank) {
  const steps = script(ready(b), cases, way, 'bank', later); let last = [], left = 0, met = false;      // last: the cyan on the page before this step; left: turns of the row still to come; met: the piece is in the cyan outline
  for (let n = 0; n < steps.length; n++) {
    const s = steps[n], part = s.place?.part || s.part || 2, where = `step ${part}, ${s.sequence ? 'a row' : 'one turn'}`, name = `${b.name}, ${way}, ${n}: ${s.title}`;
    if (s.turn.length && !s.tries) {
      const turns = s.acts.filter(a => a.move), i = s.acts.indexOf(turns[0]), told = s.acts.slice(0, i).filter(a => a.marks).pop(), there = told ? of(told.marks, 'cyan') : s.before ? of(s.before, 'cyan') : s.sequence ? last : [];
      if (s.sequence && left <= 0) { left = s.sequence.length; if (!s.more || s.at) met = false; } if (s.sequence) left -= s.turn.length;
      if (s.sequence && last.length && !told && !there.length) add(wrong, `${where}: the cyan outline goes out before the moves`, name);
      let c = there; for (const a of s.acts.slice(i)) { if (!a.move) { if (a.marks && !c.length) c = of(a.marks, 'cyan'); continue; } /* after a turn of the whole cube the place is named and outlined */ const now = of(a.along, 'cyan'); if (now.map(norm).join('|') !== c.map(norm).join('|')) add(wrong, `${where}: the cyan outline is lost or jumps`, `${name}: ${a.move}: ${c.map(norm)} > ${now.map(norm)}`); c = now.map(m => (m.still ? m : { ...m, place: moved(m.place, a.move) })); }
      if (there.length) {
        const e = of(s.marks, 'cyan'); if (e.map(norm).join('|') !== c.map(norm).join('|')) add(wrong, `${where}: at the end the cyan outline is lost or jumps`, `${name}: ${c.map(norm)} > ${e.map(norm)}`);
        const t = steps[n + 1], single = s.place?.part === 1 && s.sequence?.length === 1 && t?.sequence && t.place?.id === s.place.id, above = s.place?.stage === 'middle' && s.place.id === 'set', over = s.sequence && !above &&      /* above: the edge only comes above its centre, the next row takes it home */ left <= 0 && !(t?.sequence && t.more && !t.at) && !single;
        for (const a of turns) { const cy = of(a.along, 'cyan').map(norm), or = of(a.along, 'orange').map(norm), is = cy.length > 0 && cy.every(x => or.includes(x)); if (met && !is && s.sequence) add(tab, `${where}: the piece was in it, and leaves it again`, `${name}: ${a.move}`); met = is; } if (over) { const o = of(s.marks, 'orange').map(norm), out = e.filter(m => !o.includes(norm(m))); add(tab, `${where}: ${out.length ? `the piece is NOT in it at the end${part === 1 ? ' (step 1: this row only takes the piece out or turns it, the next one brings it home)' : ''}` : 'the piece stands in it at the end'}`, `${name}: cyan ${e.map(norm)}, orange ${o}`); if (out.length && part !== 1) add(wrong, `${where}: the piece is not in the cyan outline at the end`, `${name}: cyan ${e.map(norm)}, orange ${o}`); }
      }
    }
    const full = of(s.marks, 'orange').map(norm); last = of(s.marks, 'cyan').filter(m => !full.includes(norm(m)));      // where the piece stands already, nothing is open
  }
}
for (const [k, l] of Object.entries(tab)) console.log(`${l.length} times: ${k}${process.argv.includes('-v') ? ` (${l[0]})` : ''}`);
for (const [k, l] of Object.entries(wrong)) console.log(`WRONG ${l.length} times: ${k} (${l[0]})`);
if (!Object.keys(tab).length) console.log('WRONG: no cyan outline at all');
process.exit(Object.keys(wrong).length || !Object.keys(tab).length ? 1 : 0);
