// Pictures of every page of Step 2, to look at: the ready cubes 2 and 3 (three corners go round, once and twice), 4 (two swapped side by side), 5 (two across).   NODE_PATH=$(npm root -g) node test/look_step2.cjs OUTDIR beginner|advanced [he] [CUBE]
const { devices } = require('playwright'), path = require('path'), { open, ready, next } = require('./site.cjs'), [out, way, ...more] = process.argv.slice(2), he = more.includes('he'), only = more.find(x => /^\d$/.test(x));
(async () => {
  const site = await open(''); let count = 0;
  const pages = await Promise.all([2, 3, 4, 5].filter(n => !only || n === +only).map(async n => {
    const p = await site.page('', { ...devices['iPhone 13'], deviceScaleFactor: 1 }), text = id => p.evaluate(i => document.getElementById(i).textContent.trim(), id); if (he) await p.click('#lang');
    await ready(p, n); await p.click('#sound'); await p.click('[data-pace=normal]'); await p.click(`[data-way=${way}]`);
    for (let i = 0, k = 0; i < 90; i++) {
      const where = await text('where'), step = +(/\d/.exec(where) || [0])[0]; if (step > 2) break;
      if (step === 2) { await p.waitForTimeout(1800); await p.screenshot({ path: path.join(out, `${way}-${n}-${String(++k).padStart(2, '0')}.png`) }); count++; }
      await next(p);
    }
    return p;
  }));
  const errors = pages.flatMap(p => p.errors); console.log(`${count} pictures; ${errors.length ? 'ERRORS ' + errors.join('; ') : 'no errors'}`); await site.close(); process.exit(errors.length ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(1); });
