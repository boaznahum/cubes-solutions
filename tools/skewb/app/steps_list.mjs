// Every page of the Skewb app's guiding for the ready Skewbs: the hidden faces it draws, its turns, where its outlined pieces go, its arrows, its first words.
//   node tools/skewb/app/steps_list.mjs [c05 ...] [beginner | advanced] [colours: the 30 squares before each page too]
import fs from 'node:fs';
const A = new URL('../../../apps/skewb/', import.meta.url), [{ script }, { readPage }, { ready, packed }, { needed }, { movedTo }] = await Promise.all(['guide.js', 'page.js', 'bank.js', 'view.js', 'cube.js'].map(f => import(new URL('src/' + f, A))));
const { cases } = readPage(fs.readFileSync(new URL('../../guides/skewb/index.html', A), 'utf8')), args = process.argv.slice(2), ids = args.filter(a => /^c\d+$/.test(a)), ways = ['beginner', 'advanced'].filter(w => args.includes(w) || !args.some(a => /^(beginner|advanced)$/.test(a)));
for (const c of JSON.parse(fs.readFileSync(new URL('cubes.json', A)))) if (!ids.length || ids.includes(c.id)) for (const way of ways) {
  const steps = script(ready(c), cases, way, { from: 'bank' }), faces = needed(steps);
  steps.forEach((s, i) => { const go = s.before.filter(m => m.colour === 'orange').map(m => `${m.at}>${s.turn.reduce(movedTo, m.at)}`).join(','), arrows = s.acts.flatMap(a => a.arrows || []).map(a => a.join(':')).join(' ');
    console.log([c.id, way, i + 1, s.stage, s.title, s.sum || '', `faces ${faces[i] || '-'}`, `turns ${s.turn.join(' ') || '-'}`, go, arrows, args.includes('colours') ? packed(s.cube) : '', s.acts.map(a => a.say || (typeof a === 'string' ? a : '')).filter(Boolean).join(' ').slice(0, 100)].filter(Boolean).join(' | ')); });
}
