// Photographs step 4a (the yellow cross) as the reader sees it: on the page (phone and computer) and on both cheat sheets.
//     NODE_PATH=$(npm root -g) node tools/beginner-3x3/step4a_look.cjs OUTDIR      -> s-phone.png s-pc.png s-sheet.png s-bw.png
const { chromium } = require('playwright'), path = require('path'), { pathToFileURL } = require('url');
const GUIDE = path.join(__dirname, '..', '..', 'guides', 'beginner-3x3'), out = process.argv[2];
const LOOKS = [['index.html', 390, 'phone', ''], ['index.html', 1100, 'pc', ''],
  ['cheat-sheet.html', 1000, 'sheet', 'section:has(img[src*="yellow-one-1"])'], ['cheat-sheet-bw.html', 900, 'bw', 'section:has(img[src*="yellow-line"])']];

(async () => {
  if (!out) throw new Error('see the top of this file');
  const b = await chromium.launch();
  await Promise.all(LOOKS.map(async ([file, width, name, part]) => {
    const p = await b.newPage({ viewport: { width, height: 900 }, deviceScaleFactor: 1.5 });
    await p.goto(pathToFileURL(path.join(GUIDE, file)).href);
    await p.evaluate(() => Promise.all([...document.images].map(i => { i.loading = 'eager'; return i.decode().catch(() => {}); })));
    if (!part) {                // the page: from the heading of 4a to the heading of 4b
      const [y, end] = await p.evaluate(() => ['yellow-cross-4a-yellow-up-on', 'yellow-cross-4b-the-cross-s'].map(id => document.getElementById(id).getBoundingClientRect().top + scrollY));
      await p.screenshot({ path: path.join(out, `s-${name}.png`), fullPage: true, clip: { x: 0, y, width, height: end - y } });
    } else await p.locator(part).first().screenshot({ path: path.join(out, `s-${name}.png`) });
  }));
  await b.close();
})();
