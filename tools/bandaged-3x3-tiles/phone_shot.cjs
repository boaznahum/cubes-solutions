// The app on a phone in the middle of Step 2, with the signs, "Moves" and the lesson button, to look at (#266 #257 #267).
//     NODE_PATH=$(npm root -g) node tools/bandaged-3x3-tiles/phone_shot.cjs OUT.png [link]      link: default ready=wgr-ubl&step=2
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../apps/shared/test/cubes.cjs');
(async () => {
  const [out, link = 'ready=wgr-ubl&step=2'] = process.argv.slice(2), s = await serve(path.join(__dirname, '../..')), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 664 }, isMobile: true, hasTouch: true });
  p.on('pageerror', e => console.log(e.message));
  await p.goto(`http://localhost:${s.address().port}/apps/bandaged-3x3-tiles/#${link}`);
  await p.waitForTimeout(3000);
  for (let i = 0; i < 3; i++) { await p.click('#next').catch(() => {}); await p.waitForTimeout(2500); }
  await p.screenshot({ path: out }); await b.close(); s.close();
})();
