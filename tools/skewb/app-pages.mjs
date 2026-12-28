// Every page of the Skewb app for one ready Skewb, to read: the step, the title, the turns, the outlines, how many arrows, the words.   node tools/skewb/app-pages.mjs [which one of the list, 7] [beginner|advanced: only this way]
import fs from 'node:fs';
const APP = new URL('../../apps/skewb/', import.meta.url), load = f => import(new URL('src/' + f, APP)), text = u => fs.readFileSync(new URL(u, APP), 'utf8');
const { ready } = await load('bank.js'), { first, made } = await load('way.js'), { readPage } = await load('page.js'), [n = 7, only] = process.argv.slice(2);
const { cases } = readPage(text('../../guides/skewb/index.html')), rules = { beginner: cases, advanced: cases }, cube = ready(JSON.parse(text('cubes.json'))[n - 1]);
for (const way of only ? [only] : ['beginner', 'advanced']) {
  console.log('=====', way);
  for (const s of made([first(cube.colours, way)], rules, 'bank')) console.log([s.stage, s.title, [s.name, s.sum].filter(Boolean).join(' · '), s.turn.join(' '), 'outlines: ' + s.marks.map(m => `${m.colour} ${m.at || m.ids}`).join('; '), 'arrows: ' + s.acts.filter(a => a.arrows).map(a => a.arrows.length).join()].join(' | '), '\n     ', s.acts.map(a => (typeof a === 'string' ? a : a.say)).filter(Boolean).join(' / '));
}
