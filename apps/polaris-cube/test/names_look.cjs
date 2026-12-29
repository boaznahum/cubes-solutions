// Pictures of what #217 brought: the chart of the moves, one with its arrow, the goal of Step 1, the next corner, the stars; and what goes wrong in the page.
//   NODE_PATH=$(npm root -g) node test/names_look.cjs OUTDIR [he] [390x664 | 320x568 | 844x390]
const { open } = require('./site.cjs'), out = process.argv[2], he = process.argv.includes('he'), [width, height] = (process.argv.find(a => /^\d+x\d+$/.test(a)) || '390x664').split('x').map(Number);
(async () => {
  let k = 0; const site = await open(''), p = await site.page({ viewport: { width, height }, deviceScaleFactor: 1, hasTouch: true }, { at: '' });
  if (he) await p.click('#lang'); await p.evaluate(() => Object.assign(app.PACE, { sentence: 1, letter: 0, shortest: 1, longest: 1, beforeMoves: 1, outline: 1, outlineNamed: 1, arrow: 1, turn: 1, wholeTurn: 1, openTurn: 1, afterTurn: 1, firstWords: 1, roll: 1, nextPage: 600000 }));
  await p.click('#choose'); await p.click('#list button:nth-child(1)'); const wanted = (process.env.PAGES || 'Which side is the front?|Four corners have a name|The names of the moves|Capital or small letter|Half the puzzle turns|A simple cube|The goal of Step 1|Which corner comes next?|Which corner is next?|R').split('|'), shot = n => p.screenshot({ path: `${out}/${width}${he ? 'he' : ''}-${n}.png` });
  for (let i = 0; i < 40 && wanted.length; i++) { await p.waitForFunction(n => app.at === n && !app.busy, i, { timeout: 60000 }); const t = await p.evaluate(() => app.steps[app.at].title); if (t === wanted[0]) { await p.waitForTimeout(200); await shot(String.fromCharCode(97 + k++)); wanted.shift(); } if (wanted.length) await p.click('#next'); }
  await p.click('#skip'); await p.waitForFunction(() => !app.busy, null, { timeout: 60000 }); await p.waitForTimeout(200); await shot('y');
  await p.click('#movesBtn'); await p.waitForTimeout(300); await shot('z-button'); await p.click('#chart'); const closed = await p.locator('#chart').isHidden(); console.log(width, he ? 'he' : 'en', 'errors:', p.errors.join('; ') || 'none', 'closes:', closed, 'not reached:', wanted.join() || 'none'); await site.close();
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
