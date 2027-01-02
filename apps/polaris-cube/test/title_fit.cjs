// Is the title with ten moves on one line? Its width and the room for it, in both languages, on small phones: on the page of the first star's moves and in the lesson "See it on a solved cube".   NODE_PATH=$(npm root -g) node test/title_fit.cjs
const { open } = require('./site.cjs');
(async () => {
  const site = await open(''); let bad = 0;
  await Promise.all([[320, 568], [360, 640], [390, 664]].map(async ([width, height]) => {
    const p = await site.page({ viewport: { width, height }, hasTouch: true }, { at: '#ready=p08&step=2.1' }); p.setDefaultTimeout(150000); await p.waitForSelector('#guide:not([hidden])');
    for (const where of ['the solve', 'the lesson']) {
      if (where === 'the lesson') await p.click('[data-lesson=solved]');
      for (let k = 0; k < 6 && await p.evaluate(() => app.steps[app.at].sequence?.length !== 10); k++) { const was = await p.evaluate(() => app.at); for (let i = 0; i < 300 && await p.evaluate(w => app.at === w, was); i++) { await p.evaluate(() => document.getElementById('next').click()); await p.waitForTimeout(150); } }
      for (const n of [1, 2]) {
        const [w, room, size, cls, lang] = await p.evaluate(() => { const h = document.getElementById('title'), g = document.createRange(); g.selectNodeContents(h); return [g.getBoundingClientRect().width, h.getBoundingClientRect().width, getComputedStyle(h).fontSize, h.className, document.documentElement.lang]; }), ok = w <= room && cls.includes('moves'); if (!ok) bad++;
        console.log(`${ok ? 'ok   ' : 'WRONG'} ${width} ${lang}, ${where}: ${Math.round(w)} of ${Math.round(room)} points, letters ${size}, ${cls}`); await p.click('#lang2'); await p.waitForTimeout(300);
      }
    }
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(1); });
