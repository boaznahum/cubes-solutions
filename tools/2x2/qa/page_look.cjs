/* Pictures of the page (Step 2 on a computer and a phone, Advanced) and of both cheat sheets, to look at before a yes.
   Also says what is too wide, which picture is missing and which link in the page goes nowhere.
   Run, with a checkout of the commit in DIR:  NODE_PATH=$(npm root -g) node tools/2x2/qa/page_look.cjs DIR OUTDIR */
const { chromium } = require('playwright'), path = require('path');
const [dir, out] = process.argv.slice(2).map(p => path.resolve(p));
const JOBS = [['page', 'index.html', 820], ['phone', 'index.html', 390], ['sheet', 'cheat-sheet.html', 820], ['bw', 'cheat-sheet-bw.html', 820]];
(async () => {
  const browser = await chromium.launch();
  await Promise.all(JOBS.map(async ([name, file, width]) => {
    const p = await browser.newPage({ viewport: { width, height: 1100 } });
    await p.goto(`file://${dir}/guides/2x2/${file}`);
    await p.evaluate(() => document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; }));
    await p.waitForTimeout(1500);
    console.log(name, width, JSON.stringify(await p.evaluate(() => ({
      wide: document.documentElement.scrollWidth,
      missing: [...document.images].filter(i => !i.naturalWidth).map(i => i.src),
      dead: [...document.querySelectorAll('a[href^="#"]')].map(a => a.hash.slice(1)).filter(h => h && !document.getElementById(h)),
    }))));
    const shot = (n, clip) => p.screenshot({ path: `${out}/${n}.png`, fullPage: true, ...(clip && { clip }) });
    if (file !== 'index.html') return shot(name);
    const [a, b, c, d] = await p.evaluate(() => ['in-place', 'orient', 'advanced', 'sources'].map(i => document.getElementById(i).getBoundingClientRect().top + scrollY));
    const part = (n, y, end) => shot(n, { x: 0, y, width, height: end - y });
    await part(name + '1', a, (a + b) / 2);
    await part(name + '2', (a + b) / 2, b);
    await part(name + '-advanced', c, d);
  }));
  await browser.close();
})();
