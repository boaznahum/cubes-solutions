// A page while it plays: a picture every EVERY ms, OUT-1.png, OUT-2.png ... The words take no time, the turns do.   NODE_PATH=$(npm root -g) node test/film.cjs OUT 'ready=p01&step=2.1' [PAGES_ON 2] [HOW_MANY 5] [EVERY 2500]
const { open } = require('./site.cjs'), [out, link, on = 0, many = 5, every = 2500] = process.argv.slice(2);
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 1, hasTouch: true }, { at: '#' + link });
  await p.waitForFunction(() => app.steps.length && app.at >= 0); const goal = await p.evaluate(on => { for (const k of ['sentence', 'letter', 'shortest', 'longest', 'outline', 'outlineNamed', 'firstWords', 'roll']) app.PACE[k] = 1; return app.at + on; }, +on);
  while (await p.evaluate(() => app.at) < goal) await p.evaluate(() => document.getElementById('next').click());      // the first tap ends the page, the second one goes on
  for (let i = 1; i <= +many; i++) { await p.waitForTimeout(+every); await p.screenshot({ path: `${out}-${i}.png` }); console.log(`${out}-${i}.png`, await p.evaluate(() => `${document.getElementById('title').textContent}: ${document.querySelector('#title .now')?.textContent ?? ''} ${app.busy ? 'plays' : 'done'}`), p.errors.join('; ')); }
  await site.close();
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
