// Pictures of the page while it reads the photos, analyzes the cube, and of "Save" (issues 51, 62, 66).   NODE_PATH=$(npm root -g) node test/look_check.cjs DIR/black/0 OUTDIR [he]
const path = require('path'), { devices } = require('playwright'), { open } = require('./site.cjs'), [dir, out, he] = process.argv.slice(2);
(async () => {
  const site = await open(), p = await site.page('', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }), shot = n => p.screenshot({ path: path.join(out, `check-${he || 'en'}-${n}.png`) }); if (he) await p.click('#lang');
  const said = t => p.waitForFunction(t => new RegExp(t).test(document.getElementById('problem').textContent), t, { timeout: 60000, polling: 20 });
  await p.setInputFiles('#files', [1, 2, 3, 4, 5, 6].map(n => path.join(dir, n + '.jpg'))); await said(he ? '4 מתוך' : '4 of'); await shot('reading'); await said(he ? 'בודקים' : 'Analyzing'); await shot('sand');
  await p.waitForSelector('#check:not([hidden])'); await p.waitForTimeout(300); await p.screenshot({ path: path.join(out, `check-${he || 'en'}-page.png`), fullPage: true }); await p.click('#save'); await shot('name'); await p.click('.naming .go'); await p.waitForTimeout(200); await shot('saved'); console.log(p.errors.join() || 'pictures are there'); await site.close();
})();
