// "Scramble a cube": the moves, the whole cube and "Start" are on the screen without scrolling, upright and sideways, in both languages.
//   NODE_PATH=$(npm root -g) node test/scramble.cjs [live]
const { open } = require('./site.cjs');
(async () => {
  const s = await open(process.argv[2]); let bad = 0;
  await Promise.all([[320, 568], [375, 547], [390, 664], [664, 390], [667, 331], [844, 390], [1200, 800]].map(async ([width, height]) => {
    for (const he of [false, true]) {
      const p = await s.page('', { viewport: { width, height }, hasTouch: true }); if (he) { await p.click('#lang:visible, .crumb .lang:visible'); await p.waitForTimeout(150); } await p.click('#scramble'); await p.waitForTimeout(300);
      const out = await p.evaluate(() => [...document.querySelectorAll('#mix > *, #mix button')].filter(e => { const r = e.getBoundingClientRect(); return r.top < 0 || r.left < 0 || r.bottom > innerHeight + 1 || r.right > innerWidth + 1; }).map(e => e.id || e.className || e.tagName)), w = await p.evaluate(() => document.querySelector('#mixCube').getBoundingClientRect().width);
      const ok = !out.length && w > 110 && !p.errors.length; if (!ok) bad++; console.log(`${ok ? 'ok' : 'WRONG'}: ${width} x ${height}${he ? ', Hebrew' : ''}: the cube ${Math.round(w)} wide${out.length ? `, not on the screen: ${out.join(', ')}` : ''} ${p.errors.join()}`); await p.context().close();
    }
  }));
  await s.close(); console.log(bad ? `WRONG: ${bad}` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.log(e); process.exit(1); });
