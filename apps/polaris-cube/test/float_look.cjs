// A hidden face beside the cube, large, with the middle of its star marked, for the eye:   NODE_PATH=$(npm root -g) node test/float_look.cjs OUT.png [NUMBER: which ready cube] [PAGE] [FACE: L B D]
const { open } = require('./site.cjs'), [out, n = 6, page = 36, face = 'L'] = process.argv.slice(2);
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 2 }, { at: '' }); await p.click('#choose'); await p.click(`#list button:nth-child(${n})`); await p.waitForTimeout(500);
  await p.evaluate(() => { Object.assign(app.PACE, { sentence: 1, letter: 0, shortest: 1, longest: 1, beforeMoves: 1, outline: 1, outlineNamed: 1, arrow: 1, turn: 1, wholeTurn: 1, openTurn: 1, afterTurn: 1, firstWords: 1, roll: 1, nextPage: 600000 }); });
  while (await p.evaluate(() => app.at) < page - 1) { await p.waitForFunction(() => !app.busy); const far = await p.evaluate(n => app.steps.findIndex((s, k) => k > app.at && s.intro) , page), skip = far > 0 && far < page; await p.click(skip ? '#skip' : '#next'); await p.waitForTimeout(100); }
  await p.waitForFunction(() => !app.busy); await p.waitForTimeout(300);
  const box = await p.evaluate(f => { const d = app.drawing, e = d.floats.find(x => x.f === f), r = d.el.getBoundingClientRect(), k = r.width / d.el.width; const m = document.createElement('i'); m.style.cssText = `position:fixed;width:2px;height:2px;background:#f0f;left:${r.left + e.x * k - 1}px;top:${r.top + e.y * k - 1}px`; document.body.append(m); return { x: r.left + e.x * k - 50, y: r.top + e.y * k - 50, width: 100, height: 100 }; }, face);
  box.x = Math.max(0, box.x); await p.screenshot({ path: out, clip: box }); await site.close(); process.exit(0);
})();
