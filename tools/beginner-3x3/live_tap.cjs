// After a push: taps one of the guide's links into the app (#219) on the live site, on a phone, and says which page of the app opens.
//   NODE_PATH=$(npm root -g) node tools/beginner-3x3/live_tap.cjs [N]      N: which link, from 0 (without it: 8). All links, before a push: app_links.cjs
const { chromium } = require('playwright'), n = +(process.argv[2] || 8);
(async () => {
  const b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 390, height: 664 }, hasTouch: true, isMobile: true })).newPage();
  await p.goto('https://boaznahum.github.io/cubes-solutions/guides/beginner-3x3/');
  const link = p.locator('.inapp a').nth(n); console.log(await link.innerText(), await link.getAttribute('href')); await link.tap();
  await p.waitForFunction(() => location.href.includes('/apps/') && document.getElementById('guide') && !document.getElementById('guide').hidden, null, { timeout: 30000 }); await p.waitForTimeout(1500);
  console.log((await p.innerText('#guide')).replace(/\s+/g, ' ').slice(0, 160)); await b.close();
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
