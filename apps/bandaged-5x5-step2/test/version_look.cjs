// The version in the first line (#129): does it take any height, break the line or touch its neighbours? Measured with and without it, on the first screen and in the guiding, in both languages.
//   NODE_PATH=$(npm root -g) node test/version_look.cjs OUT.png [live]
const { devices, chromium } = require('playwright'), { open, ready } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open(process.argv.includes('live') ? 'live' : undefined), shots = []; let bad = 0;
  for (const [width, height] of [[390, 664], [375, 547], [360, 640], [320, 568], [844, 390]]) for (const he of [false, true]) {
    const p = await site.page('', { ...devices['iPhone 13'], viewport: { width, height } }); if (he) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
    for (const where of ['first', 'guide']) {
      if (where === 'guide') await ready(p, 0); await p.evaluate(() => scrollTo(0, 0));
      const r = await p.evaluate(() => {
        const v = document.getElementById('version'), line = v.closest('.crumb'), box = e => { const b = e.getBoundingClientRect(); return { l: b.left, r: b.right, t: b.top, b: b.bottom, w: b.width, h: b.height }; }, next = document.getElementById(line.querySelector('#tools').hidden ? 'lang' : 'lostBtn');
        const text = e => { const g = document.createRange(); g.selectNodeContents(e); const b = g.getBoundingClientRect(); return { l: b.left, r: b.right, t: b.top, b: b.bottom }; }, all = [...line.querySelectorAll('a, button')].filter(e => e.offsetParent).map(text), me = text(v);
        const with_ = box(line), below = box(line.nextElementSibling.offsetParent ? line.nextElementSibling : document.getElementById('guide')).t; v.hidden = true; const without = box(line), below0 = box(line.nextElementSibling.offsetParent ? line.nextElementSibling : document.getElementById('guide')).t; v.hidden = false;
        const gap = Math.min(...all.map(o => Math.max(o.l - me.r, me.l - o.r))), one = all.every(o => Math.abs((o.t + o.b) / 2 - (all[0].t + all[0].b) / 2) < 3);
        return { text: v.textContent, h: with_.h, h0: without.h, moved: below - below0, gap: Math.round(gap * 10) / 10, one, inside: me.t >= with_.t && me.b <= with_.b + 1, wide: document.documentElement.scrollWidth > innerWidth };
      });
      const ok = /^\d+\.\d+$/.test(r.text) && r.h === r.h0 && !r.moved && r.gap >= 2 && r.one && !r.wide; if (!ok) bad++;
      console.log(`${ok ? 'ok ' : 'BAD'} ${width}x${height} ${he ? 'he' : 'en'} ${where}: ${JSON.stringify(r)}`); shots.push((await p.screenshot({ clip: { x: 0, y: 0, width, height: 150 } })).toString('base64'));
    }
    await p.close();
  }
  const b = await chromium.launch(), q = await b.newPage({ viewport: { width: 1700, height: 1000 } }); await q.setContent(`<body style="margin:0;display:flex;flex-wrap:wrap;gap:8px;background:#888;width:1700px">${shots.map(s => `<img style="height:150px" src="data:image/png;base64,${s}">`).join('')}`); await q.waitForTimeout(300); await q.locator('body').screenshot({ path: out });
  await b.close(); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
