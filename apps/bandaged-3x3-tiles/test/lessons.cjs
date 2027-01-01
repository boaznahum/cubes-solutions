// The Tutorial in a browser (#250): every button of it opens its page; every page of every lesson has room, on six screens, in both languages; a lesson plays to its end; Back leads to the Tutorial; a lesson never goes into "My cubes".   NODE_PATH=$(npm root -g) node test/lessons.cjs [OUT folder for pictures]
const { open } = require('./site.cjs'), out = process.argv[2];
const QUICK = { sentence: 60, letter: 0, shortest: 60, beforeMoves: 30, nextPage: 30, turn: 60, halfTurn: 60, afterTurn: 10, firstWords: 10, outlineNamed: 20, arrow: 20, roll: 10, flash: 20, autoBreak: 40, autoTurn: 0, autoLook: 40 };
(async () => {
  const app = await open(); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${what}`); if (!is) bad++; };
  const tutorial = async (w, h, he) => { const p = await app.page(w, h); if (he) await p.click('#lang'); await p.click('#tutorialLink'); return p; }, quick = p => p.evaluate(async t => Object.assign((await import('./src/pace.js')).PACE, t), QUICK);
  const rests = p => p.waitForFunction(() => ['Repeat', 'שוב'].includes(document.getElementById('pause').title), null, { polling: 20, timeout: 30000 });
  await Promise.all([...[[390, 664], [375, 553], [360, 640], [320, 568], [667, 375], [1280, 800]].flatMap(([w, h]) => [false, true].map(he => async () => {      // room for every sentence
    const p = await tutorial(w, h, he), on = `${w} x ${h} ${he ? 'he' : 'en'}`; if (out) await p.screenshot({ path: `${out}/tutorial-${w}-${he ? 'he' : 'en'}.png`, fullPage: true });
    const wide = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); await p.click('#tutorial .part'); await p.waitForSelector('#guide:not([hidden])'); await p.click('#pause');
    const wrong = await p.evaluate(async lang => {
      const [{ engine }, { page }, { solvedFrom, GUIDE }, { LESSONS, lesson }] = await Promise.all(['engine', 'guide', 'solved', 'lesson'].map(m => import(`./src/${m}.js`))), $ = id => document.getElementById(id), solved = solvedFrom(await (await fetch(GUIDE + 'cube.json')).json()), E = engine(solved), wrong = []; $('moves').textContent = '';
      // (a page with four sentences or more rolls: the first ones may be gone when the last one comes)
      for (const n of LESSONS) for (const q of lesson(n, E, solved)) {
        const { title, lines, then } = page(q, lang); $('title').textContent = title; if ($('title').offsetHeight > 1.7 * parseFloat(getComputedStyle($('title')).fontSize)) wrong.push('two lines: ' + title);
        for (const l of [lines, then]) { $('told').replaceChildren(...l.map(([, t]) => Object.assign(document.createElement('p'), { textContent: t }))); const c = $('told').children, d = Math.round(c[c.length - 1].getBoundingClientRect().bottom - c[0].getBoundingClientRect().top - $('told').clientHeight); if (d > 0 && l.length < 4) wrong.push(`${n} ${q.id}: ${d} too high`); }
      }
      return wrong;
    }, he ? 'he' : 'en'); ok(wide <= 0 && !wrong.length, `${on}: every sentence has room${wrong.map(t => '\n   ' + t).join('')}`); ok(!p.errors.length, `${on}: no error ${p.errors}`);
  })), async () => {      // every button
    const p = await tutorial(390, 664), links = await p.$$eval('#tutorial a', l => l.map(a => [a.getAttribute('href'), a.textContent])), titles = new Set(); await quick(p);
    for (const [i, [href, name]] of links.entries()) {
      await p.locator('#tutorial a').nth(i).click(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(60); const q = new URLSearchParams(href.slice(1)), [title, hash, lost, he] = await p.evaluate(() => [document.getElementById('title').textContent, location.hash, document.getElementById('lostBtn').offsetWidth > 0, document.documentElement.scrollWidth > innerWidth]);
      const good = q.has('learn') ? hash.startsWith(href.split('&')[0]) && (!q.has('step') || hash === href) && !lost : q.get('step').includes('.') ? title.includes(q.get('step')) : title.toLowerCase().includes(`step ${q.get('step')}`); ok(good && !he, `"${name}" opens ${title}`); titles.add(title);
      await p.click('#out'); if (await p.isHidden('#tutorial')) { ok(false, `"${name}": Back does not lead to the Tutorial`); await p.click('#tutorialLink'); }
    }
    ok(titles.size > links.length - 3, `${links.length} buttons, ${titles.size} pages`); await p.click('#tutorialBack'); await p.click('#mine'); ok(await p.locator('#mineList > *').count() <= 5, '"My cubes" opens'); ok(!p.errors.length, `no error ${p.errors}`);
  }, ...['puzzle', 'shape', 'loop', 'circle'].map(n => async () => {      // a lesson from its first page to its last
    const p = await tutorial(390, 664); await quick(p); await p.click(`#tutorial a[href="#learn=${n}"]`); const seen = [];
    for (let k = 0; k < 20; k++) { await rests(p); seen.push(await p.textContent('#title')); if (out) await p.screenshot({ path: `${out}/${n}-${k + 1}.png` }); if (await p.isDisabled('#next')) break; await p.click('#next'); await p.waitForTimeout(40); }
    const [a, b] = (await p.textContent('#count')).split('/'); ok(a === b && +b === seen.length, `${n}: ${seen.length} pages, to the end`); await p.click('#again'); await rests(p); ok((await p.textContent('#count')).startsWith('1/'), `${n}: Start again`);
    if (n === 'loop') { await p.reload(); await p.waitForSelector('#guide:not([hidden])'); ok((await p.textContent('#count')).startsWith('1/'), 'after a reload the lesson is there'); await p.click('#lang2'); ok(/[א-ת]/.test(await p.textContent('#title')), 'and in Hebrew'); await p.click('#restart'); await p.click('#mine'); ok(await p.locator('#mineList > *').count() === 0, 'a lesson is not in "My cubes"'); }
    ok(!p.errors.length, `${n}: no error ${p.errors}`);
  })].map(f => f().catch(e => ok(false, e.message.slice(0, 300)))));
  await app.close(); process.exit(bad ? 1 : 0);
})();
