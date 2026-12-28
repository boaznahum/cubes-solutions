// Small phones: every page of some ready cubes, both ways and both languages. Is a line of text below the edge, under the buttons or cut off, and does anything lie over the buttons?   NODE_PATH=$(npm root -g) node test/lines_cut.cjs [live] [picture folder]
// A long title may go into the empty margin ("White-green-orange corner" on 320 px), as long as all of it is on the screen. The link to the guide (#more) lies below the screen on purpose. The words that the voice says (#subtitle) roll by themselves (issue 95): only their box is checked. Exit 1: something is wrong.
const { devices } = require('playwright'), { open, ready, next } = require('./site.cjs'), args = process.argv.slice(2), live = args.includes('live') ? 'live' : undefined, folder = args.find(a => a !== 'live');
const CUBES = [0, 5], SIZES = [[390, 664], [320, 568]];
/** What is wrong on the page that is shown now. */
const wrong = () => {
  const $ = id => document.getElementById(id), out = [], bar = $('bar').getBoundingClientRect();
  if (scrollY) out.push(`the page is scrolled by ${scrollY}`);
  for (const id of ['where', 'title', 'part', 'rolled', 'cube']) {
    const e = $(id), r = e.getBoundingClientRect(); if (!r.height || (id !== 'cube' && !e.textContent.trim())) continue;
    if (r.bottom > innerHeight + 1) out.push(`${id} below the edge: "${e.textContent.trim().slice(0, 60)}"`); else if (r.bottom > bar.top + 1) out.push(`${id} under the buttons`);
    if (['where', 'title', 'part'].includes(id) && (id === 'title' ? r.left + e.scrollWidth > innerWidth : e.scrollWidth > e.clientWidth + 1)) out.push(`${id} cut off: "${e.textContent.trim().slice(0, 80)}"`);
  }
  for (const b of $('bar').querySelectorAll('button')) {
    const r = b.getBoundingClientRect(); if (!r.width) continue; if (r.bottom > innerHeight + 1) out.push(`button ${b.id} below the edge`);
    for (const y of [r.top + 3, (r.top + r.bottom) / 2, r.bottom - 3]) { const at = document.elementFromPoint((r.left + r.right) / 2, y); if (!at || !b.contains(at)) out.push(`button ${b.id} covered by ${at && (at.id || at.tagName)}`); }
    for (let e = b; e && e !== document.body; e = e.parentElement) if (+getComputedStyle(e).opacity < 1) out.push(`${b.id} faded`);
  }
  for (const e of $('guide').querySelectorAll('*')) for (const w of ['::before', '::after']) { const s = getComputedStyle(e, w); if (s.content !== 'none' && /gradient/.test(s.backgroundImage)) out.push(`a soft edge on ${e.id || e.tagName}`); }
  return [...new Set(out)];
};
(async () => {
  const site = await open(live), found = {}; let pages = 0, errors = 0;
  const jobs = SIZES.flatMap(([width, height]) => ['en', 'he'].flatMap(lang => ['beginner', 'advanced'].map(way => async () => {
    for (const nr of CUBES) {
      const p = await site.page('', { ...devices['iPhone 13'], viewport: { width, height }, deviceScaleFactor: 1 }); if (lang === 'he') { await p.click('#lang'); await p.waitForTimeout(300); }
      await ready(p, nr); await p.locator(`[data-way=${way}]`).click(); await p.waitForTimeout(200);
      for (let k = 0; k < 400; k++) {
        pages++; for (const w of await p.evaluate(wrong)) { const key = `${width} x ${height} ${lang} ${way}: ${w}`; if (!found[key]) { found[key] = 0; if (folder) await p.screenshot({ path: `${folder}/${width}-${lang}-${way}-${Object.keys(found).length}.png` }); } found[key]++; }
        try { await Promise.race([next(p), new Promise((_, no) => setTimeout(() => no(new Error('stop')), 20000))]); } catch { break; }
        if (await p.locator('#guide').isHidden()) break; if (await p.evaluate(() => document.getElementById('next').hidden)) break;
      }
      errors += p.errors.length; console.error(`${width} ${lang} ${way}, cube ${nr}: done, ${pages} pages so far`); await p.context().close();
    }
  })));
  const run = async () => { while (jobs.length) await jobs.shift()(); }; await Promise.all([run(), run(), run(), run()]); await site.close();
  console.log(`${pages} pages looked at, ${errors} errors of the page`); for (const [k, n] of Object.entries(found)) console.log(`WRONG  ${k} (${n} pages)`); if (!Object.keys(found).length) console.log('nothing cut, covered or below the edge');
  process.exit(Object.keys(found).length || errors ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
