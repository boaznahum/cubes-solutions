// A short look at the page on the site, on four screens: does it open, does a ready cube turn, is nothing wider or longer than the screen, does a reload keep the place?
//   NODE_PATH=$(npm root -g) node test/live.cjs [here]      here: this checkout and not the site
const { open, ready } = require('./site.cjs'), here = process.argv.includes('here'), SCREENS = [['phone', 390, 664], ['small, dark', 320, 568, { colorScheme: 'dark' }], ['on its side', 667, 375], ['computer', 1280, 800, { isMobile: false, hasTouch: false }]];
(async () => {
  const app = await open(here ? '' : 'live'); let bad = 0; console.log(app.url);
  await Promise.all(SCREENS.map(async ([name, w, h, o]) => { const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${name}: ${what}`); if (!is) bad++; }; try {
    const p = await app.page(w, h, o), over = () => p.evaluate(() => [document.documentElement.scrollWidth - innerWidth, document.documentElement.scrollHeight - innerHeight]);
    ok((await over())[0] <= 0, 'the first screen is not too wide'); await p.click('#choose'); await p.locator('#list button').first().click(); await p.waitForSelector('#guide:not([hidden])'); const o2 = await over(); ok(o2[0] <= 0 && o2[1] <= 0, `the guiding is on one screen ${o2}`);
    const picture = () => p.evaluate(() => { const c = document.getElementById('cube'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let s = 0, n = 0; for (let i = 0; i < d.length; i += 4) { if (d[i + 3]) n++; s = (s * 31 + d[i]) >>> 0; } return [n / (d.length / 4), s]; });
    while (!await p.locator('#moves span').count()) await p.click('#next'); const before = await picture(); ok(before[0] > .15, 'there is a cube'); await p.click('#next'); await p.waitForSelector('#moves .was', { timeout: 20000 }); ok((await picture())[1] !== before[1], 'Next turns it');
    await p.click('#pause'); await p.waitForTimeout(2500); const at = await p.evaluate(() => location.hash); await p.reload(); await ready(p); await p.waitForSelector('#guide:not([hidden])'); ok(await p.evaluate(() => location.hash) === at, 'a reload keeps the place'); if (name === 'phone') { await p.goto('about:blank'); await p.goto(app.url + '#learn=moves&step=Up'); await p.waitForSelector('#guide:not([hidden])'); ok((await p.textContent('#title')).startsWith("U':"), 'a link opens a lesson'); } ok(!p.errors.length, `no error ${p.errors}`);
  } catch (e) { ok(false, e.message.split('\n')[0]); } }));
  await app.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
