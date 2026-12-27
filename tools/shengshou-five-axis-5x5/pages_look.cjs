// The guide's page on a phone, and both cheat sheets as they print, to look at after a change of the pictures.
// NODE_PATH=$(npm root -g) node tools/shengshou-five-axis-5x5/pages_look.cjs OUTDIR [ADDRESS]    (ADDRESS: the live folder)
const {chromium, devices} = require('playwright');
const path = require('path');
(async () => {
  const out = process.argv[2], base = process.argv[3] || 'file://' + path.resolve(__dirname, '../../guides/shengshou-five-axis-5x5') + '/';
  const b = await chromium.launch();
  const p = await (await b.newContext({...devices['iPhone 13']})).newPage();
  await p.goto(base + 'index.html');
  await p.waitForTimeout(800);
  const bad = await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.src));
  console.log('pictures', await p.evaluate(() => document.images.length), 'broken', bad.length, 'wider than the phone:',
    await p.evaluate(() => document.documentElement.scrollWidth > innerWidth));
  for (const name of ['solved', 's1-first1', 's1-col', 'goal3a', 's4-parity']) {
    await p.locator(`img[src*="/${name}.svg"]`).first().scrollIntoViewIfNeeded();
    await p.screenshot({path: `${out}/phone-${name}.png`});
  }
  const q = await b.newPage();
  for (const sheet of ['cheat-sheet', 'cheat-sheet-bw']) {
    await q.goto(base + sheet + '.html');
    await q.waitForTimeout(500);
    await q.pdf({path: `${out}/${sheet}.pdf`, format: 'A4', printBackground: true, preferCSSPageSize: true});
  }
  await b.close();
})();
