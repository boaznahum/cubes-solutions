// Steps 1 and 5 open with the 3x3 in flashing cyan (#93): a picture for each sentence, and is the title on one line?   NODE_PATH=$(npm root -g) node test/three_shots.cjs OUT.png [live] [small] [he] [quick]
const { devices, chromium } = require('playwright'), { open, ready } = require('./site.cjs'), out = process.argv[2], has = w => process.argv.slice(3).includes(w);
(async () => {
  const site = await open(has('live') ? 'live' : undefined), look = has('small') ? { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } } : devices['iPhone 13']; let bad = 0;
  const rows = await Promise.all([[/^Step 1|^From the start: a full/, 1], [/^Step 5/, 5]].map(async ([name, n]) => {
    const p = await site.page('', look), got = []; if (has('he')) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
    const nr = await p.evaluate(async r => (await (await fetch('cubes.json')).json()).findIndex(c => new RegExp(r).test(c.name)), name.source); await ready(p, nr); if (has('quick')) await p.click('[data-way=quick]');
    const at = () => p.evaluate(() => ({ title: document.getElementById('title').textContent, sub: document.getElementById('subtitle').textContent, over: document.getElementById('pause').textContent, lines: Math.round(document.getElementById('title').getBoundingClientRect().height / parseFloat(getComputedStyle(document.getElementById('title')).lineHeight)) }));
    const mine = s => (n === 1 ? /3x3/ : /3x3/).test(s.title); for (let k = 0; k < 6 && !mine(await at()); k++) { await p.click('#next'); await p.waitForTimeout(400); }
    const seen = new Set(), t0 = Date.now(); let top = null;
    while (Date.now() - t0 < 60000) { const s = await at(); if (!mine(s)) break; if (s.lines > 1 && !top) { top = s.title; bad++; } if (s.sub && !seen.has(s.sub)) { seen.add(s.sub); await p.waitForTimeout(550); got.push((await p.screenshot()).toString('base64')); } if (seen.size > 1 && s.over === 'Repeat') break; await p.waitForTimeout(40); }
    console.log(`${top ? 'TWO LINES' : 'ok'} step ${n}: ${[...seen].join(' / ')}`); if (seen.size < 3) bad++; return got;
  }));
  const b = await chromium.launch(), wide = Math.max(...rows.map(r => r.length)) * 260; const q = await b.newPage({ viewport: { width: wide, height: 1000 } });
  await q.setContent(`<body style="margin:0;background:#888;width:max-content">${rows.map(r => `<div style="display:flex;gap:6px;margin-bottom:6px">${r.map(s => `<img style="width:250px" src="data:image/png;base64,${s}">`).join('')}</div>`).join('')}`); await q.waitForTimeout(300); await q.locator('body').screenshot({ path: out });
  await b.close(); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
