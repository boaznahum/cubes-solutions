// The Bandaged 3x3 app after a time in the background: the phone took the WebGL picture away (#100) and emptied every canvas (#196). Is all drawn again? Counts the points of every canvas that is seen, before and after.
//   NODE_PATH=$(npm root -g) node tools/designer/check/picture_lost.cjs      the live app
const { open, photos } = require('../../../apps/bandaged-3x3-tiles/test/site.cjs');
const keep = () => { const get = HTMLCanvasElement.prototype.getContext, all = window.gls = new Set(); HTMLCanvasElement.prototype.getContext = function (k, ...a) { const g = get.call(this, k, ...a); if (g && /webgl/.test(k)) all.add(g); return g; }; };
const points = () => [...document.querySelectorAll('canvas')].filter(c => c.offsetParent && c.width).map(c => { const t = document.createElement('canvas'); t.width = 200; t.height = 200; const g = t.getContext('2d'); g.drawImage(c, 0, 0, 200, 200); const d = g.getImageData(0, 0, 200, 200).data; let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i] > 200) n++; return n; });
const away = async () => { for (const g of window.gls) g.getExtension('WEBGL_lose_context')?.loseContext(); for (const c of document.querySelectorAll('canvas')) { const g = c.getContext('2d'); if (g) { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, c.width, c.height); g.restore(); } } await new Promise(r => setTimeout(r, 300)); window.emptied = null; };
(async () => {
  const app = await open('live'); let bad = 0;
  const places = { 'the guiding': async p => { await p.click('#choose'); await p.locator('#list button').nth(8).click(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(1500); await p.click('#pause'); },
    'the ready cubes': async p => { await p.click('#choose'); await p.waitForSelector('#list button'); }, 'the photos': async p => { await p.setInputFiles('#files', photos('scrambled').slice(0, 3)); await p.waitForTimeout(6000); },
    'Is this your cube?': async p => { await p.setInputFiles('#files', photos('scrambled')); await p.waitForSelector('#check:not([hidden])', { timeout: 60000 }); } };
  await Promise.all(Object.entries(places).map(async ([name, go]) => { try {
    const p = await app.page(390, 664); await p.addInitScript(keep); await p.reload(); await p.waitForTimeout(1500); await go(p); await p.waitForTimeout(1500); const a = await p.evaluate(points), gl = await p.evaluate(() => window.gls.size); await p.evaluate(away); const gone = await p.evaluate(points);
    await p.evaluate(() => { document.dispatchEvent(new Event('visibilitychange')); dispatchEvent(new Event('pageshow')); }); await p.waitForTimeout(2500); const b = await p.evaluate(points);
    const ok = a.length > 0 && a.length === b.length && a.every((n, i) => Math.abs(n - b[i]) <= n * .03); if (!ok) bad++; console.log(`${ok ? 'ok' : 'WRONG'}: ${name}: before ${a}; away ${gone}; back ${b}; WebGL pictures taken away: ${gl}`);
  } catch (e) { bad++; console.log(`WRONG: ${name}: ${e.message.slice(0, 200)}`); } }));
  process.exit(bad ? 1 : 0);
})();
