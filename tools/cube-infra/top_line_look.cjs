// The top line of the guiding ("I'm lost", "Start again", "Home") in every app, WIDTH=320 or another width, English and Hebrew, one below the other in one picture; is a button off the screen or on a second line? And is the line of "Start again" cut off? (#229)
//   NODE_PATH=$(npm root -g) node tools/cube-infra/top_line_look.cjs OUT.png [APP ...]
const width = +process.env.WIDTH || 320, [out, ...some] = process.argv.slice(2), apps = some.length ? some : ['2x2', 'beginner-3x3', 'skewb', 'bandaged-5x5-step2'];
(async () => {
  let bad = 0; const parts = await Promise.all(apps.map(async app => {
    const site = await require(`../../apps/${app}/test/site.cjs`).open(), p = await site.page('', { viewport: { width, height: 568 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }), l = [];
    await p.click('#choose'); await p.locator('#list button').nth(app.startsWith('bandaged') ? 16 : 5).click(); await p.waitForSelector('#guide:not([hidden])');
    for (const he of [false, true]) {
      if (he) await p.click('#lang2'); await p.click('#again'); await p.waitForTimeout(500);
      const is = await p.evaluate(() => { const b = [...document.querySelectorAll('#tools button')], r = b.map(e => e.getBoundingClientRect()), w = document.getElementById('where'); return { words: b.map(e => e.textContent), where: w.textContent, wrong: r.some(q => q.left < 0 || q.right > innerWidth || Math.abs(q.top - r[0].top) > 2) || document.documentElement.scrollWidth > innerWidth, cut: w.scrollWidth > w.clientWidth }; });
      if (is.wrong) bad++; console.log(`${is.wrong ? 'WRONG' : 'ok'}: ${app}: ${is.words.join(' | ')} | ${is.where}${is.cut ? ' (this line is cut off)' : ''}`); l.push((await p.screenshot({ clip: { x: 0, y: 0, width, height: 110 } })).toString('base64'));
    }
    if (p.errors.length) { bad++; console.log('WRONG', app, p.errors); } await site.close(); return l;
  }));
  const { chromium } = require('playwright'), b = await chromium.launch(), q = await b.newPage({ viewport: { width: 680, height: 130 * apps.length }, deviceScaleFactor: 2 });
  await q.setContent(`<body style="margin:8px;background:#888">${parts.flat().map(i => `<img style="width:320px;margin:4px" src="data:image/png;base64,${i}">`).join('')}`); await q.waitForTimeout(300); await q.screenshot({ path: out }); await b.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
