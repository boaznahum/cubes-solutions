// Pictures of some pages of a ready cube, each when its step is over, side by side.   NODE_PATH=$(npm root -g) node test/pages_shots.cjs OUT.png CUBE FROM TO [he] [small]
//   CUBE: its number in cubes.json; FROM, TO: page numbers, as in localStorage "at"
const { devices } = require('playwright'), { open, ready, kept } = require('./site.cjs'), [, , out, cube, from, to, ...how] = process.argv;
(async () => {
  const site = await open(''), shots = [], size = how.includes('small') ? { width: 320, height: 568 } : { width: 390, height: 664 }, p = await site.page('', { ...devices['iPhone 13'], viewport: size, deviceScaleFactor: 1 });
  if (how.includes('he')) { await p.click('.crumb .lang'); await p.waitForTimeout(300); } await ready(p, +cube); await p.click('#sound'); await p.waitForTimeout(200);
  for (let k = 0; k < 400; k++) { const { at } = await kept(p); if (at > +to) break;
    if (at >= +from) { await p.waitForFunction(() => document.getElementById('next').classList.contains('calls'), null, { timeout: 60000 }).catch(() => 0); shots.push((await p.screenshot()).toString('base64')); }
    await p.click('#next'); await p.waitForFunction(was => JSON.parse(localStorage.getItem('bandaged-step2')).at !== was, at, { timeout: 5000 }).catch(() => 0); }
  const q = await site.page('', { viewport: { width: (size.width + 8) * Math.min(4, shots.length), height: (size.height + 8) * Math.ceil(shots.length / 4) }, deviceScaleFactor: 1 }); await q.setContent(`<body style="margin:0;background:#888">${shots.map(s => `<img style="margin:0 8px 8px 0;float:left" src="data:image/png;base64,${s}">`).join('')}`); await q.waitForTimeout(300); await q.screenshot({ path: out }); console.log(shots.length, 'pages'); await site.close();
})().catch(e => { console.error(e); process.exit(1); });
