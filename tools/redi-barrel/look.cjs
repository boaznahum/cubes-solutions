// Look at the Redi Barrel pages and pictures before a push.
//   NODE_PATH=$(npm root -g) node tools/redi-barrel/look.cjs OUTDIR                        phone.png (the whole guide, 390 wide), cheat-sheet.png and cheat-sheet-bw.png (as printed)
//   NODE_PATH=$(npm root -g) node tools/redi-barrel/look.cjs OUT.png NAME.svg:WIDTH ...    pictures of img/ side by side, e.g. mid-3-wide.svg:490 bw/mid-3.svg:200
const { chromium } = require('playwright'), path = require('path');
const G = 'file://' + path.resolve(__dirname, '../../guides/redi-barrel') + '/';
(async () => {
  const [, , out, ...names] = process.argv, b = await chromium.launch(), p = await b.newPage({ viewport: { width: names.length ? 1500 : 390, height: 844 } });
  if (names.length) {
    await p.goto(G + 'img/icon.svg'); await p.goto(G + 'cheat-sheet.html');
    await p.evaluate(h => { document.head.innerHTML = ''; document.body.className = ''; document.body.innerHTML = h; document.body.style = 'margin:0;background:#fff;display:flex;flex-wrap:wrap;gap:6px;align-items:flex-start'; },
      names.map(x => { const [f, w] = x.split(':'); return `<img src="img/${f}" style="width:${w || 300}px">`; }).join(''));
    await p.waitForTimeout(600); await p.screenshot({ path: out, fullPage: true });
  } else {
    await p.goto(G + 'index.html'); await p.waitForTimeout(800); await p.screenshot({ path: path.join(out, 'phone.png'), fullPage: true });
    console.log('pictures missing:', await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.src)));
    await p.setViewportSize({ width: 680, height: 960 }); await p.emulateMedia({ media: 'print' });
    for (const n of ['cheat-sheet', 'cheat-sheet-bw']) { await p.goto(G + n + '.html'); await p.waitForTimeout(500); await p.screenshot({ path: path.join(out, n + '.png') }); }
  }
  await b.close();
})();
