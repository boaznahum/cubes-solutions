// A tap on the logo of a guide shows it big (#215): tries it on a phone (guide page, both sheets) and makes one picture for Boaz, before and after the tap. The script is put into the pages here only.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/logo_tap.cjs [OUT.png]
const { chromium } = require('playwright'), path = require('path'), fs = require('fs'), { serve } = require('../../apps/shared/test/cubes.cjs'), root = path.join(__dirname, '../..'), out = path.resolve(process.argv[2] || path.join(root, 'previews/logo-app/tap-shows-big.png'));
(async () => {
  const s = await serve(root), b = await chromium.launch(), pics = []; let bad = 0; const ok = (is, what) => { if (!is) bad++; console.log(is ? 'ok   ' : 'WRONG', what); };
  for (const [url, w, h, show] of [['guides/2x2/', 390, 664, 1], ['guides/2x2/cheat-sheet.html', 390, 664, 1], ['guides/2x2/cheat-sheet-bw.html', 390, 664, 0], ['guides/2x2/', 844, 390, 0], ['guides/2x2/', 320, 568, 0]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: show ? 3 : 1, hasTouch: true, isMobile: true }), at = `${url} ${w}x${h}`; await p.goto(`http://localhost:${s.address().port}/${url}`); await p.waitForLoadState('networkidle');
    const gone = () => p.waitForFunction(() => !document.querySelector('dialog.big-logo'), null, { timeout: 5000 }).then(() => true, () => false);
    await p.addScriptTag({ url: `http://localhost:${s.address().port}/guides/assets/logo.js` }); const q = await p.locator('img.logo').boundingBox(), before = (await p.screenshot()).toString('base64');
    await p.locator('img.logo').tap(); await p.waitForFunction(() => document.querySelector('dialog.big-logo img')?.complete); await p.waitForTimeout(150); const r = await p.locator('dialog.big-logo img').boundingBox(), after = (await p.screenshot()).toString('base64');
    ok(r.width >= 260 && r.x >= 0 && r.y >= 0 && r.x + r.width <= w && r.y + r.height <= h && Math.abs(r.x + r.width / 2 - w / 2) < 2, `${at}: big, ${Math.round(r.width)} px, whole and in the middle`);
    await p.touchscreen.tap(w - 8, h - 8); ok(await gone(), `${at}: a tap beside it closes it`); await p.locator('img.logo').tap(); await p.locator('dialog.big-logo img').tap(); ok(await gone(), `${at}: a tap on it closes it`);
    if (show) pics.push([before, q, h], [after]); await p.close();
  }
  const p = await b.newPage({ viewport: { width: 1000, height: 800 }, deviceScaleFactor: 2 }), t = ['Guide page: tap the logo', 'It shows big. A tap closes it', 'Cheat sheet: tap the logo', 'The same'];
  await p.setContent(`<style>body{margin:0;padding:24px;background:#d9d9d6;font:700 21px sans-serif;width:804px;display:grid;grid-template-columns:390px 390px;gap:20px 24px}div{position:relative}img{width:390px;border-radius:14px;display:block;margin-top:8px}i{position:absolute;border:4px solid #e0218a;border-radius:50%}</style>${pics.map(([x, q], n) => `<div>${t[n]}<img src="data:image/png;base64,${x}">${q ? `<i style="left:${q.x - 9}px;bottom:${pics[n][2] - q.y - q.height - 9}px;width:${q.width + 10}px;height:${q.height + 10}px"></i>` : ''}</div>`).join('')}`);
  await p.evaluate(() => Promise.all([...document.images].map(i => i.decode()))); await p.setViewportSize({ width: 852, height: await p.evaluate(() => document.body.scrollHeight) }); await p.screenshot({ path: out }); await b.close(); s.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
