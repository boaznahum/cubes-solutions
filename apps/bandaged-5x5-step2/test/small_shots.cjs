// The smallest phone: pictures of the page with the colours' line under the cube ("Pink: the piece. Cyan: where it goes."), and is that line above the buttons, in both languages?
//   NODE_PATH=$(npm root -g) node test/small_shots.cjs OUTDIR
const { open } = require('./site.cjs'), path = require('path'), out = process.argv[2] || '.';
(async () => {
  const s = await open(''); let bad = 0;
  await Promise.all([false, true].map(async he => {
    const p = await s.page('', { viewport: { width: 320, height: 568 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 }); if (he) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
    await p.evaluate(() => { location.hash = '#ready=c23&step=1.corners.2'; }); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(2000); await p.screenshot({ path: path.join(out, `small-${he ? 'he' : 'en'}.png`) });
    const r = await p.evaluate(() => { const b = document.getElementById('bar').getBoundingClientRect().top; return [...document.querySelectorAll('#lines li')].map(e => [e.textContent, Math.round(e.getBoundingClientRect().bottom), Math.round(b), e.scrollWidth > e.clientWidth + 1]); });
    for (const [t, bottom, bar, wide] of r.slice(0, 1)) { const ok = bottom <= bar && !wide; if (!ok) bad++; console.log(`${ok ? 'ok' : 'WRONG'}: ${he ? 'Hebrew' : 'English'}: "${t}" ends at ${bottom}, the buttons begin at ${bar}`); }
  })); await s.close(); process.exit(bad ? 1 : 0);
})();
