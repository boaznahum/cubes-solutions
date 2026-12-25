// The button straight to the next of the six steps (Boaz, issue 29): from anywhere in a step, at once, to the start of the next one, in both ways; at last to the solved cube. It is beside Next, only a symbol.
//   NODE_PATH=$(npm root -g) node test/skip.cjs [OUTDIR]      OUTDIR: for pictures
const path = require('path'), { devices } = require('playwright'), { open, ready, next } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open(); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  await Promise.all([['beginner', '', devices['iPhone 13']], ['advanced', '?hebrew', devices['iPhone 13']], ['beginner', '?android', { ...devices['Pixel 7'], viewport: { width: 360, height: 700 } }], ['beginner', '?small', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }], ['beginner', '?wide', { viewport: { width: 844, height: 390 } }]].map(async ([way, query, look]) => {
    const p = await site.page(query, look), name = `${way} ${query}`, shot = n => out && p.screenshot({ path: path.join(out, `${way}${query.slice(1)}-${n}.png`) });
    if (query === '?hebrew') { await p.click('#lang'); await p.waitForTimeout(300); }
    await ready(p, 6); if (way === 'advanced') await p.click('[data-way=advanced]');
    const state = () => p.evaluate(() => { const $ = i => document.getElementById(i), n = $($('next').hidden ? 'fast' : 'next').getBoundingClientRect(), s = $('skip').getBoundingClientRect(), bar = [...$('bar').children].filter(b => !b.hidden); return { at: JSON.parse(localStorage.getItem('beginner-3x3')).at, step: +(/\d/.exec($('where').textContent) || [0])[0], part: $('part').textContent, button: !$('skip').disabled, says: $('skip').getAttribute('aria-label'), far: Math.max(n.left - s.right, s.left - n.right) > 24 || Math.abs(n.top - s.top) > 2, small: s.width < 40 || s.height < 40, cut: [...bar, ...document.querySelectorAll('#head button')].some(b => b.scrollWidth > b.clientWidth + 1 || b.getClientRects()[0].height > 70), out: s.left < 0 || s.right > innerWidth || document.documentElement.scrollWidth > innerWidth || $('bar').getBoundingClientRect().bottom > innerHeight + 1 }; });
    const seen = [], first = await state(); let wrong = [];
    for (let k = 0; k < 8; k++) {
      const was = await state(); if (!was.button) break; if (was.far || was.small || was.cut || was.out) wrong.push(`the bar at the bottom: ${JSON.stringify(was)}`);
      await p.click('#skip'); await p.waitForTimeout(120); const now = await state(); seen.push(now.step); if (!/must look like this now|צריכה להיראות עכשיו/.test(now.part)) wrong.push('it does not say how the cube must look'); if (now.step && now.step !== was.step + 1) wrong.push(`from ${was.step} to ${now.step}`);
      if (k === 1) await shot('jump'); if (!now.step) { if (now.button) wrong.push('still on at the solved cube'); await p.waitForTimeout(300); await shot('end'); break; }
      await next(p); await next(p); const on = await state(); if (/must look like this now|צריכה להיראות עכשיו/.test(on.part)) wrong.push('it still says how the cube must look, two screens later'); if (k === 1) await shot('later');
      if (k === 2) { await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(300); if ((await state()).at !== on.at) wrong.push('a reload loses the place'); }
    }
    ok(first.button && seen.join() === '1,2,3,4,5,6,0' && !wrong.length && !p.errors.length, `${name}: steps ${seen.join(', ')} ${[...new Set(wrong)].join('; ')} ${p.errors}`);
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
