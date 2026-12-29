// Screenshot of the logo preview page: node tools/logo/shot.cjs sheet.html out.png
const { chromium } = require('playwright');
(async () => {
  const [, , html, png] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 800, height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + require('path').resolve(html));
  await p.waitForTimeout(800);
  await p.screenshot({ path: png, fullPage: true });
  await b.close();
})();
