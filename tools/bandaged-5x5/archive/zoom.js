const { chromium, devices } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const c = await b.newContext({...devices['iPhone 13']});
  const p = await c.newPage();
  for (const f of ['index.html','cheat-sheet.html']) {
    await p.goto('file://guides/bandaged-5x5/' + f);
    await p.waitForTimeout(300);
    await p.tap('main img');
    await p.waitForTimeout(300);
    console.log(f, await p.locator('.zoom-box').count());
  }
  await b.close();
})();
