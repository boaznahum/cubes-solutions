// The arrows on the phone (#218), for the eye: the list "Moves" on two phones, and the page of y on three screens.   NODE_PATH=$(npm root -g) node test/arrow_pages.cjs OUTDIR      The large cube alone: axis_look.cjs
const path = require('path'), { open } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open(''), page = async (width, height, hash) => { const p = await site.page({ viewport: { width, height }, deviceScaleFactor: 2, hasTouch: true }, { at: '' }); await p.evaluate(h => { location.hash = h; }, hash); await p.reload(); return p; };
  const shot = async (p, name) => { await p.waitForTimeout(1500); await p.screenshot({ path: path.join(out, name + '.png') }); console.log(name, p.errors.join('; ') || 'ok'); };
  await Promise.all([[320, 568], [390, 664]].map(async ([w, h]) => { const p = await page(w, h, 'ready=p09&step=3.1'); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(1500); await p.click('#movesBtn'); await shot(p, `moves-${w}`); }));
  await Promise.all([[320, 568], [390, 664], [844, 390]].map(async ([w, h]) => { const p = await page(w, h, 'learn=moves&step=y'); await p.waitForFunction(() => window.app?.drawing?.arrows.some(a => a.axis), null, { timeout: 45000 }); await shot(p, `y-${w}`); }));
  await site.close();
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
