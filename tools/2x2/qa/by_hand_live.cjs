// The cube of the six photos (2026-12-27) entered by hand on the live site (#189), in English and Hebrew, up to the first page of the guiding.
//   NODE_PATH=$(npm root -g) node tools/2x2/qa/by_hand_live.cjs OUTDIR      (a picture of "Is this your cube?" in OUTDIR)
const { chromium } = require('playwright'), app = '../../../apps/2x2/', out = process.argv[2];
(async () => {
  const T = require(app + 'test/hand_cube.cjs').real(await import(app + 'src/cube.js')), { SIDES } = await import(app + 'src/hand.js'), b = await chromium.launch(); let bad = 0;
  await Promise.all(['en', 'he'].map(async l => {
    const p = await b.newPage({ viewport: { width: 390, height: 780 }, isMobile: true, hasTouch: true }), errors = []; p.on('pageerror', e => errors.push(e.message)); p.setDefaultTimeout(15000);
    await p.goto('https://boaznahum.github.io/cubes-solutions/apps/2x2/'); if (l === 'he') { await p.click('#lang'); await p.waitForSelector('html[lang=he]', { state: 'attached' }); } await p.click('#byHand');
    for (const s of SIDES) { for (const [id] of s.cells) { await p.click(`#hand [data-key=colour${T[id]}]`); await p.click(`#hand .face [data-key=${id}]`); } await p.click('#hand [data-do=on]'); }
    await p.waitForSelector('#check:not([hidden])'); const warn = (await p.textContent('#warn')).trim(); await p.screenshot({ path: `${out}/${l}.png` });
    await p.locator('#check button', { hasText: l === 'he' ? 'כן' : 'Yes' }).click(); await p.waitForSelector('#check', { state: 'hidden' }); await p.waitForTimeout(1500);
    const ok = !warn && !errors.length; bad += !ok; console.log(ok ? 'ok   ' : 'WRONG', l, await p.textContent('#version'), warn, errors.join(' '), '|', (await p.evaluate(() => document.body.innerText)).replace(/\s+/g, ' ').slice(0, 170));
  }));
  await b.close(); process.exit(bad ? 1 : 0);
})();
