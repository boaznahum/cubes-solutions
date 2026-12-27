// Step 6b in its two parts (#86): the screens that open part 1 and part 2, and the line at the top: is it cut?   NODE_PATH=$(npm root -g) node test/parts6_shots.cjs OUT.png [live]
const { devices, chromium } = require('playwright'), { open, ready } = require('./site.cjs'), [out, how] = process.argv.slice(2);
(async () => {
  const site = await open(how), shots = []; let bad = 0;
  const all = await Promise.all([['', devices['iPhone 13']], ['?small', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }], ['?he', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }]].map(async ([query, look]) => {
    const p = await site.page(query, look), got = []; if (query === '?he') { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
    const nr = await p.evaluate(async () => (await (await fetch('cubes.json')).json()).findIndex(c => c.name === 'Step 6: a short one')); await ready(p, nr); for (let k = 0; k < 9 && !/6b/.test(await p.textContent('#where')); k++) { await p.click('#skip'); await p.waitForTimeout(100); }
    for (const title of [/front and back|קדמית ואחורית/, /left and right|שמאלית וימנית/]) {
      const said = new Set(), t0 = Date.now(); let left = false;
      while (Date.now() - t0 < 50000) { const s = await p.evaluate(() => ({ title: document.getElementById('title').textContent, over: document.getElementById('pause').className === '' && !document.getElementById('next').disabled, sub: document.getElementById('subtitle').textContent })); if (title.test(s.title)) { said.add(s.sub); if (s.over || left && s.over) break; left = true; } else await p.evaluate(t => { const f = document.getElementById('fast'); if (!new RegExp(t).test(document.getElementById('title').textContent) && f.getAttribute('aria-pressed') !== 'true') f.click(); }, title.source); await p.waitForTimeout(60); }
      const s = await p.evaluate(() => { const w = document.getElementById('where'); return { where: w.textContent, cut: w.scrollWidth > w.clientWidth, title: document.getElementById('title').textContent }; }); if (s.cut || !title.test(s.title)) bad++;
      console.log(`${s.cut ? 'CUT' : 'ok'} ${query || 'iPhone'}: ${s.where} | ${s.title} | ${[...said].join(' / ')}`); got.push((await p.screenshot()).toString('base64'));
    }
    return got;
  })); shots.push(...all.flat());
  const b = await chromium.launch(), q = await b.newPage({ viewport: { width: 2300, height: 760 } }); await q.setContent(`<body style="margin:0;background:#888;display:flex;gap:10px;width:max-content">${shots.map(s => `<img style="height:700px" src="data:image/png;base64,${s}">`).join('')}`); await q.waitForTimeout(300); await q.locator('body').screenshot({ path: out });
  await b.close(); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
