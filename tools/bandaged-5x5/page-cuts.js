// A preview page cut into readable screenshots, for a test reader.
//   NODE_PATH=$(npm root -g) node tools/bandaged-5x5/page-cuts.js PAGE.html OUTDIR "h1" "#p1" "#second" "#p6"     (cuts before each of these; SCALE=2: sharper;
//   WIDTH=390: phone; DARK=1: dark mode)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [page, out, ...at] = process.argv.slice(2), W = +(process.env.WIDTH || 900);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: 900 }, deviceScaleFactor: +(process.env.SCALE || 1), colorScheme: process.env.DARK ? 'dark' : 'light' });
  await p.goto('file://' + path.resolve(page)); await p.waitForTimeout(400);
  const y = await p.evaluate(a => a.map(s => document.querySelector(s).getBoundingClientRect().top + scrollY).concat(document.documentElement.scrollHeight), at);
  for (let i = 0; i < at.length; i++)
    await p.screenshot({ path: path.resolve(out, `part${i + 1}.png`), fullPage: true, clip: { x: 0, y: Math.max(0, y[i] - 12), width: W, height: y[i + 1] - y[i] } });
  await b.close();
})();
