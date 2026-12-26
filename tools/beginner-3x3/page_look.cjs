// A picture of the guide on a phone, from the first paragraph that has these words on; and of the cheat sheet on a computer.
//     NODE_PATH=$(npm root -g) node tools/beginner-3x3/page_look.cjs OUTDIR "In the middle layer, at the back"
// Writes OUTDIR/page-1.png, page-2.png (one screen further) and sheet.png.
const { chromium, devices } = require('playwright'), path = require('path'), guide = 'file://' + path.join(__dirname, '../../guides/beginner-3x3/');
(async () => {
  const [out, words] = process.argv.slice(2), b = await chromium.launch(), p = await (await b.newContext({ ...devices['iPhone 13'] })).newPage();
  await p.goto(guide + 'index.html');
  if (!await p.evaluate(w => { const e = [...document.querySelectorAll('main p')].find(e => e.textContent.includes(w)); if (e) e.scrollIntoView(); return !!e; }, words)) { console.log('these words are not on the page'); process.exit(1); }
  await p.waitForTimeout(300); await p.screenshot({ path: out + '/page-1.png' });
  await p.evaluate(() => scrollBy(0, innerHeight * .85)); await p.waitForTimeout(300); await p.screenshot({ path: out + '/page-2.png' });
  const q = await b.newPage({ viewport: { width: 1000, height: 900 } }); await q.goto(guide + 'cheat-sheet.html'); await q.screenshot({ path: out + '/sheet.png' });
  await b.close();
})();
