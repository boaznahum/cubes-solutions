// The guiding of the 2x2 app on the live page, phone size, in English and in Hebrew: a picture of each and the errors of the page. For the look after a push.
//   NODE_PATH=$(npm root -g) node tools/2x2/app_live_look.cjs OUTDIR [ADDRESS]      writes OUTDIR/live_en.png and live_he.png; exit 1: an error, or no Hebrew
const { chromium } = require('playwright'), [out, url = 'https://boaznahum.github.io/cubes-solutions/apps/2x2/'] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(); let wrong = 0;
  await Promise.all(['en', 'he'].map(async l => {
    const p = await (await b.newContext({ viewport: { width: 390, height: 664 } })).newPage(), errors = []; p.on('pageerror', e => errors.push(e.message));
    await p.goto(url); await p.waitForFunction(() => document.getElementById('mine').onclick);      // a tap before that does nothing
    if (l === 'he') { await p.click('#lang'); await p.waitForFunction(() => document.documentElement.dir === 'rtl', null, { timeout: 8000 }); }
    await p.click('#choose'); await p.waitForSelector('#list canvas'); await p.locator('#list button').nth(8).click(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(3000);
    await p.screenshot({ path: `${out}/live_${l}.png` }); wrong += errors.length; console.log(l, 'version', await p.evaluate(async () => (await import(new URL('src/version.js', location.href.split(/[?#]/)[0]).href)).VERSION), 'errors:', errors.length, errors.join());
  }));
  await b.close(); process.exit(wrong ? 1 : 0);
})().catch(e => { console.error(e.message.slice(0, 400)); process.exit(1); });
