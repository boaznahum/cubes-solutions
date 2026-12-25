// The page on the site, after a push: a cube, Next four times, three reloads: is it the same cube at the same step?   NODE_PATH=$(npm root -g) node test/live.cjs [URL]
const { chromium, devices } = require('playwright'), url = process.argv[2] || 'https://boaznahum.github.io/cubes-solutions/apps/bandaged-5x5-step2/', proxy = process.env.HTTPS_PROXY;
(async () => {
  const b = await chromium.launch(proxy && url.startsWith('https') ? { proxy: { server: proxy } } : {}), p = await (await b.newContext(devices['iPhone 13'])).newPage(), errors = []; let bad = 0; p.on('pageerror', e => errors.push(e.message));
  const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; }, look = async () => [(await p.evaluate(() => JSON.parse(localStorage.getItem('bandaged-step2')).at)), await p.textContent('#title'), p.url().split('#')[1]].join(' | ');
  await p.goto(url); await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(3).click(); await p.waitForSelector('#guide:not([hidden])');
  for (let k = 0; k < 4; k++) { for (let i = 0; i < 300 && await p.locator('#next').isDisabled(); i++) { await p.evaluate(() => { const e = document.getElementById('pause'); if (e.textContent === 'Pause') e.click(); }); await p.waitForTimeout(20); } await p.click('#next'); await p.waitForTimeout(50); }
  const was = await look(); console.log('before:', was.slice(0, 90));
  for (let k = 1; k < 4; k++) { await p.reload(); await p.waitForSelector('#guide:not([hidden])', { timeout: 10000 }).catch(() => {}); await p.waitForTimeout(300); ok(await p.locator('#guide').isVisible() && await look() === was && await p.locator('#next').isEnabled(), `reload ${k}: the same cube, the same step, waiting for Next`); }
  ok(!errors.length, `no error ${errors}`); await b.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(1); });
