// Screens of the app in sizes and languages, side by side, and how much each is too wide or too high:   NODE_PATH=$(npm root -g) node tools/bandaged-3x3-tiles/app_screens.cjs OUT.png W1xH1,W2xH2 en,he [CLICK,CLICK ...]      (CLICK: what is tapped first, '#choose'; =photos: six photos are given; #check=...: that address)
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../apps/shared/test/cubes.cjs');
(async () => {
  const [out, sizes, langs, clicks = ''] = process.argv.slice(2), s = await serve(path.join(__dirname, '../..')), b = await chromium.launch(), shots = [];
  for (const size of sizes.split(',')) for (const l of langs.split(',')) {
    const [width, height] = size.split('x').map(Number), p = await (await b.newContext({ viewport: { width, height }, hasTouch: true, isMobile: true })).newPage(); p.on('pageerror', e => console.log(e.message)); await p.goto(`http://localhost:${s.address().port}/apps/bandaged-3x3-tiles/`); if (l === 'he') await p.click('#lang');
    for (const c of clicks.split(',').filter(Boolean)) { if (c === '=photos') { const d = path.join(__dirname, 'photos'), f = require('fs').readdirSync(d).filter(n => /^scrambled-(blue|green|orange|red|white|yellow)\.jpg$/.test(n)).slice(0, 6).map(n => path.join(d, n)); await p.setInputFiles('#files', f); await p.waitForSelector('#check:not([hidden])', { timeout: 40000 }); } else await p.click(c); } await p.waitForTimeout(500);
    console.log(size, l, await p.evaluate(() => { const d = document.documentElement; return `${d.scrollWidth - innerWidth} too wide, ${d.scrollHeight - innerHeight} too high`; })); shots.push([width, (await p.screenshot({ fullPage: true })).toString('base64')]);
  }
  const p = await b.newPage({ viewport: { width: 1420, height: 400 } }); await p.setContent('<body style="margin:8px;background:#bbb;display:flex;flex-wrap:wrap;gap:12px;align-items:flex-start">' + shots.map(([w, x]) => `<img width=${w} src="data:image/png;base64,${x}">`).join('')); await p.screenshot({ path: out, fullPage: true }); await b.close(); s.close();
})();
