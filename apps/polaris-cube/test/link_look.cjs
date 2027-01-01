// One picture of the page that a link opens (src/link.js), when it is played to its end:   NODE_PATH=$(npm root -g) node test/link_look.cjs OUT.png 'ready=p01&step=1' [NEXT: so many pages on] [he] [320x568]
const { open } = require('./site.cjs'), [out, link] = process.argv.slice(2), he = process.argv.includes('he'), on = +(process.argv.slice(4).find(a => /^\d+$/.test(a)) || 0), [width, height] = (process.argv.find(a => /^\d+x\d+$/.test(a)) || '390x664').split('x').map(Number);
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width, height }, deviceScaleFactor: 1, hasTouch: true }, { at: '#' + link }), still = () => p.waitForFunction(() => app.steps.length && !app.busy, null, { timeout: 100000 });
  await p.evaluate(() => Object.keys(app.PACE).forEach(k => { if (['sentence', 'letter', 'shortest', 'longest', 'beforeMoves', 'outline', 'outlineNamed', 'arrow', 'turn', 'wholeTurn', 'firstWords', 'roll'].includes(k)) app.PACE[k] = 1; })); await still();
  for (let i = 0; i < on; i++) { await p.click('#next'); await still(); } if (he) { await p.click('#lang2'); await p.waitForTimeout(100); await still(); }
  await p.waitForTimeout(200); await p.screenshot({ path: out }); console.log(out, p.errors.join('; ') || 'no error'); await site.close();
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
