// Single figures of a guide page as the reader sees them on a phone, picture and caption together: to check a new picture before it is approved.
//
//     NODE_PATH=$(npm root -g) node tools/figure-shots.js guides/bandaged-5x5/index.html OUTDIR goal5c2 goal6
//
// PAGE: any checkout. The names: files in img/ without ".svg". Writes OUTDIR/NAME.png, 390 px wide screen.
const { chromium } = require('playwright'), path = require('path');
const [page, out, ...names] = process.argv.slice(2);
if (!names.length) { console.error('node tools/figure-shots.js PAGE OUTDIR NAME ...'); process.exit(2); }
(async () => {
  const browser = await chromium.launch(), p = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto('file://' + path.resolve(page));
  for (const n of names) {
    const figure = p.locator('figure', { has: p.locator(`img[src*="/${n}.svg"]`) }).first();
    if (!await figure.count()) { console.log(`${n}: not on this page`); process.exitCode = 1; continue; }
    await figure.scrollIntoViewIfNeeded();
    await figure.locator('img').first().evaluate(i => i.decode());
    await figure.screenshot({ path: path.join(out, n + '.png') });
    console.log(path.join(out, n + '.png'));
  }
  await browser.close();
})();
