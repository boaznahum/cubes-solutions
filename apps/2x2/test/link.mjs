// The links into the app (src/link.js, #219):   node test/link.mjs [list|ids]      list: every part of every ready cube with its address; ids: the lines for FIXED
import fs from 'node:fs';
import { links } from '../../shared/test/_link.mjs';
import { ready } from '../src/bank.js'; import { STAGES } from '../src/guide.js'; import { pageOf } from '../src/link.js'; import { readPage } from '../src/page.js'; import { first, made } from '../src/way.js';
// The ids that are out in the world, each with its cube. A line here is never changed or deleted: a link in a guide, a video or a message may have it. A new ready cube: a new line.
const FIXED = {
  c01: '8aqahy',
  c02: '12auucm',
  c03: 'm2ahay',
  c04: 'f9n08w',
  c05: '50u57e',
  c06: 'nk4iee',
  c07: '1wypkx4',
  c08: '1dvlwj2',
  c09: '12oqkbo',
  c10: '1sc0keu',
};
const file = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), bank = JSON.parse(file('../cubes.json')), guide = file('../../../guides/2x2/index.html'), { cases } = readPage(guide);
links({ FIXED, bank, pageOf, guide, app: '2x2', steps: ['1', '2', '3'], stepsOf: (c, way) => made([first(ready(c).colours, way)], cases, 'bank'), first: (s, n) => STAGES[s.stage]?.[0] === +n && !!s.intro, no: ['#ready=c08&step=1.5', '#ready=c08&step=4', '#ready=c01&step=1.1'],
  more: is => { is('#ready=c08&step=1.3', 'the third corner', r => r.s.title === 'White-blue-orange corner' && r.s.count === 2); is('#ready=c08&step=2.2', 'the second time of the sequence', r => r.s.stage === 'places' && r.steps[r.i + 1].sequence); is('#ready=c08&step=3.1', 'the turn to the first corner', r => r.s.name === 'The next corner'); } });
