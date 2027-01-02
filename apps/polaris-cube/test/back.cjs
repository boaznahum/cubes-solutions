// "Back" at the top, beside "Home" (#231): one screen back, to where the cube was opened, also after a reload; and the row fits.
//   NODE_PATH=$(npm root -g) node test/back.cjs [OUTDIR for pictures]
const { discs, open } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open(''); let bad = 0; const ok = (is, what) => { console.log(is ? 'ok   ' : 'WRONG', what); if (!is) bad++; };
  const one = async (width, height, he) => {
    const p = await site.page({ viewport: { width, height }, deviceScaleFactor: 1, hasTouch: true }, { at: '' }), name = `${width}${he ? ' he' : ''}`; p.setDefaultTimeout(40000); await discs(p, site.url); await p.reload(); await p.waitForFunction(() => globalThis.app);
    const at = id => p.waitForFunction(id => !document.getElementById(id).hidden, id), shown = () => p.evaluate(() => ['begin', 'tutorial', 'library', 'bank', 'mix', 'hand', 'check', 'lost', 'guide', 'play'].filter(s => !document.getElementById(s).hidden).join()), back = async (screen, from) => { await at('guide'); await p.click('#out'); await at(screen).catch(() => {}); ok(await shown() === screen, `${name}: from ${from}: Back opens "${await shown()}"`); };
    if (he) await p.click('#lang');
    await p.click('#tutorialLink'); await p.click('#step3'); await at('guide');
    const row = await p.evaluate(() => [...document.querySelectorAll('.crumb button')].filter(b => b.offsetParent).map(b => { const r = b.getBoundingClientRect(); return [b.id, r.left, r.right, r.height]; }).sort((a, b) => a[1] - b[1]));
    ok(row.every((r, i) => r[1] >= 0 && r[2] <= width && r[3] >= 44 && (!i || r[1] >= row[i - 1][2] - 1)) && await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${name}: the row at the top fits: ${row.map(r => r[0]).join(' ')}, ${Math.round(Math.min(...row.map(r => r[1])))} to ${Math.round(Math.max(...row.map(r => r[2])))}`); if (out) await p.screenshot({ path: `${out}/back-${name.replace(' ', '-')}.png` });
    await back('tutorial', 'Tutorial'); await p.click('#step2'); await at('guide'); await p.reload(); await p.waitForFunction(() => globalThis.app && app.steps.length); await back('tutorial', 'Tutorial, after a reload'); await p.click('#mineBack');
    if (width === 390) {
      await p.click('#choose'); await p.click('#list button:nth-child(3)'); await back('bank', 'the list'); ok(await p.locator('#list button').count() > 5, 'the list is full'); await p.click('#bankBack');
      await p.click('#mine'); await p.click('#mineList .pick'); await back('library', '"My cubes"'); await p.click('#mineBack');
      await p.click('#scramble'); await p.click('#mixGo'); await back('mix', 'the scramble'); ok(await p.locator('#mixMoves li').count() === 5, 'the moves of the scramble are still there'); await p.click('#mixGo'); await at('guide'); await p.reload(); await p.waitForFunction(() => globalThis.app && app.steps.length); await back('begin', 'the scramble, after a reload');
      await p.goto(site.url + '#ready=p02&step=2'); await p.reload(); await p.waitForFunction(() => globalThis.app && app.steps.length); await at('guide'); await p.click('#out'); await p.waitForTimeout(500); ok(await shown() !== 'guide', `from a link: Back opens "${await shown()}"`);
    }
    ok(!p.errors.length, `${name}: no error ${p.errors.join()}`); await p.context().close();
  };
  await Promise.all([one(390, 664, false), one(320, 568, true), one(320, 568, false)]); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error('WRONG', e.message.split('\n')[0]); process.exit(1); });
