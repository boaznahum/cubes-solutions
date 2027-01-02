// The small signs (#266, #276; src/signs.js) in all ready cubes, both ways: they say what the cube of the page shows, and each goes with its own piece through every turn.   node test/signs.mjs
import fs from 'node:fs';
import { ready } from '../src/bank.js';
import { moved, pieceOf } from '../src/cube.js';
import { script } from '../src/guide.js';
import { readLater, readPage } from '../src/page.js';
import { standing } from '../src/signs.js';
const read = f => fs.readFileSync(new URL('../../../guides/' + f, import.meta.url), 'utf8'), page = read('bandaged-5x5/index.html'), { cases } = readPage(page), later = readLater(page, JSON.parse(read('bandaged-5x5/algs.json')), read('beginner-3x3/index.html'));
const bad = {}, wrong = (t, eg) => { (bad[t] ??= [0, eg])[0]++; }, count = {}, told = {}; let pages = 0;
const centre = (c, id) => c.colours[id[0] + '33'], home = (c, id) => pieceOf(id).every(x => c.colours[x] === centre(c, x));
for (const cube of JSON.parse(fs.readFileSync(new URL('../cubes.json', import.meta.url)))) for (const way of ['learn', 'quick']) {
  const steps = script(ready(cube), cases, way, 'bank', later); let explained = 0;
  steps.forEach((s, i) => {
    const part = s.place?.part, stage = s.place?.stage, where = `step ${part}${stage ? ' ' + stage : ''}`, eg = `${cube.name}, ${way}, ${i}: ${s.title}`; if (s.acts.some(a => a.signs)) { explained++; if (!standing(steps, i, 0).length) wrong('the signs are explained where there are none', eg); }
    for (let n = 0; n <= s.turn.length; n++) {
      const c = s.cube.copy().turn(s.turn.slice(0, n).join(' ')), l = standing(steps, i, n); pages++; if (!l.length) continue; if (!explained) wrong('signs that nobody has explained yet', eg);
      const starts = !s.more && !n, ends = n === s.turn.length && !steps[i + 1]?.more;
      for (const { ids, kind } of l) { count[`${where} ${kind}`] = (count[`${where} ${kind}`] || 0) + 1;
        if (!starts && !ends) { const was = standing(steps, n ? i : i - 1, n ? n - 1 : steps[i - 1].turn.length), move = n ? s.turn[n - 1] : null, old = was.find(x => x.ids.map(id => (move ? moved(id, move) : id)).join() === ids.join()); if (!old || old.kind !== kind) wrong(`${where}: a sign that doesn't go with its piece`, eg); continue; }
        if (kind === 'safe' && !(stage === 'places' || stage === 'twist')) wrong(`${where}: a lock here`, eg); if (kind === 'safe') { if (!ids.every(id => c.colours[id] === centre(c, id) || stage === 'places' && pieceOf(id).length === 3)) wrong(`${where}: a lock on a piece that isn't finished`, eg); continue; }
        const all = part === 3 ? c.colours[ids[0]] === centre(c, ids[0]) && ids.every(id => c.colours[id] === c.colours[ids[0]]) : stage === 'up' || stage === 'twist' ? c.colours[ids[0]] === centre(c, ids[0]) : stage === 'places' ? pieceOf(ids[0]).map(x => c.colours[x]).sort().join() === pieceOf(ids[0]).map(x => centre(c, x)).sort().join() : home(c, ids[0]);
        if (all !== (kind === 'yes')) wrong(`${where}: ${kind}, and it isn't so`, `${eg} ${ids}`);
      }
    }
  });
  if (explained > 1) wrong('explained more than once', cube.name);
}
console.log(`${pages} pictures: ${Object.entries(count).map(([k, n]) => `${k} ${n}`).join(', ')}`); for (const [t, [n, eg]] of Object.entries(bad)) console.log(`WRONG ${n} times: ${t} (${eg})`);
if (!Object.keys(bad).length) console.log('ok'); process.exit(Object.keys(bad).length || !pages ? 1 : 0);
