// The first screen on phones, upright and on their side, in both languages (#208): where each part begins and ends, and pictures for the eye. The test itself is number 208 in comments.cjs.
//   NODE_PATH=$(npm root -g) node test/begin_look.cjs [OUTDIR for pictures]
const { open } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const s = await open('');
  for (const [width, height] of [[390, 664], [375, 547], [320, 568], [844, 390], [740, 360], [667, 375], [568, 320]]) await Promise.all([false, true].map(async he => {
    const p = await s.page({ viewport: { width, height }, hasTouch: true }, { at: '', voice: true }); if (he) await p.click('#lang'); await p.waitForTimeout(400);
    const parts = await p.evaluate(() => ['.crumb', '#name', '.lead', '#ways', '#mine', '#tutorialLink', '#safe'].map(q => { const b = document.querySelector(q).getBoundingClientRect(); return `${q} ${Math.round(b.top)}-${Math.round(b.bottom)}`; }).join('  '));
    console.log(`${width}x${height}${he ? ' he' : ''}: ${parts}`); if (out) await p.screenshot({ path: `${out}/begin-${width}${he ? '-he' : ''}.png` }); if (out) { await p.click('#tutorialLink'); await p.waitForTimeout(200); await p.screenshot({ path: `${out}/tutorial-${width}${he ? '-he' : ''}.png`, fullPage: true }); } await p.context().close();
  }));
  await s.close();
})().catch(e => { console.error(e); process.exit(1); });
