// The signs on the last layer (src/signs.js, #266) against the steps of 200 solutions: none before Step 4; at the end of a step every sign of its pieces is a tick; in steps 5 and 6 the cross is locked; none in the middle of a row.   node test/signs.mjs
import fs from 'node:fs';
import { signs } from '../src/signs.js';
import { script } from '../src/guide.js';
import { Cube, SOLVED } from '../src/cube.js';
import { readPage } from '../src/page.js';
import { simple } from '../src/simple.js';
const { cases } = readPage(fs.readFileSync(new URL('../../../guides/beginner-3x3/index.html', import.meta.url), 'utf8')), rules = { beginner: simple(cases), advanced: cases }, N = 200, bad = new Set(), n = { yes: 0, no: 0, safe: 0 }, F = 'UDFBRL';
let seed = 7; const rnd = k => (seed = (seed * 48271) % 2147483647) % k;
for (let i = 0; i < N; i++) {
  const mix = Array.from({ length: 25 }, () => F[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' '), way = i % 2 ? 'advanced' : 'beginner', l = script(new Cube(SOLVED).turn('z2 ' + mix), rules[way], way, { from: 'bank' });
  l.forEach((s, k) => {
    for (const c of [s.cube, s.after]) { const g = signs(s.stage, c); g.forEach(x => n[x.kind]++); if (['start', 'cross', 'corners', 'middle'].includes(s.stage) && g.length) bad.add('a sign before Step 4'); if (new Set(g.map(x => x.id)).size !== g.length) bad.add('two signs on one piece'); if (['places', 'twist'].includes(s.stage) && g.length && (g.length !== 8 || g.filter(x => x.kind === 'safe').length !== 4)) bad.add('the cross has no lock in ' + s.stage); }
    const last = ['up', 'sides', 'places'].includes(s.stage) && l[k + 1]?.stage !== s.stage, g = signs(s.stage, s.after); if (last && (!g.length || g.some(x => x.kind === 'no'))) bad.add(`the end of ${s.stage}: not all ticks (${way})`);
    if (s.done && signs('twist', s.cube).some(x => x.kind === 'no')) bad.add('solved, and a cross');
  });
}
if (Object.values(n).some(x => !x)) bad.add('a kind of sign never came'); console.log(JSON.stringify(n)); [...bad].forEach(b => console.log('WRONG: ' + b)); if (!bad.size) console.log(`ok: ${N} solutions`); process.exit(bad.size ? 1 : 0);
