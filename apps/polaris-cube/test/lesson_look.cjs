// Pictures of the first screen, of every page of two lessons (the puzzle, the wrong corner) and of Step 2 with their buttons, to look at, on three screens.
//   NODE_PATH=$(npm root -g) node test/lesson_look.cjs DIR [390x664 | 320x568he | 844x390]      without a screen: all three, one after the other
const { open } = require('./site.cjs'), fs = require('fs'), [out, only] = process.argv.slice(2); if (!out) { console.error('Where to? node test/lesson_look.cjs DIR'); process.exit(2); } fs.mkdirSync(out, { recursive: true });
(async () => {
  const site = await open(''); let bad = 0;
  for (const size of ['390x664', '320x568he', '844x390'].filter(x => !only || x === only)) {
    const [width, height] = size.split('x').map(v => parseInt(v, 10)), p = await site.page({ viewport: { width, height } }, { at: '' }); let n = 0;
    const shot = async () => { await p.waitForTimeout(80); await p.screenshot({ path: `${out}/${size}-${String(n++).padStart(2, '0')}.png` }); }, rest = () => p.waitForFunction(() => !app.busy, null, { timeout: 60000 }), next = async () => { await p.click('#next'); await rest(); };
    const pages = async () => { for (;;) { await rest(); await shot(); if (await p.evaluate(() => app.steps[app.at].last)) return; await next(); } };
    if (size.endsWith('he')) await p.click('#lang'); await shot(); await p.evaluate(() => { Object.assign(app.PACE, { sentence: 1, letter: 0, shortest: 1, longest: 1, beforeMoves: 1, outline: 1, outlineNamed: 1, arrow: 1, turn: 1, wholeTurn: 1, openTurn: 1, afterTurn: 1, firstWords: 1, roll: 1, nextPage: 600000 }); });
    await p.click('#tutorialLink'); await p.click('#puzzle'); await pages(); await p.click('#lessonBack'); await p.click('#step2'); await rest(); await next(); await next(); await shot(); await p.click('[data-lesson=wrong]'); await pages();
    if (p.errors.length) { bad++; console.log(`WRONG ${size}: ${p.errors.join('; ')}`); } else console.log(`ok    ${size}: ${n} pictures`); await p.context().close();
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
