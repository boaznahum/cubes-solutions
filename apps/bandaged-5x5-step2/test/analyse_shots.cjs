// Pictures of #67: the sand clock on the photo page, and "Is this your cube?" with a cube that can't be solved (a flipped edge).
//   NODE_PATH=$(npm root -g) node test/analyse_shots.cjs OUTDIR [he] [small] [live]
const path = require('path'), { devices } = require('playwright'), { open, facesOf, photosOf, warned } = require('./site.cjs'), [out, ...opt] = process.argv.slice(2), he = opt.includes('he');
(async () => {
  const site = await open(opt.includes('live') ? 'live' : undefined), p = await site.page(he ? '?he' : '', opt.includes('small') ? { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } } : devices['iPhone 13']), name = opt.filter(o => o !== 'live').map(o => '-' + o).join('');
  if (he) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
  const { colours: c } = await facesOf(p, 3), shot = n => p.screenshot({ path: path.join(out, `analyse${name}-${n}.png`) });
  await p.setInputFiles('#files', await photosOf(p, (await facesOf(p, 3, { F53: c.D13, D13: c.F53 })).faces));
  await p.waitForSelector('#problem.clock', { timeout: 60000 }); await shot('1-clock');
  await p.waitForSelector('#check:not([hidden])'); console.log(await warned(p), '| Yes:', await p.locator('#yes').isVisible(), p.errors.filter(e => !/voice\/he/.test(e))); await p.locator('#warn').scrollIntoViewIfNeeded(); await shot('2-no');
  await site.close();
})().catch(e => { console.error(e); process.exit(2); });
