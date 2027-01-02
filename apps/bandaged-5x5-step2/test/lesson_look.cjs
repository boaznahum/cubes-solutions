// Pictures of all pages of the Tutorial, to look at: each just before its first turn, with the arrows, or at its end.   NODE_PATH=$(npm root -g) node test/lesson_look.cjs DIR [en|he] [width height]
const { open } = require('./site.cjs'), path = require('path'), [dir, lang = 'en', width = 390, height = 664] = process.argv.slice(2);
(async () => {
  const s = await open(''), ids = []; let n = 0;
  const part = async () => {
    const p = await s.page('', { viewport: { width: +width, height: +height }, deviceScaleFactor: 1, hasTouch: true, isMobile: true, reducedMotion: 'reduce' }); if (lang === 'he') await p.click('#lang');
    await p.evaluate(async () => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing: { prototype: D } } = await load('draw.js'), { PACE } = await load('pace.js'); for (const k of ['sentence', 'shortest', 'longest', 'beforeMoves', 'outline', 'outlineNamed', 'soonOutline', 'flash', 'flashNamed', 'turn', 'halfTurn', 'afterTurn', 'arrow', 'firstWords', 'nextPage', 'zoom']) PACE[k] = 30; PACE.letter = 0; D.play = function () { window.stopped = true; return new Promise(() => {}); }; });
    await p.evaluate(() => { location.hash = '#learn=puzzle'; }); await p.waitForSelector('#guide:not([hidden])'); await p.click('#sound');
    if (!ids.length) ids.push(...await p.evaluate(async () => { const { course, SHOWN, LESSONS } = await import(new URL('src/lesson.js', location.href.split(/[?#]/)[0]).href); return Object.keys(LESSONS).flatMap(k => Array.from({ length: 12 }, (_, i) => `${k}&step=${i + 1}`)); }));
    while (n < ids.length) { const id = ids[n++]; await p.evaluate(h => { window.stopped = false; location.hash = '#learn=' + h; }, id); await p.waitForTimeout(150); if (await p.locator('#guide').isHidden()) continue;
      await p.waitForFunction(() => window.stopped || /Repeat|שוב/.test(document.getElementById('pause').outerHTML), null, { timeout: 15000 }); await p.waitForTimeout(120); const said = await p.textContent('#rolled'); if (!said.trim() || /object|undefined/.test(said)) console.log(`WRONG ${id}: "${said}"`); await p.screenshot({ path: path.join(dir, `${id.replace('&step=', '-').replace(/-(\d)$/, '-0$1')}_${lang}.png`) }); }
    if (p.errors.length) console.log('WRONG', p.errors.join(' '));
  };
  await Promise.all([part(), part(), part()]); await s.close();
})().catch(e => { console.error(e.message.slice(0, 600)); process.exit(2); });
