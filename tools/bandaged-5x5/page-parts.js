// Screenshots of the bandaged 5x5 page's step 2, one per picture (its heading, text and drawings), as a reader sees them.
// Used with hand_cube.py to test the guide by eye.
//   NODE_PATH=$(npm root -g) node tools/bandaged-5x5/page-parts.js PAGE.html OUTDIR     (writes OUTDIR/p1.png ... and loop.png)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [page, out] = process.argv.slice(2).map(p => path.resolve(p));
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  await p.goto('file://' + page); await p.waitForTimeout(500);
  const y = await p.evaluate(() => {
    const top = e => e.getBoundingClientRect().top + scrollY;
    const h = [...document.querySelectorAll('h4[id^="step2-p"]')];
    return { s2: top(document.getElementById('step2')), h: h.map(e => [e.id.replace('step2-', ''), top(e)]), end: top(document.getElementById('step3')) };
  });
  const cut = (n, a, z) => p.screenshot({ path: path.join(out, n + '.png'), fullPage: true, clip: { x: 0, y: a - 8, width: 900, height: z - a } });
  await cut('loop', y.s2, y.h[0][1]);
  for (let i = 0; i < y.h.length; i++) await cut(y.h[i][0], y.h[i][1], i + 1 < y.h.length ? y.h[i + 1][1] : y.end);
  await b.close();
})();
