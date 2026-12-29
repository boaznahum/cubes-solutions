// The live cube and a guiding page: as first drawn, and after the phone emptied the picture and the page came back (#140).
//   NODE_PATH=$(npm root -g) node tools/polaris-cube/drawing_back.cjs ROOT OUTDIR      ROOT: a checkout of this repository
const path = require('path'), [root, out] = process.argv.slice(2);
const { open } = require(path.resolve(root, 'apps/polaris-cube/test/site.cjs'));
const look = { viewport: { width: 390, height: 664 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true };
const empty = () => { for (const c of document.querySelectorAll('canvas')) c.getContext('2d')?.clearRect(0, 0, c.width, c.height); dispatchEvent(new Event('pageshow')); document.dispatchEvent(new Event('visibilitychange')); };
(async () => {
  const site = await open('');
  let p = await site.page(look); await p.waitForTimeout(1500); await p.screenshot({ path: `${out}/live-1.png` });
  await p.evaluate(empty); await p.waitForTimeout(1500); await p.screenshot({ path: `${out}/live-2-back.png` }); console.log(p.errors.join('\n') || 'live: no error');
  p = await site.page(look, { at: '' }); await p.click('#choose'); await p.click('#list button:nth-child(6)'); await p.waitForFunction(() => !app.busy, null, { timeout: 90000 }); await p.waitForTimeout(800); await p.screenshot({ path: `${out}/guide-1.png` });
  await p.evaluate(empty); await p.waitForTimeout(1500); await p.screenshot({ path: `${out}/guide-2-back.png` }); console.log(p.errors.join('\n') || 'guide: no error');
  await site.close();
})().catch(e => { console.error(e.message); process.exit(1); });
