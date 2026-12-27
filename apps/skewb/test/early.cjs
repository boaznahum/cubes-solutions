// A tap on the first screen before the app has started (issue 79): each button, on a slow connection, a new phone. It must count, or the button is grey until then.
//   NODE_PATH=$(npm root -g) node test/early.cjs [ADDRESS] [KBIT PER SECOND]
const { chromium, devices } = require('playwright'), { open } = require('./site.cjs'), live = process.argv.find(a => a.startsWith('http')), speed = +(process.argv.find(a => /^\d+$/.test(a)) || 1500);
(async () => {
  let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; }, site = live ? null : await open('', false), first = site && await site.page(), url = live || first.url().split('#')[0], b = live ? await chromium.launch() : first.context().browser();
  const WANT = { scramble: 'mix', choose: 'bank', mine: 'library', lang: 'he' };
  for (const [id, want] of Object.entries(WANT)) for (const wait of [0, 600, 1500]) {
    const c = await b.newContext(devices['iPhone 13']), p = await c.newPage(), cdp = await c.newCDPSession(p); await cdp.send('Network.enable'); await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: speed * 125, uploadThroughput: speed * 60 });
    let loads = 0; p.on('load', () => loads++); const t0 = Date.now(); await p.goto(url, { waitUntil: 'commit' }); await p.waitForSelector(`#${id}`, { state: 'visible' }); await p.waitForTimeout(wait); const at = Date.now() - t0, off = await p.locator(`#${id}`).isDisabled(); if (!off) await p.evaluate(id => document.getElementById(id).click(), id);
    const there = await p.waitForFunction(w => (w === 'he' ? document.documentElement.lang === 'he' : !document.getElementById(w).hidden), want, { timeout: 20000 }).then(() => Date.now() - t0, () => 0); ok(there || off, `${id}, tapped after ${at} ms: ${off ? 'grey until the app is ready' : there ? `done after ${there} ms` : 'LOST'}${loads > 1 ? `, the page was opened ${loads} times` : ''}`); await c.close();
  }
  await (site || b).close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
