// The bar with its six buttons on five screens (#84), while the page talks and while it waits; is every button wide enough, is no word cut?
//   NODE_PATH=$(npm root -g) node test/fast_shots.cjs OUT.png
const { devices } = require('playwright'), { open, ready } = require('./site.cjs');
const LOOKS = [['', devices['iPhone 13']], ['?he', devices['iPhone 13']], ['?small', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }], ['?he&small', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }], ['?wide', { viewport: { width: 844, height: 390 } }]];
(async () => {
  const site = await open(), shots = []; let bad = 0;
  for (const [query, look] of LOOKS) {
    const p = await site.page(query, look); if (/he/.test(query)) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
    await ready(p, 1); await p.waitForTimeout(600);
    for (const when of ['talks', 'waits']) {
      if (when === 'waits') { await p.click('#pause'); await p.waitForTimeout(200); }
      const l = await p.evaluate(() => [...document.querySelectorAll('#bar button')].map(b => { const r = b.getBoundingClientRect(); return [b.id, Math.round(r.left), Math.round(r.width), Math.round(r.height), b.scrollWidth > b.clientWidth, b.disabled]; }));
      const wrong = l.some(([, , w, h, cut]) => w < 40 || h < 40 || cut) || l.some(([id, , , , , off]) => id === 'fast' && off); if (wrong) bad++;
      console.log(`${wrong ? 'WRONG' : 'ok'}: ${query || 'iPhone'} ${when}: ${l.map(([id, x, w, , cut, off]) => `${id} ${x}+${w}${cut ? ' CUT' : ''}${off ? ' off' : ''}`).join(', ')}`);
      shots.push((await p.screenshot()).toString('base64'));
    }
    if (p.errors.filter(e => !/index\.json/.test(e)).length) { bad++; console.log(p.errors); }
  }
  const q = await site.page('?sheet', { viewport: { width: 1700, height: 700 } }); await q.setContent(`<div id="all" style="display:flex;gap:8px;align-items:flex-start">${shots.map(s => `<img src="data:image/png;base64,${s}" style="height:640px">`).join('')}</div>`); await q.waitForTimeout(300); await q.locator('#all').screenshot({ path: process.argv[2] });
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
