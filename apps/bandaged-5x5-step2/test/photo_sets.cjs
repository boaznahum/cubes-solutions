// The sets of photos must always be recognized (Boaz, 2026-12-25). The whole page, as a reader: add the six photos, "Yes, start": is it the right cube?
//   NODE_PATH=$(npm root -g) node test/photo_sets.cjs DIR [live]      DIR: the sets of photos as in the README, DIR/real/NAME and DIR/drawn. All real ones, and the first two made-up ones
// (test/photos.py DIR sets looks at all of them, but not at the page. The real photos are in Drive; never in git.)
const fs = require('fs'), path = require('path'), { open, shown, taken } = require('./site.cjs'), [dir, address] = process.argv.slice(2);
const turn = s => [...s].map((_, i) => s[(4 - i % 5) * 5 + Math.floor(i / 5)]).join(''), around = s => [0, 1, 2].reduce(l => [...l, turn(l[l.length - 1])], [s]);
(async () => {
  const real = path.join(dir, 'real'), drawn = path.join(dir, 'drawn'), sets = []; let bad = 0;
  if (fs.existsSync(real)) for (const d of fs.readdirSync(real)) sets.push({ name: 'real/' + d, files: [1, 2, 3, 4, 5, 6].map(k => path.join(real, d, k + '.jpg')), seen: JSON.parse(fs.readFileSync(path.join(real, d, 'truth.json'))).seen });
  if (fs.existsSync(path.join(drawn, 'cubes.json'))) JSON.parse(fs.readFileSync(path.join(drawn, 'cubes.json'))).slice(0, 2).forEach((c, n) => sets.push({ name: 'drawn/' + n, files: [0, 1, 2, 3, 4, 5].map(k => path.join(drawn, `${n}-${k}.jpg`)), answer: c.answer }));
  const site = await open(address); console.log(site.url); for (const [k, d] of [['real', real], ['drawn', drawn]]) if (!sets.some(s => s.name.startsWith(k))) { console.log(`WRONG: no photos in ${d}`); bad++; }
  await Promise.all(sets.map(async ({ name, files, seen, answer }) => {
    const wrong = [], t0 = Date.now(); let note = '';
    try {
      const p = await site.page(), s = await shown(p, files); note = s.says;
      if (!s.start) wrong.push(`no cube to start with (${s.screen})`); else {
        const { colours: c, tiles } = await taken(p), face = f => [1, 2, 3, 4, 5].flatMap(r => [1, 2, 3, 4, 5].map(k => c[f + r + k])).join('');
        if (seen) { const off = [...'UDFBRL'].map(face).filter(f => !around(seen.find(x => x[12] === f[12]) || '').includes(f)); if (off.length) wrong.push(`read wrong: ${off.map(f => f[12]).join(', ')}`); if (tiles.length < 16) wrong.push(`${tiles.length} long tiles`); }
        else { const have = new Set(tiles.map(t => [...t].sort().join())); if (!answer.every(([id, colour]) => c[id] === colour && [...have].some(t => t.split(',').includes(id)))) wrong.push('the long tiles are not the right ones'); }
        if (note) wrong.push('a good cube, and the page says something about it');
      }
      wrong.push(...p.errors); await p.close();
    } catch (e) { wrong.push(e.message.split('\n')[0]); }
    if (wrong.length) bad++; console.log(`${wrong.length ? 'WRONG' : 'ok'}: ${name}, ${((Date.now() - t0) / 1000).toFixed(0)} s: ${wrong.join('; ') || 'the right cube'}${note ? ` [the page says: ${note}]` : ''}`);
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
