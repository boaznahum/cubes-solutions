// The logo at the top of a guide's page and cheat sheets: phone and computer widths, light and dark, all in one picture, OUTDIR/tops.png.
// Exits 1 if the logo isn't at the left edge and at or above the title, a page is wider than the screen, a tap on the logo doesn't show it big (or opens the zoom of the pictures), or a tap on another picture doesn't open that.
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/logo/look.cjs OUTDIR 2x2
const {chromium} = require('playwright');
const path = require('path');
const [out, guide] = process.argv.slice(2);
const VIEWS = [['index', 320, 'light'], ['index', 370, 'light'], ['index', 390, 'dark'], ['cheat-sheet', 320, 'light'], ['cheat-sheet-bw', 390, 'light'],
  ['index', 1000, 'light'], ['cheat-sheet-bw', 1000, 'dark']];
(async () => {
  const b = await chromium.launch();
  const cells = await Promise.all(VIEWS.map(async ([file, width, colorScheme]) => {
    const p = await b.newPage({viewport: {width, height: 420}, colorScheme});
    await p.goto('file://' + path.resolve('guides', guide, file + '.html'));
    await p.waitForTimeout(300);
    const shot = (await p.screenshot()).toString('base64');
    const wide = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth);
    const left = await p.evaluate(() => {
      const r = s => document.querySelector(s).getBoundingClientRect(), l = r('.logo'), h = r('h1'), m = document.querySelector('main');
      return Math.abs(l.left - r('main').left - parseFloat(getComputedStyle(m).paddingLeft)) < 1 && l.top < h.top + 10 && l.width <= 30;
    });
    await p.click('.logo');
    const logo = await p.locator('dialog.big-logo').count() === 1 && !await p.locator('.zoom-box').count();
    await p.locator('dialog.big-logo').click();
    await p.locator('dialog.big-logo').waitFor({state: 'detached', timeout: 5000});
    await p.locator('main img:not(.logo)').first().click();
    const other = await p.locator('.zoom-box').count();
    const ok = left && !wide && logo && other === 1;
    if (!ok) process.exitCode = 1;
    console.log(`${ok ? 'ok   ' : 'WRONG'} ${file} ${width} ${colorScheme}: top left ${left}, too wide ${wide}, logo shows big ${logo}, other picture opens ${!!other}`);
    return `<img width="${width}" src="data:image/png;base64,${shot}">`;
  }));
  const q = await b.newPage({viewport: {width: 1750, height: 1300}});
  await q.setContent('<body style="background:red;margin:0;display:flex;flex-wrap:wrap;gap:8px">' + cells.join('') + '</body>');
  await q.waitForTimeout(300);
  await q.screenshot({path: path.join(out, 'tops.png')});
  await b.close();
})();
