// Which rows of moves in the app have an arrow before them, and which are spread over several pages (#265, #259)? All ready cubes, both ways. It only counts, it judges nothing.
//   node tools/bandaged-5x5/app_arrows.mjs          for each step: how many rows, on one page or many, with which kinds of arrows
//   node tools/bandaged-5x5/app_arrows.mjs none     every row without an arrow, with its words and a ready cube that has it
//   node tools/bandaged-5x5/app_arrows.mjs turns    the pages "Turn y ...": the outlines on the page, and those that go along with each turn (#75)
import fs from 'node:fs';
import { readLater, readPage } from '../../apps/bandaged-5x5-step2/src/page.js';
import { script, starts } from '../../apps/bandaged-5x5-step2/src/guide.js';
import { ready } from '../../apps/bandaged-5x5-step2/src/bank.js';
const read = f => fs.readFileSync(new URL('../../guides/bandaged-5x5/' + f, import.meta.url), 'utf8'), { cases } = readPage(read('index.html')), later = readLater(read('index.html'), JSON.parse(read('algs.json')), read('../beginner-3x3/index.html'));
const bank = JSON.parse(fs.readFileSync(new URL('../../apps/bandaged-5x5-step2/cubes.json', import.meta.url)));
const mode = process.argv[2], T = {}, count = (k, eg) => { (T[k] ??= [0, eg])[0]++; }, colours = l => (l ? l.map(m => m.colour).sort().join() : '-');
for (const [n, c] of bank.entries()) for (const way of ['learn', 'quick']) {
  const pages = script(ready(c), cases, way, 'bank', later);
  for (const [i, s] of pages.entries()) {
    const step = `step ${s.place?.number ? '2, case ' + s.place.number : s.place?.part ?? s.part ?? '?'} ${typeof s.pale === 'string' ? s.pale : ''}`, eg = `c${n + 1}, page ${i}: ${s.title}`;
    if (mode === 'turns') { if (/^Turn y/.test(s.title)) count([way, step, s.title, 'page ' + colours(s.marks), ...(s.acts || []).filter(a => a.move).map(a => `${a.move} ${colours(a.along)}`)].join(' | '), eg); continue; }
    if (!s.sequence || s.at > 0) continue;
    let j = i + 1; while (j < pages.length && pages[j].sequence && pages[j].at > 0) j++;
    const kinds = [...new Set([pages[i - 1], s].flatMap(p => (p?.acts || []).flatMap(a => a.arrows || [])).map(a => a[0]))].sort().join('+') || 'NONE';      // also those of the page before
    if (mode !== 'none') count([way, step, j - i > 1 ? 'many pages' : 'one page', kinds].join(' | '), eg);
    else if (kinds === 'NONE') count([way, step, s.title, (s.acts || []).map(a => a.say || a).filter(t => typeof t === 'string').join(' ').slice(0, 90)].join(' | '), eg);
  }
}
for (const k of Object.keys(T).sort()) console.log(`${T[k][0]}x ${k}   (${T[k][1]})`);
