/* The QA's look at the app of this checkout: a ready cube's first step and the "Moves" page (#257), English at 390 px
   and Hebrew at 320 px. Writes a1.png, a2.png (English), b1.png, b2.png (Hebrew) into OUTDIR.
   NODE_PATH=$(npm root -g) node tools/beginner-3x3/moves_look.cjs OUTDIR */
const path = require('path'), own = require('../../apps/beginner-3x3/test/site.cjs'), out = process.argv[2];
(async () => {
  const s = await own.open('');
  for (const [n, w, h, he] of [['a', 390, 700, false], ['b', 320, 568, true]]) {
    const p = await s.page('', { viewport: { width: w, height: h }, hasTouch: true, isMobile: true });
    if (he) await p.click('#lang');
    await own.ready(p, 5); await p.waitForTimeout(1500);
    await p.screenshot({ path: path.join(out, n + '1.png') });
    await p.click('#movesBtn'); await p.waitForTimeout(700);
    await p.screenshot({ path: path.join(out, n + '2.png') });
  }
  await s.close();
})();
