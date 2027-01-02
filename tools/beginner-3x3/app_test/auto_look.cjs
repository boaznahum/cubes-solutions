// Pictures of the 3x3 app with "Auto" on (#211): a phone in English, a small one in Hebrew, one sideways, to see that the switch covers nothing.
//   NODE_PATH=$(npm root -g) node tools/beginner-3x3/app_test/auto_look.cjs OUTDIR [CHECKOUT]      CHECKOUT: the folder of the app to look at; left out: this one
// Writes OUTDIR/auto-en.png, auto-he.png and auto-side.png.
const path = require('path'), fs = require('fs'), [out, checkout = path.join(__dirname, '../../..')] = process.argv.slice(2), { open, ready } = require(path.resolve(checkout, 'apps/beginner-3x3/test/site.cjs'));
(async () => {
  if (!out) throw new Error('OUTDIR is missing');
  fs.mkdirSync(out, { recursive: true }); const site = await open('');
  for (const [width, height, he, name] of [[390, 664, false, 'en'], [320, 568, true, 'he'], [667, 331, false, 'side']]) {
    const p = await site.page('', { viewport: { width, height }, hasTouch: true, isMobile: true }); if (he) await p.click('#lang'); await ready(p, 5); await p.waitForTimeout(800); await p.click('#auto'); await p.waitForTimeout(1500); await p.screenshot({ path: path.join(out, `auto-${name}.png`) }); await p.close();
  }
  await site.close();
})().catch(e => { console.error(e.message); process.exit(1); });
