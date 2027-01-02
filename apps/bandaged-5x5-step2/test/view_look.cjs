// Pictures of the guiding with only the hidden faces that matter (#258, #268, #277), to look at.   NODE_PATH=$(npm root -g) node test/view_look.cjs DIR [HASH ...]      HASH: ready=c08&step=5.cross; with +3 behind it: three pages on, and it stands still just before the first turn, with the arrows
const { open } = require('./site.cjs'), path = require('path'), [dir, ...at] = process.argv.slice(2), { chromium } = require('playwright');
const HASHES = at.length ? at : ['ready=c08&step=2.1', 'ready=c08&step=3.1', 'ready=c08&step=4.1', 'ready=c08&step=5.middle.1', 'ready=c08&step=5.cross.1', 'ready=c08&step=5.twist.1', 'ready=c08&step=6a.1', 'ready=c08&step=6c.1'];
(async () => {
  const s = await open(''), b = await chromium.launch(), jobs = HASHES.flatMap(h => [[390, 664, 'en'], [320, 568, 'he']].map(l => [h, ...l]));
  const shot = async ([asked, width, height, lang]) => {
    const [hash, more] = asked.split('+');
    const c = await b.newContext({ viewport: { width, height }, deviceScaleFactor: 1, hasTouch: true, isMobile: true }), p = await c.newPage(); p.on('pageerror', e => console.log(`WRONG ${hash}: ${e.message}`));
    if (lang === 'he') await p.addInitScript(() => { try { localStorage.setItem('lang', 'he'); } catch { /* */ } });
    await p.goto(`${s.url}#${hash}`); await p.waitForSelector('#guide:not([hidden])', { timeout: 30000 }); if (lang === 'he' && !(await p.evaluate(() => document.documentElement.lang === 'he'))) await p.evaluate(() => document.getElementById('lang2').click());
    if (more === undefined) { await p.waitForTimeout(600); await p.click('#pause').catch(() => {}); await p.waitForTimeout(500); }
    else {
      await p.click('#sound'); await p.evaluate(async () => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing: { prototype: D } } = await load('draw.js'), { PACE } = await load('pace.js'); Object.assign(PACE, { sentence: 30, letter: 0, shortest: 30, longest: 30, beforeMoves: 30, outline: 30, outlineNamed: 30, soonOutline: 30, flash: 30, flashNamed: 30, turn: 30, halfTurn: 30, afterTurn: 5, arrow: 30, firstWords: 5, nextPage: 30, zoom: 30 }); const play = D.play; D.play = function (...a) { if (!window.stop1) return play.apply(this, a); window.stopped = true; return new Promise(() => {}); }; });
      for (let i = 0; i <= +more; i++) { if (i === +more) await p.evaluate(() => { window.stop1 = true; }); await p.click('#next'); if (i < +more) await p.waitForFunction(() => /Repeat|שוב/.test(document.getElementById('pause').outerHTML)); }
      await p.waitForFunction(() => window.stopped || /Repeat|שוב/.test(document.getElementById('pause').outerHTML)); await p.evaluate(async () => { const d = window.stopped; return d; }); await p.waitForTimeout(150);
    }
    console.log(hash, width, lang, JSON.stringify(await p.evaluate(() => ['cubebox', 'listbox', 'rolled'].map(i => { const r = document.getElementById(i).getBoundingClientRect(); return [i, Math.round(r.width), Math.round(r.height)]; }))));
    await p.screenshot({ path: path.join(dir, `${asked.replace(/[^a-z0-9.+]/g, '_')}_${width}_${lang}.png`) }); await c.close();
  };
  await Promise.all([0, 1, 2].map(async () => { while (jobs.length) await shot(jobs.shift()); })); await b.close(); await s.close();
})().catch(e => { console.error(e.message.slice(0, 600)); process.exit(2); });
