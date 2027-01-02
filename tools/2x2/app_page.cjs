// The picture of the cube on one page of the app, when a sentence has come.   NODE_PATH=$(npm root -g) node tools/2x2/app_page.cjs '#learn=moves.letters' 'F is' OUT.png      (the address, how the sentence begins)
const { open } = require('../../apps/2x2/test/site.cjs'), { devices } = require('playwright'), [, , hash, says, out] = process.argv;
(async () => {
  const s = await open(''), p = await s.page('', { ...devices['iPhone 13'], deviceScaleFactor: 2 }); await p.evaluate(h => { location.hash = h; }, hash); await p.waitForSelector('#guide:not([hidden])');
  await p.waitForFunction(t => document.getElementById('subtitle').textContent.startsWith(t), says, { timeout: 40000 }); await p.waitForTimeout(1500); await p.locator('#cubebox').screenshot({ path: out }); console.log(p.errors.join() || 'ok'); await s.close();
})();
