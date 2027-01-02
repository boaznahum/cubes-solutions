// Pictures of the Tutorial and its lessons, to look at: each page at its end, two screens, both languages.   NODE_PATH=$(npm root -g) node test/look_lessons.cjs FOLDER
const { open } = require('./site.cjs'), { devices } = require('playwright'), out = process.argv[2];
(async () => {
  const site = await open(''), jobs = [];
  for (const [w, h, he] of [[390, 664, false], [320, 568, true]]) jobs.push((async () => {
    const p = await site.page('', { ...devices['iPhone 13'], viewport: { width: w, height: h }, deviceScaleFactor: 1 }), name = `${w}${he ? 'he' : ''}`, shots = []; if (he) await p.click('#lang');
    const shot = async n => { await p.screenshot({ path: `${out}/${name}-${String(shots.length).padStart(2, '0')}-${n}.png` }); shots.push(n); };
    await shot('first'); await p.click('#learn'); await shot('tutorial'); await p.evaluate(() => localStorage.setItem('2x2x3-pace', JSON.stringify({ time: Date.now(), pace: 'fast' }))); await p.reload(); await p.waitForFunction(() => document.getElementById('learn').onclick);
    for (const id of ['puzzle.corners', 'puzzle.centres', 'puzzle.plan', 'moves.letters', 'moves.L', 'moves.y', 'moves.row', 'steps.1', 'steps.2', 'places.yes', 'places.no', 'broken.two', 'broken.first', 'broken.keep', 'broken.back']) {
      await p.evaluate(h => { location.hash = h; }, '#learn=' + id); await p.waitForSelector('#guide:not([hidden])'); if (!shots.includes('puzzle.corners')) await p.click('#sound'); await p.waitForTimeout(300);
      await p.waitForFunction(() => document.getElementById('pause').getAttribute('aria-label') !== (document.documentElement.lang === 'he' ? 'השהיה' : 'Pause') && /calls/.test(document.getElementById('next').className) || document.getElementById('next').disabled, null, { timeout: 40000 }).catch(() => console.log('no end', name, id)); await shot(id);
    }
    for (const n of [1, 2, 3]) { await p.evaluate(h => { location.hash = h; }, '#ready=c08&step=' + n); await p.waitForTimeout(1500); await shot('step' + n); }
  })());
  await Promise.all(jobs); await site.close();
})();
