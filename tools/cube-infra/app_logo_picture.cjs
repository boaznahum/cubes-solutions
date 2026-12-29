// The first screen of an app as on a phone, with its logo, for Boaz to look at (#214): English and Hebrew side by side.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/app_logo_picture.cjs APP OUT.png [live]       live: from the site; prints the version and the logo's file
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../apps/shared/test/cubes.cjs'), [app, out, live] = process.argv.slice(2);
(async () => {
  const s = await serve(path.join(__dirname, '../..')), b = await chromium.launch(), pics = [];
  for (const he of [false, true]) { const p = await b.newPage({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 3 }); await p.goto(`${live ? 'https://boaznahum.github.io/cubes-solutions' : `http://localhost:${s.address().port}`}/apps/${app}/`); await p.waitForLoadState('networkidle'); if (he) { await p.click('#lang'); await p.waitForTimeout(500); } console.log(app, await p.evaluate(() => { const l = document.getElementById('logo'); return `${document.getElementById('version').textContent} ${l.src.split('/').pop()} ${l.naturalWidth}`; })); pics.push((await p.screenshot()).toString('base64')); await p.close(); }
  const p = await b.newPage({ viewport: { width: 840, height: 704 }, deviceScaleFactor: 2 }); await p.setContent(`<body style="margin:0;padding:20px;background:#d9d9d6;display:flex;gap:20px">${pics.map(x => `<img width="390" style="border-radius:14px" src="data:image/png;base64,${x}">`).join('')}`); await p.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
  await p.screenshot({ path: path.resolve(out) }); await b.close(); s.close();
})().catch(e => { console.error(e); process.exit(1); });
