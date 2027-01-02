// The guide page on a computer (1280 wide), light and dark, in columns one beside the other; and the list of guides on a phone.
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/2x2x3/page_look.cjs OUTDIR
const {chromium} = require('playwright'), path = require('path');
const out = process.argv[2], N = 5;
(async () => {
  const b = await chromium.launch();
  await Promise.all(['light', 'dark'].map(async scheme => {
    const p = await b.newPage({viewport: {width: 1280, height: 800}, colorScheme: scheme});
    await p.goto('file://' + path.resolve('guides/2x2x3/index.html'), {waitUntil: 'networkidle'});
    const box = await p.evaluate(() => { const r = document.querySelector('main').getBoundingClientRect(); return [r.left, r.width, document.documentElement.scrollHeight]; });
    const [x, w, h] = box.map(Math.round), part = Math.ceil(h / N), full = (await p.screenshot({fullPage: true})).toString('base64');
    const q = await b.newPage({viewport: {width: (w + 10) * N, height: part}});
    await q.setContent('<body style="margin:0;background:red;display:flex;gap:10px">' + [...Array(N).keys()].map(k => `<div style="width:${w}px;height:${part}px;background:url(data:image/png;base64,${full}) ${-x}px ${-k * part}px"></div>`).join(''));
    await q.waitForTimeout(300);
    await q.screenshot({path: path.join(out, `computer-${scheme}.png`)});
  }));
  const p = await b.newPage({viewport: {width: 390, height: 844}});
  await p.goto('file://' + path.resolve('guides/index.html'));
  await p.locator('a[href="2x2x3/"]').scrollIntoViewIfNeeded();
  await p.screenshot({path: path.join(out, 'menu.png')});
  await b.close();
})();
