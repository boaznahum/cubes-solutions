// Pictures of "Is this your cube?" with Save (#52): before, the field for the name, after. On a phone, and on a small one in Hebrew.
//   NODE_PATH=$(npm root -g) node test/save_shots.cjs OUT.png
const { devices, chromium } = require('playwright'), { open, facesOf, photosOf, shown } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open(''), shots = [];
  for (const [look, he] of [[devices['iPhone 13'], false], [{ ...devices['iPhone SE'], viewport: { width: 320, height: 568 }, deviceScaleFactor: 3 }, true]]) {
    const p = await site.page('', look), shot = async () => shots.push((await p.screenshot()).toString('base64')); if (he) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
    await shown(p, await photosOf(p, (await facesOf(p, 3)).faces)); await p.waitForTimeout(200); await p.locator('#yes').scrollIntoViewIfNeeded(); await shot(); await p.click('#save'); await shot();
    await p.fill('.naming input', he ? 'הכחולה' : 'Blue one'); await p.click('.naming .go'); await p.waitForTimeout(100); await p.locator('#yes').scrollIntoViewIfNeeded(); await shot(); const wrong = p.errors.filter(e => !/voice\/he\/index\.json/.test(e)); if (wrong.length) throw new Error(wrong.join());
  }
  const b = await chromium.launch(), q = await b.newPage({ viewport: { width: 1800, height: 700 } }); await q.setContent(`<body style="margin:0;display:flex;gap:6px;background:#888;width:max-content">${shots.map(s => `<img style="height:640px" src="data:image/png;base64,${s}">`).join('')}`);
  await q.waitForTimeout(300); await q.locator('body').screenshot({ path: out }); await b.close(); await site.close();
})().catch(e => { console.error(e); process.exit(1); });
