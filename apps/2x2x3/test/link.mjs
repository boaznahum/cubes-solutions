// The links into the app (src/link.js, #219):   node test/link.mjs [list|ids]      list: every part of every ready cube with its address; ids: the lines for FIXED
import fs from 'node:fs';
import { links } from '../../shared/test/_link.mjs';
import { ready } from '../src/bank.js'; import { STAGES } from '../src/guide.js'; import { pageOf } from '../src/link.js'; import { first, made } from '../src/way.js';
import { CASES as cases } from './solve.mjs';
// The ids that are out in the world, each with its cube. A line here is never changed or deleted: a link in a guide, a video or a message may have it. A new ready cube: a new line.
const FIXED = {
  c01: 'g6l0iy',
  c02: '68zmf4',
  c03: '1rtnsva',
  c04: 'wpha8',
  c05: '1drmhpm',
  c06: 'y2djy8',
  c07: '1574146',
  c08: '1xvnxra',
  c09: '18zd4zu',
  c10: '1tocuz0',
};
const file = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), bank = JSON.parse(file('../cubes.json')), guide = file('../../../guides/2x2x3/index.html');
links({ FIXED, bank, pageOf, guide, app: '2x2x3', steps: ['1', '2', '3'], stepsOf: (c, way) => made([first(ready(c).colours, way)], cases, 'bank'), first: (s, n) => STAGES[s.stage]?.[0] === +n && !!s.intro, no: ['#ready=c08&step=1.9', '#ready=c08&step=4', '#ready=c99&step=1'] });
