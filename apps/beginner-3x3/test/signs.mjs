// The signs on the last layer (src/signs.js, #266) against the steps of 200 solutions: none before Step 4; at the end of a step every sign of its pieces is a tick; in steps 5 and 6 the cross is locked; and at every turn each rides on its own piece and doesn't change until the last layer is whole again (#276).   node test/signs.mjs
import fs from 'node:fs';
import { hidden, signs, standing } from '../src/signs.js';
import { script } from '../src/guide.js';
import { Cube, PLACES, SOLVED, squares } from '../src/cube.js';
import { readPage } from '../src/page.js';
import { simple } from '../src/simple.js';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/beginner-3x3/index.html', import.meta.url), 'utf8')), rules = { beginner: simple(cases), advanced: cases }, N = 200, bad = new Set(), n = { yes: 0, no: 0, safe: 0 }, F = 'UDFBRL', placeOf = id => PLACES.find(p => squares(p).includes(id)); let rode = 0;
let seed = 7; const rnd = k => (seed = (seed * 48271) % 2147483647) % k;
for (let i = 0; i < N; i++) {
  const mix = Array.from({ length: 25 }, () => F[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' '), way = i % 2 ? 'advanced' : 'beginner', l = script(new Cube(SOLVED).turn('z2 ' + mix), rules[way], way, { from: 'bank' });
  let was = null;
  l.forEach((s, k) => {
    for (let made = 0; made <= s.turn.length; made++) {
      const c = s.cube.copy().turn(s.turn.slice(0, made).join(' ')), g = standing(l, k, made), whole = !made || made === s.turn.length ? signs(s.stage, c) : []; if (s.done || !['up', 'sides', 'places', 'twist'].includes(s.stage)) { if (g.length) bad.add('a sign where none belongs'); was = null; continue; }
      const now = Object.fromEntries(g.map(x => [c.piece(placeOf(x.id)), x.kind])), names = Object.keys(now); if (!g.length) bad.add(`no signs in ${s.stage}`); if (names.length !== g.length || !names.every(p => p.includes('Y'))) bad.add('a sign on another piece');
      if (g.some(x => hidden(x.id) && squares(placeOf(x.id)).some(id => !hidden(id)))) bad.add('a sign on a hidden side of a piece that is seen');
      if (whole.length) { if (JSON.stringify(whole) !== JSON.stringify(g)) bad.add('the last layer is whole, and the signs are not those of it'); } else { rode++; if (was && names.some(p => was[p] !== now[p])) bad.add(`a sign changes in the middle of a row (${s.stage}, ${way})`); }
      was = now;
    }
    for (const c of [s.cube, s.after]) { const g = signs(s.stage, c); g.forEach(x => n[x.kind]++); if (['start', 'cross', 'corners', 'middle'].includes(s.stage) && g.length) bad.add('a sign before Step 4'); if (new Set(g.map(x => x.id)).size !== g.length) bad.add('two signs on one piece'); if (['places', 'twist'].includes(s.stage) && g.length && (g.length !== 8 || g.filter(x => x.kind === 'safe').length !== 4)) bad.add('the cross has no lock in ' + s.stage); }
    const last = ['up', 'sides', 'places'].includes(s.stage) && l[k + 1]?.stage !== s.stage, g = signs(s.stage, s.after); if (last && (!g.length || g.some(x => x.kind === 'no'))) bad.add(`the end of ${s.stage}: not all ticks (${way})`);
    if (s.done && signs('twist', s.cube).some(x => x.kind === 'no')) bad.add('solved, and a cross');
  });
}
if (Object.values(n).some(x => !x)) bad.add('a kind of sign never came'); if (!rode) bad.add('none ever rode'); console.log(JSON.stringify(n), rode, 'moments in the middle of a row'); [...bad].forEach(b => console.log('WRONG: ' + b)); if (!bad.size) console.log(`ok: ${N} solutions`); process.exit(bad.size ? 1 : 0);
