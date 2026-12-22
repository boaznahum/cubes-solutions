// A page as one tall screenshot, to look at a preview.  NODE_PATH=$(npm root -g) node tools/bandaged-5x5/page-shot.js PAGE.html OUT.png [width] [scale]
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [page, out, w = 900, s = 1] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: +w, height: 300 }, deviceScaleFactor: +s });
  await p.goto('file://' + path.resolve(page)); await p.waitForTimeout(500);
  await p.screenshot({ path: path.resolve(out), fullPage: true }); await b.close();
})();
