// How wide the guiding's cube is on a phone, in points, in English and Hebrew: to compare a new version with the one on the site (auto.cjs has these numbers in its table).
//   NODE_PATH=$(npm root -g) node tools/2x2/qa/cube_size.cjs [live] [WIDTH,HEIGHT]      without live: this checkout; 320,568 when no size is given
const { open, ready } = require('../../../apps/2x2/test/site.cjs'), { devices } = require('playwright'), args = process.argv.slice(2), [width, height] = (args.find(a => /^\d+,\d+$/.test(a)) || '320,568').split(',').map(Number);
(async () => {
  const s = await open(args.includes('live') ? 'live' : '');
  for (const he of [false, true]) { const p = await s.page('', { ...devices['iPhone 13'], viewport: { width, height } }); if (he) await p.click('#lang'); await ready(p, 5); await p.click('#sound'); await p.click('#next'); await p.waitForTimeout(1500); console.log(await p.textContent('#version'), he ? 'Hebrew' : 'English', await p.evaluate(() => document.querySelector('#guide #cube').getBoundingClientRect().width)); }
  await s.close();
})().catch(e => { console.error(e); process.exit(2); });
