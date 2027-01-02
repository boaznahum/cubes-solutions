// "Scramble a cube" (#76) on the page: the five buttons in one row, the moves, another, start, reload, "My cubes".   NODE_PATH=$(npm root -g) node test/scramble.cjs [OUTDIR] [live]
const path = require('path'), { devices } = require('playwright'), { open } = require('./site.cjs'), args = process.argv.slice(2), out = args.find(a => a !== 'live');
(async () => {
  const site = await open(args.includes('live') ? 'live' : undefined); let bad = 0; const ok = (is, what) => { if (!is) bad++; console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); };
  await Promise.all([['', devices['iPhone 13']], ['small', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }], ['he-small', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }]].map(async ([name, look]) => {
    const p = await site.page(name.startsWith('he') ? '?he' : '', look), shot = n => out && p.screenshot({ path: path.join(out, `scramble-${name || 'phone'}-${n}.png`) }), text = q => p.locator(q).textContent();
    if (name.startsWith('he')) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
    const row = await p.evaluate(() => [...document.querySelectorAll('#ways > *')].map(e => { const r = e.getBoundingClientRect(), s = e.querySelector('span').getBoundingClientRect(); return [Math.round(r.top), r.width >= 40 && r.right <= innerWidth && s.width <= r.width - 1 && s.left >= r.left && s.right <= r.right]; }));
    ok(row.length === 5 && new Set(row.map(r => r[0])).size === 1 && row.every(r => r[1]), `${name}: five buttons in one row, each word inside its button`); await shot('1-row');
    await p.click('#scramble'); await p.waitForSelector('#mixGo:enabled'); const one = await text('#mixMoves'), n = (await p.locator('#mixMoves span').allTextContents()).join(' ').split(' '); ok(n.length === 40, `${name}: ${n.join(' ')}`); await shot('2-moves');
    const wide = await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth && [...document.querySelectorAll('#mixMoves span')].every(e => e.getClientRects().length && e.offsetHeight < 45)); ok(wide, `${name}: nothing wider than the screen, each four on one line`);
    await p.locator('#mixGo').scrollIntoViewIfNeeded(); await shot('3-below');
    await p.click('#mixNew'); await p.waitForSelector('#mixGo:enabled'); ok(await text('#mixMoves') !== one, `${name}: "Another" gives other moves`);
    // the same moves on a solved cube are the cube that is guided
    const moves = (await p.locator('#mixMoves span').allTextContents()).join(' '); await p.click('#mixGo'); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(1200); ok(/The long tiles|האריחים הארוכים/.test(await text('#title')), `${name}: the introduction first (#230)`); await p.locator('#beside button').first().click(); await p.waitForTimeout(600); ok(/The scrambled cube|הקובייה המעורבבת/.test(await text('#title')), `${name}: ${await text('#title')}`); await shot('4-guide');
    const is = await p.evaluate(async moves => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { SOLVED } = await load('scramble.js'), { packed } = await load('bank.js'); return location.hash.includes(packed(SOLVED().turn(moves))); }, moves); ok(is, `${name}: the cube of the guiding is the one of the moves`);
    await p.reload(); await p.waitForSelector('#guide:not([hidden])'); ok(/The scrambled cube|הקובייה המעורבבת/.test(await text('#title')), `${name}: also after a reload`);
    await p.click('#restart'); await p.click('#mine'); await p.waitForSelector('#mineList .pick'); ok(await p.locator('#mineList .pick').count() === 1, `${name}: it is in "My cubes"`);
    await p.click('#mineBack'); await p.click('#scramble'); await p.click('#mixBack'); ok(await p.locator('#photos').isVisible(), `${name}: Back`); await p.waitForTimeout(1500); ok(await p.locator('#photos').isVisible() && !p.errors.filter(e => !/voice\/he/.test(e)).length, `${name}: no errors ${p.errors.filter(e => !/voice\/he/.test(e)).join(' ')}`);
  })); await site.close(); console.log(bad ? `${bad} wrong` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
