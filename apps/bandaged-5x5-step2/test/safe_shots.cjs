// The first screen with the short text that says the app is safe (#92): are the ways to start and the text in place, on a small phone too?   NODE_PATH=$(npm root -g) node test/safe_shots.cjs OUT.png [live]
const { devices, chromium } = require('playwright'), { open } = require('./site.cjs'), [out, how] = process.argv.slice(2), small = { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } };
(async () => {
  const site = await open(how); let bad = 0;
  const shots = await Promise.all([['iPhone 13', devices['iPhone 13']], ['320 x 568', small], ['320 x 568, Hebrew', small]].map(async ([name, look]) => {
    const p = await site.page('', look); if (/Hebrew/.test(name)) await p.click('.crumb .lang'); await p.waitForTimeout(1200);
    const s = await p.evaluate(() => { const r = id => document.getElementById(id).getBoundingClientRect(); return { ways: r('mine').bottom, text: r('safe').top, end: r('safe').bottom, high: innerHeight, wide: document.documentElement.scrollWidth > innerWidth, link: document.querySelector('#safe a').href }; });
    const ok = s.ways <= s.high && s.text >= s.ways && !s.wide; if (!ok) bad++; console.log(`${ok ? 'ok' : 'WRONG'} ${name}: the ways to start end at ${Math.round(s.ways)}, the text ${Math.round(s.text)} to ${Math.round(s.end)}, the screen ${s.high}`); return (await p.screenshot()).toString('base64');
  }));
  const b = await chromium.launch(), q = await b.newPage({ viewport: { width: 1300, height: 720 } }); await q.setContent(`<body style="margin:0;background:#888;display:flex;gap:10px;width:max-content">${shots.map(s => `<img style="height:700px" src="data:image/png;base64,${s}">`).join('')}`); await q.waitForTimeout(300); await q.locator('body').screenshot({ path: out });
  await b.close(); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
