// Pictures of the Tutorial and of the buttons beside the cube:   NODE_PATH=$(npm root -g) node test/tutorial_look.cjs OUTDIR
const { open } = require('./site.cjs'), { devices } = require('playwright'), path = require('path'), dir = process.argv[2];
const PHONES = [['390', 390, 664, 'en'], ['320', 320, 568, 'he'], ['side', 740, 340, 'en']], iphone = devices['iPhone 13'];
(async () => {
  const site = await open(''); await Promise.all(PHONES.map(async ([name, width, height, lang]) => {
    const p = await site.page('', { ...iphone, viewport: { width, height }, deviceScaleFactor: 1 }), shot = async k => { await p.waitForTimeout(1100); await p.screenshot({ path: path.join(dir, `${name}-${k}.png`) }); }; if (lang === 'he') await p.click('#lang');
    const at = async hash => { await p.evaluate(h => { location.hash = h; }, hash); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(700); await p.click('#pause'); };
    await shot('0'); await p.click('#learn'); await shot('1'); let k = 2; for (const h of ['learn=puzzle.place', 'learn=moves', 'learn=moves.row', 'learn=steps.3', 'learn=broken.first', 'ready=c06&step=2', 'ready=c07&step=6']) { await at(h); await shot(k++); }
    await p.locator('#beside button').last().click(); await shot(k++); if (p.errors.length) console.log(name, p.errors);
  })); await site.close();
})();
