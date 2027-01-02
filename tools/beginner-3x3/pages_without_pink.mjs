// Which pages of the 3x3 app turn a row of moves with no piece in pink? All ready cubes, both ways.   node tools/beginner-3x3/pages_without_pink.mjs
import fs from 'node:fs';
import { ready } from '../../apps/beginner-3x3/src/bank.js'; import { readPage } from '../../apps/beginner-3x3/src/page.js'; import { simple } from '../../apps/beginner-3x3/src/simple.js'; import { first, made } from '../../apps/beginner-3x3/src/way.js';
const file = f => fs.readFileSync(new URL('../../' + f, import.meta.url), 'utf8'), { cases } = readPage(file('guides/beginner-3x3/index.html')), count = {};
for (const way of ['beginner', 'advanced']) for (const c of JSON.parse(file('apps/beginner-3x3/cubes.json'))) for (const s of made([first(ready(c).colours, way)], { beginner: simple(cases), advanced: cases }, 'bank')) {
  if (!s.turn?.length || s.turn.every(m => 'xyz'.includes(m[0]))) continue;
  const pink = l => (l || []).some(m => m.colour === 'orange'), has = pink(s.before) || (s.acts || []).some(a => pink(a.marks)), k = `${way} ${s.stage}`; (count[k] ||= { with: 0, without: 0, which: new Set() })[has ? 'with' : 'without']++; if (!has) count[k].which.add(s.turn.join(' '));
}
for (const [k, v] of Object.entries(count)) console.log(k.padEnd(18), `pink ${v.with}, none ${v.without}`, [...v.which].slice(0, 6).join(' | '));
