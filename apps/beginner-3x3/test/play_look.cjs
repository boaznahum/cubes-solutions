// Pictures of "Play with the cube" (#279): the pencil, the page, a layer under the finger, looked round, the page after Back; phones upright, small and on its side, English and Hebrew.   NODE_PATH=$(npm root -g) node test/play_look.cjs OUTDIR [live]
const { open, ready, next } = require('./site.cjs'), path = require('path'), out = process.argv[2];
(async () => {
  const site = await open(process.argv[3]);
  for (const [w, h, lang, colorScheme] of [[390, 760, 'en', 'light'], [320, 568, 'he', 'light'], [320, 568, 'en', 'dark'], [667, 331, 'en', 'light'], [667, 331, 'he', 'dark']]) {
    const p = await site.page('', { viewport: { width: w, height: h }, hasTouch: true, isMobile: true, deviceScaleFactor: 2, colorScheme }), shot = n => p.screenshot({ path: path.join(out, `${w}-${lang}-${n}.png`) });
    if (lang === 'he') await p.click('#lang'); await shot('0-first'); await ready(p, 5); await p.click('#sound'); for (let i = 0; i < 9; i++) await next(p); await p.waitForTimeout(1500); await shot('1-pencil');
    await p.click('#playBtn'); await p.waitForTimeout(400); await shot('2-play'); const tap = t => p.locator('#play .moves button').filter({ hasText: new RegExp(`^${t}$`) }).click();
    for (const m of ['R', 'U', "R'"]) await tap(m); await p.waitForTimeout(900); const b = await p.locator('#play canvas').boundingBox(); await p.mouse.move(b.x + 6, b.y + b.height - 8); await p.mouse.down(); await p.mouse.move(b.x + 70, b.y + b.height - 40, { steps: 4 }); await p.mouse.up(); await p.waitForTimeout(300); await shot('3-round');
    await p.click('#play .more'); await p.click('#play .front'); await p.mouse.move(b.x + b.width / 2 - 20, b.y + b.height / 2 - 15); await p.mouse.down(); await p.mouse.move(b.x + b.width / 2 - 60, b.y + b.height / 2 - 35, { steps: 5 }); await p.waitForTimeout(300); await shot('4-finger'); await p.mouse.up(); await p.waitForTimeout(400);
    await p.click('#play .back'); await p.waitForTimeout(500); await shot('5-asks'); await p.click('#playedYes'); await p.waitForTimeout(1500); await shot('6-goes-on'); if (p.errors.length) console.log('WRONG', w, lang, p.errors);
  }
  await site.close();
})().catch(e => { console.error(e); process.exit(1); });
