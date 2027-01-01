// The links into the app (src/link.js, #219):   node test/link.mjs [list|ids]      list: every part of every ready cube with its address; ids: the lines for FIXED
import fs from 'node:fs';
import { links } from '../../shared/test/_link.mjs';
import { ready } from '../src/bank.js'; import { STAGES } from '../src/guide.js'; import { pageOf } from '../src/link.js'; import { readPage } from '../src/page.js'; import { first, made } from '../src/way.js';
// The ids that are out in the world, each with its cube. A line here is never changed or deleted: a link in a guide, a video or a message may have it. A new ready cube: a new line.
const FIXED = {
  c01: 'p8jghe',
  c02: '1gdv19e',
  c03: 'vt215q',
  c04: '1a9x0zq',
  c05: '1mxx0ee',
  c06: 'e1ejeg',
  c07: '18d1czk',
};
const file = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), bank = JSON.parse(file('../cubes.json')), guide = file('../../../guides/skewb/index.html'), { cases } = readPage(guide);
links({ FIXED, bank, pageOf, guide, app: 'skewb', steps: ['1', '2', '3', '4'], stepsOf: (c, way) => made([first(ready(c).colours, way)], { beginner: cases, advanced: cases }, 'bank'), first: (s, n) => STAGES[s.stage]?.[0] === +n && !!s.intro, no: ['#ready=c05&step=1.5', '#ready=c05&step=5'],
  more: is => { is('#ready=c05&step=1.3', 'the third corner', r => r.s.count === 2 && r.s.title === 'The next corner'); is('#ready=c05&step=4.1', 'the case', r => r.s.title === 'One matches'); } });
