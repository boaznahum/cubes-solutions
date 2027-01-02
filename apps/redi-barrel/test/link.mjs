// The links into the app (src/link.js, #219):   node test/link.mjs [list|ids]      list: every part of every ready barrel with its address; ids: the lines for FIXED
import fs from 'node:fs';
import { links } from '../../shared/test/_link.mjs';
import { ready } from '../src/bank.js'; import { STAGES } from '../src/guide.js'; import { pageOf } from '../src/link.js'; import { first, made } from '../src/way.js'; import { RECIPES } from '../src/recipe.js';
// The ids that are out in the world, each with its barrel. A line here is never changed or deleted: a link in a guide, a video or a message may have it. A new ready barrel: a new line.
const FIXED = {
  c01: 'j2z9h0',
  c02: '1pupagk',
  c03: '1x5g2gc',
  c04: '1b9v9of',
  c05: '1bgd6lo',
  c06: '1qalg8l',
  c07: 'nzbcq3',
  c08: 'zcxxvq',
  c09: '12ypnor',
  c10: 'kc39um',
  c11: 't0au82',
  c12: '1fskb61',
};
const file = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), bank = JSON.parse(file('../cubes.json')).map(c => ({ ...c, colours: c.barrel })), guide = file('../../../guides/redi-barrel/index.html');
links({ FIXED, bank, pageOf, guide, app: 'redi-barrel', steps: ['1', '2', '3'], stepsOf: (c, way) => made([first(ready(c), way)], RECIPES, 'bank'), first: (s, n) => STAGES[s.stage]?.[0] === +n && (!!s.intro || s.title === 'Turn it over'), no: ['#ready=c08&step=4', '#ready=c99&step=1', '#ready=c08&step=1.99'] });
