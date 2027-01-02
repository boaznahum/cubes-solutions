// The live page after a push: does it open, guide and scramble, in both languages, without an error?   node test/live.cjs [FOLDER for pictures]
const { chromium } = require('playwright'), path = require('path'), out = process.argv[2], AT = 'https://boaznahum.github.io/cubes-solutions/apps/4x4/';
(async () => {
  const b = await chromium.launch(process.env.HTTPS_PROXY ? { proxy: { server: process.env.HTTPS_PROXY } } : {}), bad = [];
  for (const lang of ['en', 'he']) {
    const c = await b.newContext({ viewport: { width: 390, height: 844 } }); await c.addInitScript(l => localStorage.setItem('4x4-lang', l), lang); const p = await c.newPage();
    p.on('pageerror', e => bad.push(`${lang}: ${e.message}`)); p.on('response', r => r.status() > 399 && !/favicon/.test(r.url()) && bad.push(`${r.status()} ${r.url()}`));
    await p.goto(AT); await p.click('#scramble'); await p.waitForFunction(() => document.getElementById('mixMoves').textContent.trim()); await p.click('#mixGo'); await p.waitForFunction(() => document.getElementById('subtitle').textContent); await p.click('#next'); await p.waitForTimeout(2500);
    if (out) await p.screenshot({ path: path.join(out, `live-${lang}.png`) }); console.log(lang, await p.textContent('#version'), '|', await p.textContent('#where')); await c.close();
  }
  await b.close(); console.log(bad.join('\n') || 'no errors'); process.exit(bad.length ? 1 : 0);
})().catch(e => { console.log(e.message.split('\n')[0]); process.exit(1); });
