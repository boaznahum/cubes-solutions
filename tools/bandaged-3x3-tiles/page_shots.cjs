// The whole page as pictures, cut in pieces to look at: node tools/bandaged-3x3-tiles/page_shots.cjs OUTDIR  -> phone-1.png ..., dark-1.png ..., computer-1.png ...
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const dir = path.resolve(process.argv[2]), b = await chromium.launch();
  await Promise.all([['phone', 390, 'light'], ['dark', 320, 'dark'], ['computer', 1280, 'light']].map(async ([name, w, colorScheme]) => {
    const p = await b.newPage({ viewport: { width: w, height: 900 }, colorScheme });
    await p.goto('file://' + path.resolve(__dirname, '../../guides/bandaged-3x3-tiles/index.html')); await p.waitForLoadState('load');
    const [h, wide] = await p.evaluate(() => [document.documentElement.scrollHeight, document.documentElement.scrollWidth]);
    console.log(`${name}: ${(h / 844).toFixed(0)} screens of a phone high` + (wide > w ? `, TOO WIDE: ${wide} > ${w}` : ''));
    const step = w > 500 ? 2600 : 7000, cols = 1;
    for (let y = 0, k = 1; y < h && k <= (w > 500 ? 12 : 8); y += step, k++) await p.screenshot({ path: `${dir}/${name}-${k}.png`, fullPage: true, clip: { x: w > 500 ? 220 : 0, y, width: w > 500 ? 840 : w, height: Math.min(step, h - y) } });
  }));
  await b.close();
})();
