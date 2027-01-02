// After a push: the live Skewb app on a phone, in English and Hebrew. One picture of a step in each language, the version it shows, and WRONG for an error, a missing file, or a language that is not kept after a reload.
//   NODE_PATH=$(npm root -g) node tools/skewb/app/live_look.cjs OUTDIR [#ready=c05&step=2]
const { chromium, devices } = require('playwright'), path = require('path');
const [out, hash = '#ready=c05&step=2'] = process.argv.slice(2), URL = 'https://boaznahum.github.io/cubes-solutions/apps/skewb/';
if (!out) { console.log('which folder for the pictures?'); process.exit(2); }
(async () => {
  const b = await chromium.launch(); let bad = 0; const wrong = t => { bad++; console.log('WRONG', t); };
  await Promise.all(['en', 'he'].map(async lang => {
    const p = await (await b.newContext({ ...devices['iPhone 13'] })).newPage(); p.on('pageerror', e => wrong(e.message)); p.on('response', r => { if (r.status() >= 400) wrong(r.status() + ' ' + r.url()); });
    const step = () => p.waitForSelector('#guide:not([hidden])'), now = () => p.evaluate(() => document.documentElement.lang);
    await p.goto(URL + hash); await step(); await p.waitForTimeout(1500);      // a tap before the page has loaded is lost
    if (lang === 'he') { await p.click('#lang2'); await p.reload(); await step(); await p.waitForTimeout(1500); }
    if (await now() !== lang) wrong(`${lang}: the page is in ${await now()}`);
    await p.screenshot({ path: path.join(out, `live_${lang}.png`) }); console.log(lang, 'version', await p.textContent('#version'));
  }));
  await b.close(); process.exit(bad ? 1 : 0);
})();
