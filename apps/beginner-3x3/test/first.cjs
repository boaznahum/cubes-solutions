// The button back, as in a music player (Boaz, issue 36): to the start of the step; again within 2 seconds, or at the start already, to the step before.
// comments.cjs 36 looks where it goes. Here: also while a layer turns, many taps at once, after a reload, and the five buttons.      NODE_PATH=$(npm root -g) node test/first.cjs [OUTDIR]      OUTDIR: for pictures
const path = require('path'), fs = require('fs'), { devices } = require('playwright'), { open, ready, next } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open(); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  await Promise.all([['beginner', 'en', devices['iPhone 13']], ['advanced', 'he', devices['iPhone 13']], ['beginner', 'he', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }], ['beginner', 'en', { viewport: { width: 844, height: 390 } }]].map(async ([way, lang, look]) => {
    const p = await site.page('', { ...look, deviceScaleFactor: out ? 2 : 1 }), name = `${way} ${lang} ${look.viewport.width} px`; if (lang === 'he') { await p.click('#lang'); await p.waitForTimeout(300); }
    await ready(p, 6); if (way === 'advanced') await p.click('[data-way=advanced]');
    const shot = n => out && p.screenshot({ path: path.join(out, `first-${way}-${lang}-${look.viewport.width}-${n}.png`) }), at = () => p.evaluate(() => JSON.parse(localStorage.getItem('beginner-3x3')).at), step = () => p.evaluate(() => +(/\d/.exec(document.getElementById('where').textContent) || [0])[0]);
    ok(await p.locator('#first').isDisabled() && await p.locator('#back').isDisabled(), `${name}: off at the very start`); const starts = [0];
    for (let n = 1; n < 4; n++) { await p.click('#skip'); await p.waitForTimeout(80); starts.push(await at()); }
    // in a row of turns
    for (let k = 0; k < 60 && !(await p.evaluate(() => document.querySelectorAll('#title span').length > 2)); k++) { await next(p); await p.waitForTimeout(60); } await p.waitForTimeout(400); await shot('row'); const inside = await at();
    await p.click('#first'); await p.waitForTimeout(150); ok(inside > starts[3] && await at() === starts[3] && await step() === 3, `${name}: while a row is played: to the start of step 3 (screen ${inside} -> ${await at()})`);
    ok(/must look like this now|צריכה להיראות עכשיו/.test(await p.textContent('#part')), `${name}: it says how the cube must look`); await shot('start');
    await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(300); ok(await at() === starts[3], `${name}: a reload keeps the place`);
    await p.evaluate(() => { for (let k = 0; k < 12; k++) document.getElementById('first').click(); }); await p.waitForTimeout(200); ok(await at() === 0 && await p.locator('#first').isDisabled(), `${name}: many taps: the very start, and no further`);
    await p.click('#skip'); await p.click('#skip'); await next(p); await next(p); await p.click('#first'); await next(p); await next(p); const on = await at(); await p.click('#first'); await p.waitForTimeout(80); ok(on > starts[2] && await at() === starts[2], `${name}: after Next a tap goes to the start of this step again, also within 2 seconds`);
    const b = await p.evaluate(() => { const all = [...document.querySelectorAll('#bar button')].filter(e => !e.hidden), r = all.map(e => e.getBoundingClientRect()); return { names: all.map(e => (e.getAttribute('aria-label') || e.textContent).trim()), five: all.length === 5, big: r.every(x => x.width >= 40 && x.height >= 40), row: r.every(x => Math.abs(x.top - r[0].top) < 2), order: r.every((x, i) => !i || (document.documentElement.dir === 'rtl' ? x.right <= r[i - 1].left : x.left >= r[i - 1].right)), next: Math.round(r[3].width) }; });
    ok(b.five && b.big && b.row && b.order && b.names.every(n => n && (lang === 'he') === /[א-ת]/.test(n)), `${name}: five buttons in a row, each with a name: ${b.names.join(' | ')}; Next ${b.next} px`); ok(!p.errors.length, `${name}: no errors ${p.errors}`);
  }));
  // after changes between Beginner and Advanced the steps begin anew: never to an older part (Boaz: "Then it jump to other cube")
  await Promise.all([['The last layer', [5, 4, 6, 5]], ['The last layer', [3, 9, 2, 7]], ['', [9, 3, 5, 8]], ['', [2, 2, 12, 2]], ['The last corners', [4, 3, 3, 9], 'yellow'], ['The last layer', [4, 8, 6, 3], 'yellow'], ['Second and last layer', [4, 6, 6, 1], 'yellow']].map(async ([cube, runs, yellow]) => {
    const p = await site.page(), name = `way changed, ${yellow ? 'yellow layer first, ' : ''}${cube || 'a whole cube'} ${runs}`, state = () => p.evaluate(() => [JSON.parse(localStorage.getItem('beginner-3x3')).at, +(/\d/.exec(document.getElementById('where').textContent) || [0])[0]]), number = {}, wrong = [];
    if (yellow) {      // as Boaz's cube: the yellow layer is done, not the white one. Then Advanced begins with its own first words in the middle of the way, and they are a start too
      const c = JSON.parse(fs.readFileSync(path.join(__dirname, '../cubes.json'), 'utf8')).find(c => c.name === cube).colours.replace(/[WYBG]/g, x => ({ W: 'Y', Y: 'W', B: 'G', G: 'B' })[x]);
      await p.goto(p.url().split('#')[0] + '#check=' + c); await p.reload(); await p.click('#yes');
    } else { await p.click('#choose'); await p.waitForSelector('#list button'); await (cube ? p.locator('#list button', { hasText: cube }).first() : p.locator('#list button').last()).click(); }
    await p.waitForSelector('#guide:not([hidden])');
    const see = async () => { const [at, n] = await state(); for (const i in number) if (+i > at) delete number[i]; number[at] = n; return at; }; await see();
    for (const [i, n] of runs.entries()) { if (i) { await p.click(`[data-way=${i % 2 ? 'advanced' : 'beginner'}]`); await p.waitForTimeout(100); await see(); } for (let j = 0; j < n && await p.locator('#skip').isEnabled(); j++) { await next(p); await p.waitForTimeout(40); await see(); } }
    const start = i => { while (i && number[i - 1] === number[i]) i--; return i; }; let at = await see(), way = `${number[at]}`;
    for (let i = 0; at && i < 12; i++) { const want = i ? start(at - 1) : start(at) === at ? start(at - 1) : start(at); await p.click('#first'); await p.waitForTimeout(120); const [now, n] = await state(); way += ` ${n}`; if (now !== want) wrong.push(`from screen ${at} to ${now}, not ${want}`); at = now; if (now > want) break; }
    ok(!at && !wrong.length && !p.errors.length, `${name}: steps ${way} ${wrong.join('; ')} ${p.errors}`);
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
