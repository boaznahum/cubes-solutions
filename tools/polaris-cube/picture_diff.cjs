// How much do the three pictures of "Turn it" differ when they are drawn again after the phone took the WebGL picture away? The limit in apps/polaris-cube/test/picture_lost.cjs comes from this: a new WebGL canvas of another size rounds a little differently.
//   NODE_PATH=$(npm root -g) node tools/polaris-cube/picture_diff.cjs      -> for each picture: n values that differ, of all, and the largest difference (0 to 255)
const { open } = require('../../apps/polaris-cube/test/site.cjs'), ALL = ['live', 'turnShown', 'twistShown'];
const spy = () => { const get = HTMLCanvasElement.prototype.getContext, all = new Set(); HTMLCanvasElement.prototype.getContext = function (k, ...a) { const g = get.call(this, k, ...a); if (g && /webgl/.test(k)) all.add(g); return g; }; window.take = () => { for (const g of all) if (!g.isContextLost()) g.getExtension('WEBGL_lose_context').loseContext(); }; };
const grab = ids => ids.map(id => { const c = document.getElementById(id); return [...c.getContext('2d').getImageData(0, 0, c.width, c.height).data]; });
(async () => {
  const s = await open(''), p = await s.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true }, { at: '#turn', before: p => p.addInitScript(spy) }); await p.waitForTimeout(4000); const was = await p.evaluate(grab, ALL);
  for (const away of [false, true]) {
    if (away) await p.click('#playBack'); await p.evaluate(() => take()); await p.waitForTimeout(100); await p.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await p.waitForTimeout(1500); if (away) await p.click('#free'); await p.waitForTimeout(3000);
    const now = await p.evaluate(grab, ALL); ALL.forEach((id, k) => { let n = 0, most = 0; was[k].forEach((v, i) => { const d = Math.abs(v - now[k][i]); if (d) { n++; most = Math.max(most, d); } }); console.log(`${away ? 'taken on another screen' : 'taken on this screen'}, ${id}: n ${n} of ${was[k].length}, largest ${most}`); });
  }
  await s.close();
})().catch(e => { console.error(e.message); process.exit(1); });
