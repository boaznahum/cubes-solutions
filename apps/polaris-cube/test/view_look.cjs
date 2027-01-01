// One page of Step 3 seen from other points of view, to choose one (#227).   NODE_PATH=$(npm root -g) node test/view_look.cjs OUTDIR NAME 'ready=p09&step=3.1' YAW,PITCH [half]      half: in the middle of the first turn. One view a run; run some side by side.
const { open } = require('./site.cjs'), [out, name, link, view, half] = process.argv.slice(2), [yaw, pitch] = view.split(',').map(Number);
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 1, hasTouch: true }, { at: '' });
  await p.evaluate(async ([v, slow]) => { Object.assign((await import('./src/draw.js')).VIEW3, v); Object.assign(app.PACE, { sentence: 1, letter: 0, shortest: 1, longest: 1, beforeMoves: 1, outline: 1, outlineNamed: 1, arrow: 1, turn: slow ? 20000 : 1, wholeTurn: 1, openTurn: 1, afterTurn: 1, firstWords: 1, roll: 1, nextPage: 600000 }); }, [{ yaw, pitch }, half]);
  await p.evaluate(l => { location.hash = l; }, link); await p.waitForFunction(() => app.steps.length); if (half) { await p.evaluate(() => app.go(app.steps.findIndex((s, i) => i > app.at && s.sequence))); await p.waitForFunction(() => app.drawing.moving, null, { timeout: 30000 }); await p.waitForTimeout(9000); } else await p.waitForTimeout(3500);
  await p.locator('#cubebox').screenshot({ path: `${out}/view-${name}.png` }); console.log(name, view, p.errors.join('; ') || 'ok'); await site.close();
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
