// Does the app still follow the guide?  node test/page.mjs
import fs from 'node:fs';
import { readPage } from '../src/page.js';
import { KNOWN, mark } from '../src/recipe.js';
import { COLOURS } from '../src/engine.js';
import { CELLS, spec } from '../src/cube.js';
const { recipe, cases } = readPage(fs.readFileSync(new URL('../../../guides/bandaged-5x5/index.html', import.meta.url), 'utf8')), bad = [];
if (mark(recipe) !== KNOWN) bad.push(`the recipe's words changed (now ${mark(recipe)}). Read them, check src/engine.js, then change src/recipe.js:\n${recipe}`);
cases.forEach((c, i) => {
  if (c.number !== i + 1) bad.push(`case ${c.number} is not in order`);
  if (!COLOURS.includes(c.colour)) bad.push(`case ${c.number}: a new colour, ${c.colour}`);
  for (const p of c.pictures) {
    p.moves.split(' ').forEach(spec);
    for (const t of [p.tile, p.free, p.alsofree, p.occupied, ...p.red].filter(Boolean)) if (t.split(' ').length !== 2 || t.split(' ').some(x => !CELLS.includes(x))) bad.push(`case ${c.number}: what is ${t}?`);
  }
});
if (cases.some((c, i) => i && COLOURS.indexOf(c.colour) < COLOURS.indexOf(cases[i - 1].colour))) bad.push('the colours are not in the order green, blue, grey');
console.log(bad.length ? bad.join('\n') : `${cases.length} cases, the recipe's words are the known ones`);
process.exit(bad.length ? 1 : 0);
