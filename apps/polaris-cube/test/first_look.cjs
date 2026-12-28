// Pictures to look at: the first screen and the menu's "About" (390 English, 320 Hebrew), and the two lists of apps.   NODE_PATH=$(npm root -g) node test/first_look.cjs OUTDIR
const { serve } = require('./site.cjs'), { chromium } = require('playwright'), path = require('path'), root = path.join(__dirname, '../../..'), out = process.argv[2];
if (!out) { console.error('OUTDIR is missing'); process.exit(2); }
(async () => {
  const { server, url } = await serve(() => root), b = await chromium.launch(); let bad = 0;
  const shot = async (width, he) => {
    const p = await (await b.newContext({ viewport: { width, height: 640 } })).newPage(), to = n => path.join(out, `${n}-${width}${he ? '-he' : ''}.png`); p.on('pageerror', e => { bad++; console.log('WRONG', e.message); });
    await p.goto(url); await p.waitForFunction(() => globalThis.app); if (he) await p.click('#lang'); await p.waitForTimeout(800); await p.screenshot({ path: to('first') });
    await p.click('#menuBtn'); await p.waitForTimeout(400); await p.locator('button, summary, a').filter({ hasText: /^(About|על האפליקציה)/ }).first().click(); await p.waitForTimeout(400); await p.screenshot({ path: to('about') });
  };
  await Promise.all([shot(390, false), shot(320, true)]);
  const p = await (await b.newContext({ viewport: { width: 390, height: 700 } })).newPage();
  for (const [f, n] of [['../index.html', 'apps'], ['../../guides/index.html', 'guides']]) { await p.goto(url + f); await p.waitForTimeout(300); await p.screenshot({ path: path.join(out, `list-${n}.png`) }); }
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
