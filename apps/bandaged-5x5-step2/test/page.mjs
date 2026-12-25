// Does the app still follow the guide?  node test/page.mjs
import fs from 'node:fs';
import { readLater, readPage } from '../src/page.js';
import { KNOWN, KNOWN34, mark } from '../src/recipe.js';
import { COLOURS } from '../src/engine.js';
import { CELLS, spec } from '../src/cube.js';
import { SAY34 } from '../src/guide34.js';
import { SAY5 } from '../src/guide5.js';
const read = f => fs.readFileSync(new URL('../../../guides/bandaged-5x5/' + f, import.meta.url), 'utf8'), { recipe, cases } = readPage(read('index.html')), later = readLater(read('index.html'), JSON.parse(read('algs.json')), read('../beginner-3x3/index.html')), bad = [];
for (const n of [3, 4]) {
  if (mark(later.words[n]) !== KNOWN34[n]) bad.push(`step ${n}: the recipe's words changed (now ${mark(later.words[n])}). Read them, check src/engine34.js, then change src/recipe.js:\n${later.words[n]}`);
  for (const c of later[n]) { c.moves.split(' ').forEach(spec); if (!c.check.flat().every(r => /^[FRBLUD][1-5]{2} !?= [FRBLUD]$/.test(r)) || (n === 4 && (c.check.length !== 2 || !/ = U$/.test(c.check[0]) || !/!= U$/.test(c.check[1])))) bad.push(`${c.id}: what is ${JSON.stringify(c.check)}?`); }
}
for (const n of Object.keys(later[5].words)) if (mark(later.words[n]) !== KNOWN34[n]) bad.push(`step 5: the words of ${n === '5' ? 'the page' : `the 3x3 guide, ${n},`} changed (now ${mark(later.words[n])}). Read them, check src/engine5.js, then change src/recipe.js:\n${later.words[n]}`);
for (const c of later[5].cases) c.moves.forEach(spec);
// the sentences of all steps are in one list: a name that is there twice would take another step's sentence away
const own = read('../../apps/bandaged-5x5-step2/src/guide.js').split('export const SAY')[1].split('\n};')[0], named = l => l.filter(k => new RegExp(`(^|[,{]|\\n) *${k}:`).test(own));
for (const k of [...named(Object.keys(SAY34)), ...named(Object.keys(SAY5)), ...Object.keys(SAY5).filter(k => k in SAY34)]) bad.push(`two sentences have the name "${k}"`);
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
console.log(bad.length ? bad.join('\n') : `${cases.length} cases, ${later[3].length} of step 3 ${later[4].length} of step 4, ${later[5].cases.length} of step 5, the recipes' words are the known ones`);
process.exit(bad.length ? 1 : 0);
