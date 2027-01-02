// The live cube halfway through a movement, and after the phone took its WebGL away and gave it back (#140).
//   NODE_PATH=$(npm root -g) node tools/polaris-cube/drawing_turn.cjs ROOT OUTDIR      ROOT: a checkout of this repository
const path = require('path'), [root, out] = process.argv.slice(2);
const { open } = require(path.resolve(root, 'apps/polaris-cube/test/site.cjs'));
const look = { viewport: { width: 390, height: 664 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true };
const keep = p => p.addInitScript(() => { const get = HTMLCanvasElement.prototype.getContext; window.gls = []; HTMLCanvasElement.prototype.getContext = function (kind, o) { const g = get.call(this, kind, o); if (kind === 'webgl2' && g && !window.gls.includes(g)) window.gls.push(g); return g; }; });
(async () => {
  const site = await open(''), p = await site.page(look, { quick: false, before: keep });
  await p.evaluate(() => { polaris.ms = () => 8000; });
  await p.click('button:has-text("Twist every corner")'); await p.waitForTimeout(4000); await p.screenshot({ path: `${out}/mid-turn.png` });
  await p.waitForFunction(() => !polaris.busy, null, { timeout: 60000 }); await p.waitForTimeout(500); await p.screenshot({ path: `${out}/lost-1.png` });
  const n = await p.evaluate(async () => { const all = window.gls.map(g => g.getExtension('WEBGL_lose_context')); all.forEach(x => x.loseContext()); for (const c of document.querySelectorAll('canvas')) c.getContext('2d')?.clearRect(0, 0, c.width, c.height); await new Promise(r => setTimeout(r, 300)); all.forEach(x => x.restoreContext()); return all.length; });
  await p.waitForTimeout(2500); await p.screenshot({ path: `${out}/lost-2-back.png` });
  console.log(`contexts taken away: ${n}`, p.errors.join('\n') || 'no error'); await site.close();
})().catch(e => { console.error(e.message); process.exit(1); });
