// Pictures of some screens of a ready cube, for the eye, side by side in one file.
//   NODE_PATH=$(npm root -g) node test/look.cjs OUT.png "Step 6: a short one" learn 1 4 7 [he]      the numbers: screens (from 0), as they are when all is said and turned
const { chromium, devices } = require('playwright'), { open, ready, next, kept } = require('./site.cjs'), [out, name, way, ...rest] = process.argv.slice(2), he = rest.includes('he'), at = rest.filter(x => x !== 'he').map(Number);
(async () => {
  const site = await open(), p = await site.page('', devices['iPhone 13']), shots = [];
  if (he) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
  const n = await p.evaluate(async t => (await (await fetch('cubes.json')).json()).findIndex(c => c.name === t), name); if (n < 0) throw new Error('no such cube: ' + name);
  await ready(p, n); await p.click(`[data-way=${way}]`);
  for (const k of at) {
    while ((await kept(p)).at < k) await next(p);
    await p.waitForTimeout(100); if (await p.textContent('#pause') === (he ? 'השהיה' : 'Pause')) { await p.click('#pause'); await p.click('#lostBtn'); await p.click('#lostYes'); await p.waitForTimeout(150); }      // (from "I'm lost" it comes back with all said and turned)
    shots.push((await p.screenshot()).toString('base64'));
  }
  const b = await chromium.launch(), q = await b.newPage({ viewport: { width: 300 * Math.min(5, at.length), height: 100 }, deviceScaleFactor: 2 });
  await q.setContent(`<body style="margin:0;display:flex;flex-wrap:wrap;background:#888">${shots.map(s => `<img style="width:296px;margin:2px" src="data:image/png;base64,${s}">`).join('')}`);
  await q.waitForTimeout(300); await q.screenshot({ path: out, fullPage: true }); await b.close(); await site.close();
})().catch(e => { console.error(e); process.exit(2); });
