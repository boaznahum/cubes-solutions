// The signs that ride (#276), as a reader sees them: plays Step 6 and takes pictures in the middle of the turns.
//   NODE_PATH=$(npm root -g) node tools/beginner-3x3/app_test/signs_live.cjs OUTDIR [live]
const { open } = require('../../../apps/beginner-3x3/test/site.cjs'), { devices } = require('playwright'), [out, where] = process.argv.slice(2);
(async () => {
  const site = await open(where); let bad = 0;
  await Promise.all([['en', 390, 664], ['he', 320, 568]].map(async ([lang, width, height]) => {
    const p = await site.page('', { ...devices['iPhone 13'], viewport: { width, height } }); if (lang === 'he') await p.click('#lang');
    await p.evaluate(() => { location.hash = '#ready=c07&step=6.1'; }); await p.waitForSelector('#guide:not([hidden])'); let seen = 0;
    // black of a lock on white, the red of a cross: are there signs in the picture of the cube?
    for (let i = 0; i < 24; i++) { await p.waitForTimeout(450); const n = await p.evaluate(() => { const e = document.getElementById('cube'), d = e.getContext('2d').getImageData(0, 0, e.width, e.height).data; let n = 0; for (let i = 0; i < d.length; i += 4) if (d[i] > 185 && d[i] < 215 && d[i + 1] < 40 && d[i + 2] < 50) n++; return n; }); if (n > 20) seen++; if (i % 6 === 5) await p.screenshot({ path: `${out}/live-${lang}-${i}.png` }); }
    const ok = seen === 24 && !p.errors.length; if (!ok) bad++; console.log(`${ok ? 'ok' : 'WRONG'}: ${lang}: signs in ${seen} of 24 looks while Step 6 plays; errors: ${p.errors.join(', ') || 'none'}`); await p.context().close();
  })); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(2); });
