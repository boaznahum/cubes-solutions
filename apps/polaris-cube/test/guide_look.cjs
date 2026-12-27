// Pictures of every screen of the guiding, for the eye, no test:   NODE_PATH=$(npm root -g) node test/guide_look.cjs OUTDIR [he] [advanced] [NUMBER: which ready cube] [stars: only from Step 2 on] [390x664 | 320x568 | 844x390 ...]
const path = require('path'), { open } = require('./site.cjs'), args = process.argv.slice(3), [width, height] = (args.find(a => /^\d+x\d+$/.test(a)) || '390x664').split('x').map(Number);
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width, height }, deviceScaleFactor: 1, hasTouch: true }, { at: '' }), shot = n => p.screenshot({ path: path.join(process.argv[2], `${n}.png`) });
  if (args.includes('he')) await p.click('#lang'); await shot('0-begin'); await p.click('#scramble'); await shot('0-mix'); await p.click('#mixBack'); await p.click('#choose'); await p.waitForSelector('#list button'); await shot('0-bank');
  await p.evaluate(() => { Object.assign(app.PACE, { sentence: 1, letter: 0, shortest: 1, longest: 1, beforeMoves: 1, outline: 1, arrow: 1, turn: 1, wholeTurn: 1, openTurn: 1, afterTurn: 1, firstWords: 1, roll: 1, nextPage: 600000 }); });
  const k = +(args.find(a => /^\d+$/.test(a)) || 3); await p.click(`#list button:nth-child(${k})`); if (args.includes('advanced')) await p.click('[data-way=advanced]');
  if (args.includes('stars')) for (let k = 0; k < 2; k++) { await p.waitForFunction(() => !app.busy, null, { timeout: 60000 }); await p.click('#skip'); await p.waitForTimeout(300); }
  for (let i = await p.evaluate(() => app.at); ; i++) { await p.waitForFunction(n => app.at === n && !app.busy, i, { timeout: 60000 }); await p.waitForTimeout(150); await shot(String(i + 1).padStart(2, '0')); if (await p.evaluate(() => app.at === app.steps.length - 1)) break; await p.click('#next'); }
  await p.click('#lostBtn'); await shot('9-lost'); console.log(p.errors.join('\n') || 'no error'); await site.close();
})().catch(e => { console.error(e); process.exit(2); });
