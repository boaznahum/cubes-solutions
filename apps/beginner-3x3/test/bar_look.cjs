// The six buttons under the cube, on each size of phone, both languages, while it talks and while it waits: pictures.   NODE_PATH=$(npm root -g) node test/bar_look.cjs OUTDIR
const path = require('path'), { devices } = require('playwright'), { open, ready, next } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open();
  for (const [width, height, he, dark] of [[390, 664, false], [360, 640, true, true], [320, 568, false], [320, 568, true], [844, 390, false], [667, 331, true]]) {
    const p = await site.page('', { ...devices['iPhone 13'], viewport: { width, height }, deviceScaleFactor: 2, colorScheme: dark ? 'dark' : 'light' }); if (he) { await p.click('#lang'); await p.waitForTimeout(300); } await ready(p, 5); for (let k = 0; k < 4; k++) await next(p); await p.waitForTimeout(500);
    const name = path.join(out, `bar-${width}${he ? '-he' : ''}`); await p.screenshot({ path: name + '-talks.png' }); await p.waitForFunction(() => !document.getElementById('next').disabled, null, { timeout: 60000 }); await p.waitForTimeout(400); await p.screenshot({ path: name + '-waits.png' });
  }
  await site.close();
})().catch(e => { console.error(e); process.exit(2); });
