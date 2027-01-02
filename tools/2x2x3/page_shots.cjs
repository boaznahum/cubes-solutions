// The QA's look at a whole guide page: a full picture on a phone (390) and a computer (1100), each light and dark.
// It also prints the height, the scroll width (more than 390 or 1100: the page is too wide) and every file that is missing.
//     python3 -m http.server 8765 &                 (in the top folder of the repository; stop it afterwards)
//     NODE_PATH=$(npm root -g) node tools/2x2x3/page_shots.cjs http://localhost:8765/guides/2x2x3/index.html OUT
// makes OUT-phone-light.png, OUT-phone-dark.png, OUT-pc-light.png, OUT-pc-dark.png. OUT: in the scratch folder.
const { chromium } = require('playwright');
const [, , url, out] = process.argv;
(async () => {
  const b = await chromium.launch();
  await Promise.all([['phone', 390, 'light'], ['phone', 390, 'dark'], ['pc', 1100, 'light'], ['pc', 1100, 'dark']].map(async ([n, width, colorScheme]) => {
    const p = await (await b.newContext({ viewport: { width, height: 900 }, colorScheme })).newPage();
    const bad = new Set();
    p.on('requestfailed', r => bad.add(r.url()));
    p.on('response', r => { if (r.status() >= 400) bad.add(r.status() + ' ' + r.url()); });
    await p.goto(url);
    await p.evaluate(() => { document.querySelectorAll('img').forEach(i => i.loading = 'eager'); document.querySelectorAll('details').forEach(d => d.open = true); });
    await p.waitForTimeout(1500);
    const [h, w] = await p.evaluate(() => [document.documentElement.scrollHeight, document.documentElement.scrollWidth]);
    console.log(n, colorScheme, 'height', h, 'scroll width', w, 'missing:', [...bad].join(' ') || 'nothing');
    await p.screenshot({ path: `${out}-${n}-${colorScheme}.png`, fullPage: true });
  }));
  await b.close();
})();
