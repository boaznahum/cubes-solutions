// Pictures of Step 3's parts, to look at: the first page of each four, and its page of moves; 390 English Beginner, 320 Hebrew Advanced. Each time: does the small line stay on one line, and does nothing stand out of the page?
//   NODE_PATH=$(npm root -g) node test/fours_look.cjs OUTDIR
const { open } = require('./site.cjs'), out = process.argv[2]; let bad = 0;
(async () => {
  const site = await open('');
  await Promise.all([[390, false], [320, true]].map(async ([width, he]) => {
    const p = await site.page({ viewport: { width, height: width < 390 ? 568 : 780 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }, { at: '', voice: false }); if (he) await p.click('#lang');
    await p.click('#choose'); await p.waitForSelector('#list button'); await p.click('#list button'); await p.waitForFunction(() => globalThis.app && app.steps.length); if (he) await p.click('[data-way=advanced]');
    for (const k of [1, 2]) for (const which of ['Which leaf?', 'moves']) {
      const at = await p.evaluate(([k, which]) => { const i = app.steps.findIndex(s => (s.part || '').startsWith(`Part ${k} of 2`) && (which === 'moves' ? !!s.sequence : s.title === which)); if (i >= 0) app.go(i - 1); return i; }, [k, which]); if (at < 1) { bad++; console.log(`WRONG ${width}: no page for part ${k}, ${which}`); continue; }
      await p.waitForTimeout(300); await p.evaluate(i => app.go(i), at); await p.waitForTimeout(3500);      // from the page before: else the line says "Your cube must look like this now."
      const r = await p.evaluate(() => { const e = document.getElementById('part'), c = getComputedStyle(e), h = parseFloat(c.lineHeight) || 1.4 * parseFloat(c.fontSize); return { part: e.textContent, lines: Math.round(e.getBoundingClientRect().height / h), wide: document.documentElement.scrollWidth <= innerWidth, where: document.getElementById('where').textContent, says: document.getElementById('subtitle').textContent }; });
      const good = r.lines <= 1 && r.wide && /^(Part \d of 2|חלק \d מתוך 2)/.test(r.part); if (!good) bad++; console.log(good ? 'ok   ' : 'WRONG', width, JSON.stringify(r)); await p.screenshot({ path: `${out}/fours-${width}-${k}-${which === 'moves' ? 'moves' : 'which'}.png` });
    }
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})();
