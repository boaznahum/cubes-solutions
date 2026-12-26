// Pictures of the first screen while it reads photos (#61): waiting, the third photo, a problem at the end. On a phone, and on a small one in Hebrew.
//   NODE_PATH=$(npm root -g) node test/reading_shots.cjs OUT.png
const { devices, chromium } = require('playwright'), { open, facesOf, photosOf } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open(''), shots = [];
  for (const [look, he] of [[devices['iPhone 13'], false], [{ ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }, true]]) {
    const p = await site.page('', look), shot = async () => shots.push((await p.screenshot()).toString('base64')); if (he) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
    const { faces } = await facesOf(p, 3), photos = await photosOf(p, [...faces.slice(0, 5), faces[0]]), [chooser] = await Promise.all([p.waitForEvent('filechooser'), p.locator('#files').evaluate(e => e.click())]); await shot();
    await chooser.setFiles(photos); await p.waitForFunction(() => document.querySelectorAll('#thumbs button').length === 2); await shot();
    await p.waitForFunction(() => document.querySelectorAll('#thumbs button').length === 6 && !document.querySelector('.busy')); await p.waitForTimeout(300); await shot();
  }
  const b = await chromium.launch(), q = await b.newPage({ viewport: { width: 2000, height: 700 } }); await q.setContent(`<body style="margin:0;display:flex;gap:6px;background:#888;width:max-content">${shots.map(s => `<img style="height:640px" src="data:image/png;base64,${s}">`).join('')}`);
  await q.waitForTimeout(300); await q.locator('body').screenshot({ path: out }); await b.close(); await site.close();
})().catch(e => { console.error(e); process.exit(1); });
