// Pictures of the buttons, side by side: the first screen, a row of moves while it is played (>>), and "My cubes" with the question of the trash. Then the same on a small phone, in Hebrew.
//   NODE_PATH=$(npm root -g) node test/buttons.cjs OUT.png
const { devices, chromium } = require('playwright'), { open, ready, next } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open(''), shots = [];
  for (const [look, he] of [[devices['iPhone 13'], false], [{ ...devices['iPhone SE'], viewport: { width: 320, height: 568 }, deviceScaleFactor: 3 }, true]]) {
    const p = await site.page('', look), shot = async () => shots.push((await p.screenshot()).toString('base64')); if (he) { await p.click('.crumb .lang'); await p.waitForTimeout(300); } await shot();
    await ready(p, 5); while (!(await p.evaluate(() => document.querySelectorAll('#title.big span').length > 2))) await next(p); await p.waitForFunction(() => !document.getElementById('fast').disabled); await shot();
    await p.click('#restart'); await ready(p, 1); await p.click('#restart'); await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); await p.locator('#mineList .own').nth(1).locator('.link').last().click(); await shot(); if (p.errors.length) console.log(p.errors);
  }
  const b = await chromium.launch(), q = await b.newPage({ viewport: { width: 1800, height: 700 } }); await q.setContent(`<body style="margin:0;display:flex;gap:6px;background:#888;width:max-content">${shots.map(s => `<img style="height:640px" src="data:image/png;base64,${s}">`).join('')}`); await q.waitForTimeout(300); await q.locator('body').screenshot({ path: out }); await b.close(); await site.close(); process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
