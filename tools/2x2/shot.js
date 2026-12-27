// A guide page at phone width (390 px), in light and in dark, cut into 6 columns that fit on one screen each.
// Prints the page's width and height and how many pictures failed to load.
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/2x2/shot.js OUTDIR [page.html]
const {chromium} = require('playwright');
const path = require('path');
const [out, page = 'guides/2x2/index.html'] = process.argv.slice(2);
const N = 6;
(async () => {
  const b = await chromium.launch();
  await Promise.all(['light', 'dark'].map(async scheme => {
    const p = await b.newPage({viewport: {width: 390, height: 844}, colorScheme: scheme});
    await p.goto('file://' + path.resolve(page));
    await p.waitForTimeout(400);
    const [w, h, bad] = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight,
      [...document.images].filter(i => !i.naturalWidth).length]);
    console.log(`${scheme}: ${w} x ${h}, pictures not loaded: ${bad}`);
    const full = (await p.screenshot({fullPage: true})).toString('base64');
    const part = Math.ceil(h / N);
    const q = await b.newPage({viewport: {width: 400 * N, height: part}});
    await q.setContent('<body style="margin:0;background:red;display:flex;gap:10px">' + [...Array(N).keys()].map(k =>
      `<div style="width:390px;height:${part}px;background:url(data:image/png;base64,${full}) 0 ${-k * part}px no-repeat"></div>`).join('') + '</body>');
    await q.waitForTimeout(300);
    await q.screenshot({path: path.join(out, `page-${scheme}.png`)});
  }));
  await b.close();
})();
