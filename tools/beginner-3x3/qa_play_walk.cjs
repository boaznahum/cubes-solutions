/* The QA's walk through "Play with the cube" of the 3x3 app (#279): guiding, pencil, a turn, Back, reload, Yes and No, English at 390 and Hebrew at 320, with a screenshot of each page.
 * NODE_PATH=$(npm root -g) node tools/beginner-3x3/qa_play_walk.cjs OUTDIR     (prints the sections seen at each point, and the page errors)
 */
const { open, ready, next } = require('../../apps/beginner-3x3/test/site.cjs'), { devices } = require('playwright');
const S = process.argv[2];
(async () => {
  const s = await open(); const shot = (p, n) => p.screenshot({ path: `${S}/${n}.png` });
  const w = p => p.waitForTimeout(900);
  const vis = p => p.evaluate(() => [...document.querySelectorAll('section')].filter(e => !e.hidden).map(e => e.id).join(','));
  const txt = (p, q) => p.locator(q).innerText().catch(e => 'ERR');
  for (const [lang, vp] of [['en', { width: 390, height: 760 }], ['he', { width: 320, height: 568 }]]) {
    const p = await s.page('', { ...devices['iPhone 13'], viewport: vp, deviceScaleFactor: 1 });
    if (lang === 'he') { await p.click('#lang, [data-lang], button:has-text("עב")'); await w(p); }
    await shot(p, lang + '-1home'); await p.click('#turnIt'); await w(p); await shot(p, lang + '-2play');
    console.log(lang, 'play', await vis(p));
    await p.goBack(); await w(p); console.log('after phone back', await vis(p));
    await ready(p, 0); await w(p); for (let i = 0; i < 4; i++) await next(p); await w(p); await shot(p, lang + '-3guide');
    const t0 = await txt(p, '#title');
    await p.click('#playBtn'); await w(p); await p.locator('#play button').getByText('R', { exact: true }).click(); await w(p); await shot(p, lang + '-4played');
    await p.goBack(); await w(p); await shot(p, lang + '-5question'); console.log(await vis(p), '|', await txt(p, '#playedWhat'));
    await p.reload(); await p.waitForTimeout(3000); console.log('reload on question ->', await vis(p), await txt(p, '#title'), 'was', t0);
    if (await p.locator('#play').isVisible()) { await p.goBack(); await w(p); console.log('Back ->', await vis(p), await txt(p, '#playedWhat')); await p.click('#playedYes'); await p.waitForTimeout(3000); console.log('Yes ->', await vis(p), await txt(p, '#title')); await shot(p, lang + '-7yes'); }
    if (!await p.locator('#playBtn').isVisible()) { console.log('no guide after reload'); await shot(p, lang + '-6reload'); }
    else { await p.click('#playBtn'); await w(p); await p.locator('#play button').getByText('F', { exact: true }).click(); await w(p); await p.reload(); await p.waitForTimeout(3000); console.log('reload in play ->', await vis(p), await p.evaluate(() => !document.getElementById('play').hidden)); await shot(p, lang + '-6reload'); 
      await p.goBack(); await w(p); console.log(await vis(p), await txt(p, '#playedWhat')); if (await p.locator('#playedNo').isVisible()) { await p.click('#playedNo'); await w(p); console.log('No ->', await vis(p), await txt(p, '#title')); } }
    console.log('errors', p.errors);
  }
  await s.close();
})();
