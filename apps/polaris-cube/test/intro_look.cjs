// The introduction as a reader sees it: a picture of each page from FROM to TO at its first arrow and at its end.   NODE_PATH=$(npm root -g) node test/intro_look.cjs OUTDIR FROM TO [390x664] [he]
const { open } = require('./site.cjs'), [out, from, to, size = '390x664', he] = process.argv.slice(2), [width, height] = size.split('x').map(Number);
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width, height }, deviceScaleFactor: 1, hasTouch: true }, { at: '', before: q => q.addInitScript(h => { try { if (h) localStorage.setItem('polaris-guided-lang', 'he'); } catch {} }, he) });
  await p.evaluate(() => { Object.assign(app.PACE, { sentence: 1, letter: 0, shortest: 1, longest: 1, beforeMoves: 1, outline: 1, outlineNamed: 1, arrow: 1, turn: 1, wholeTurn: 1, openTurn: 1, afterTurn: 1, firstWords: 1, roll: 1, nextPage: 600000 }); location.hash = 'ready=p01'; }); await p.waitForFunction(() => app.steps.length && !app.busy);
  for (let i = +from; i <= +to; i++) {
    const s = await p.evaluate(i => { const s = app.steps[i]; return s && { title: (s.sequence || [s.title]).join(' '), stage: s.stage, aim: s.acts.some(a => a.aim), text: s.acts.map(a => a.say || a) }; }, i); if (!s) break; console.log(i, s.stage, s.title, '|', s.text.join(' '));
    if (s.aim) { await p.evaluate(() => Object.assign(app.PACE, { shortest: 1500, longest: 1500 })); await p.evaluate(i => { app.go(i); }, i); await p.waitForFunction(() => app.drawing.arrows.length, null, { timeout: 15000 }).catch(() => {}); await p.waitForTimeout(700); await p.screenshot({ path: `${out}/intro-${String(i).padStart(2, '0')}a.png` }); await p.evaluate(() => Object.assign(app.PACE, { shortest: 1, longest: 1 })); }
    await p.evaluate(i => { app.go(i); }, i); await p.waitForFunction(() => !app.busy, null, { timeout: 40000 }); await p.waitForTimeout(150); await p.screenshot({ path: `${out}/intro-${String(i).padStart(2, '0')}.png` });
  }
  console.log(p.errors.join('; ') || 'ok'); await site.close();
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
