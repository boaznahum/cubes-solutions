// The whole guide page as pictures, to look at after all its pictures were drawn anew: phone and computer, light and dark.
//     NODE_PATH=$(npm root -g) node tools/beginner-3x3/page_whole.cjs OUTDIR
// Writes OUTDIR/page-phone-light.jpg, page-phone-dark.jpg, page-desktop-light.jpg, page-desktop-dark.jpg, and names every picture that doesn't load.
const { chromium } = require('playwright'), path = require('path'), page = 'file://' + path.join(__dirname, '../../guides/beginner-3x3/index.html');
(async () => {
  const b = await chromium.launch();
  await Promise.all([['phone', 390, 1.5], ['desktop', 1000, 1]].flatMap(([name, width, deviceScaleFactor]) => ['light', 'dark'].map(async colorScheme => {
    const p = await b.newPage({ viewport: { width, height: 900 }, deviceScaleFactor, colorScheme });
    await p.goto(page);
    const bad = await p.evaluate(async () => { const all = [...document.images]; for (const i of all) i.loading = 'eager';
      await Promise.all(all.map(i => i.decode().catch(() => {}))); return all.filter(i => !i.naturalWidth).map(i => i.src); });
    if (bad.length) console.log(name, colorScheme, 'not loaded:', bad);
    await p.screenshot({ path: path.join(process.argv[2], `page-${name}-${colorScheme}.jpg`), type: 'jpeg', quality: 80, fullPage: true });
  })));
  await b.close();
})();
