/**
 * A quick look at a live app after a push: opens it at phone size, prints the
 * first screen's text (the version is on it) and the page's errors, and saves
 * a screenshot. It only opens the first screen.
 *
 * Run: NODE_PATH=$(npm root -g) node tools/app-live-look.cjs [ADDRESS] [PICTURE.png]
 * (without an address: the 3x3 app; without a picture: none is saved)
 */
const { chromium } = require('playwright');
const address = process.argv[2] || 'https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/';

(async () => {
  const proxy = process.env.HTTPS_PROXY;
  const browser = await chromium.launch(proxy ? { proxy: { server: proxy } } : {});
  // Behind the session's proxy the browser doesn't know its certificate.
  const page = await browser.newPage({ viewport: { width: 390, height: 664 }, ignoreHTTPSErrors: !!proxy });
  const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  page.on('console', (m) => m.type() === 'error' && errors.push(m.text()));
  await page.goto(address, { waitUntil: 'load' });
  await page.waitForTimeout(3000);
  console.log((await page.innerText('body')).slice(0, 400));
  if (process.argv[3]) await page.screenshot({ path: process.argv[3] });
  console.log('errors:', errors);
  await browser.close();
  process.exit(errors.length ? 1 : 0);
})();
