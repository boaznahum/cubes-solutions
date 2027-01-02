// "Back" at the top of the guiding, beside "Home" (#231, ../back.js), in the real app: from every screen that opens a cube it leads there again, as it was; after a reload too; and Home still leads to the first screen.
//   NODE_PATH=$(npm root -g) node apps/shared/test/_back.cjs APP [address or live]
// The row at the top fits on small phones: tools/cube-infra/top_line_look.cjs
const [app, address] = process.argv.slice(2), APPS = { '2x2': 5, '2x2x3': 5, 'redi-barrel': 5, 'beginner-3x3': 5, skewb: 5, 'bandaged-5x5-step2': 16, 'bandaged-3x3-tiles': 5 }, nth = APPS[app]; if (nth === undefined) { console.error(`APP is missing: ${Object.keys(APPS).join(', ')}`); process.exit(2); }
const { open } = require('./_site.cjs')(app), look = { viewport: { width: 390, height: 664 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true };
(async () => {
  const site = await open(address); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  const SCREENS = ['photos', 'library', 'bank', 'mix', 'hand', 'corners', 'which', 'none', 'check', 'lost', 'guide'];
  const job = async (name, f) => {
    const p = await site.page('', look); p.setDefaultTimeout(40000); const at = id => p.waitForSelector(`#${id}:not([hidden])`), shown = () => p.evaluate(l => l.filter(s => document.getElementById(s)?.hidden === false).join(), SCREENS);
    const is = async (want, what) => { await p.waitForFunction(w => !document.getElementById(w).hidden, want, { timeout: 8000 }).catch(() => {}); const s = await shown(); ok(s === want, `${name}: ${what}: "${s}"`); };
    const hash = () => decodeURIComponent(new URL(p.url()).hash), reload = async () => { await p.reload(); await at('guide'); await p.waitForTimeout(300); }, bank = async () => { await p.click('#choose'); await at('bank'); await p.locator('#list button').nth(nth).click(); await at('guide'); await p.waitForTimeout(300); };
    try { await f({ p, at, is, hash, reload, bank, ok: (y, what) => ok(y, `${name}: ${what}`) }); ok(!p.errors.length, `${name}: no errors ${p.errors}`); } catch (e) { ok(false, `${name}: ${e.message.split('\n')[0]}`); } await p.context().close();
  };
  const scramble = async (p, at) => { await p.click('#scramble'); await at('mix'); await p.waitForFunction(() => !document.getElementById('mixGo').disabled && document.getElementById('mixMoves').textContent.length > 8 && !document.getElementById('mixMoves').className); };
  const jobs = [
    ['the ready cubes', async ({ p, is, hash, reload, bank, ok }) => {
      await bank(); await p.click('#out'); await is('bank', 'Back'); ok(!hash(), 'no cube in the address any more'); ok(await p.locator('#list button').count() > nth, 'the list is full');
      await p.locator('#list button').nth(nth + 1).click(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(300); await reload(); await p.click('#out'); await is('bank', 'Back after a reload');
      await p.click('#bankBack'); await is('photos', 'and Back from there'); await p.click('#mine'); await p.waitForSelector('#mineList .pick'); ok(await p.locator('#mineList .pick').count() === 2, 'both cubes are in "My cubes"');
    }],
    ['"My cubes"', async ({ p, at, is, reload, bank }) => {
      await bank(); await p.click('#restart'); await is('photos', 'Home'); await p.click('#mine'); await p.locator('#mineList .pick').first().click(); await at('guide'); await p.waitForTimeout(300); await p.click('#out'); await is('library', 'Back');
      await p.locator('#mineList .pick').first().click(); await at('guide'); await p.waitForTimeout(300); await p.click('#lostBtn'); await at('lost'); await p.click('#lostYes'); await at('guide'); await p.click('#out'); await is('library', 'Back after "I\'m lost"');
      await p.locator('#mineList .pick').first().click(); await at('guide'); await p.waitForTimeout(300); await reload(); await p.click('#out'); await is('library', 'Back after a reload');
    }],
    ['the scramble', async ({ p, at, is, reload, ok }) => {
      await scramble(p, at); const moves = await p.textContent('#mixMoves'); await p.click('#mixGo'); await at('guide'); await p.waitForTimeout(300); await p.click('#out'); await is('mix', 'Back'); ok(await p.textContent('#mixMoves') === moves, 'the same moves');
      await p.click('#mixGo'); await at('guide'); await p.waitForTimeout(300); await reload(); await p.click('#out'); await is('photos', 'after a reload the scramble is gone: the first screen');
    }],
    ['"Is this your cube?"', async ({ p, at, is, hash, ok }) => {
      await scramble(p, at); await p.click('#mixGo'); await at('guide'); await p.waitForTimeout(300); const l = hash().split(';'), given = app === 'redi-barrel' ? l[4].split(',')[0] : app === 'bandaged-3x3-tiles' ? hash().replace('#cube=', '').split('.')[0] + '.hand' : app.startsWith('bandaged') ? `${l[5]};${await p.evaluate(async () => { const { tilesOf } = await import(new URL('src/hand.js', location.href.split(/[?#]/)[0]).href); return tilesOf(JSON.parse(localStorage.getItem('bandaged-step2')).colours).map(t => (t.join ? t.join('-') : t)).join('.'); })}`      /* the long tiles as the page by hand writes them */ : l[4].split(',')[0] + '.hand' + (app.startsWith('2x2') ? '0' : '');      // a cube entered by hand, as after a reload of that page
      await p.goto(p.url().split('#')[0] + '?again=1#check=' + encodeURIComponent(given)); await at('check'); await p.waitForFunction(() => { const y = document.getElementById('yes'); return !y.disabled && !y.hidden; }); const was = hash(); await p.click('#yes'); await at('guide'); await p.waitForTimeout(300); await p.click('#out'); await is('check', 'Back'); ok(hash() === was, 'the same cube');
      ok(await p.evaluate(() => { const c = document.getElementById('checkCube'); return !document.getElementById('yes').disabled && c.clientWidth > 100; }), 'its picture is there, and "Yes" can be tapped'); await p.click('#no'); await is('hand', 'its Back leads to the page by hand'); ok(/^#hand=[^-]+$/.test(hash()), `and all squares are still there${/^#hand=[^-]+$/.test(hash()) ? '' : ` ${hash()}`}`);
    }],
    ['a link', async ({ p, at, is, hash, bank }) => { await bank(); const link = p.url(), q = await p.context().newPage(); q.errors = []; await q.goto(link); await q.waitForSelector('#guide:not([hidden])'); await q.waitForTimeout(300); await q.click('#out'); const s = await q.evaluate(() => !document.getElementById('photos').hidden); ok(s, 'a link: Back leads to the first screen'); }],
  ];
  await Promise.all([0, 1].map(async () => { for (let j; (j = jobs.shift());) await job(...j); }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
