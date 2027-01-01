// The whole frame in a real browser, on five sizes: photos, a square put right, save, My cubes, by hand to the end, a reload, a scramble, Hebrew.   NODE_PATH=$(npm root -g) node test/pages.cjs [OUT folder for pictures]
const { open, photos } = require('./site.cjs'), OUT = process.argv[2];
(async () => {
  const app = await open(); let bad = 0;
  const only = process.argv[3]; await Promise.all([[390, 664], [375, 553], [360, 640], [320, 568], [667, 375]].filter(([w]) => !only || w === +only).map(async ([w, h]) => {
    const p = await app.page(w, h), hebrew = [375, 320].includes(w), say = [], ok = (good, what) => { if (!good) { bad++; say.push('BAD ' + what); } }, shot = n => OUT && p.screenshot({ path: `${OUT}/p${w}-${n}.png` });
    const fits = async what => { const o = await p.evaluate(() => [document.documentElement.scrollWidth - innerWidth, document.documentElement.scrollHeight - innerHeight]); ok(o[0] <= 0, `${what}: ${o[0]} too wide`); return o[1]; };
    const cube = () => p.evaluate(() => decodeURIComponent(location.hash).split('=')[1]);
    if (hebrew) await p.click('#lang');
    await fits('first screen'); await shot(1);
    // photos
    await p.setInputFiles('#files', photos('scrambled')); await p.waitForSelector('#check:not([hidden])', { timeout: 90000 }); const read = await cube();
    const down = await fits('Is this your cube?'); if (h > w) ok(down <= 0, `Is this your cube? is ${down} longer than the screen`); await shot(2);
    // a square: the same colour changes nothing, another one gives another real cube or a plain no, the first one again leads back
    const tap = async (x, y) => { const b = await p.locator('#checkCube').boundingBox(); await p.locator('#checkCube').click({ position: { x: b.width * x, y: b.height * y } }); };
    await tap(.5, .18); ok(await p.locator('#palette').isVisible(), 'no colours after a tap on a square'); await shot(3);
    const pressed = await p.locator('#palette [aria-pressed=true]').evaluate(e => [...e.parentNode.children].indexOf(e)); await p.locator('#palette button').nth(pressed).click(); ok(await cube() === read, 'the same colour changed the cube');
    let changed = 0; for (let k = 0; k < 6; k++) if (k !== pressed) { await tap(.5, .18); await p.locator('#palette button').nth(k).click(); if (await cube() !== read) changed++; }
    ok(changed || await p.locator('#warn').textContent(), 'another colour: neither another cube nor a word');
    await tap(.5, .18); await p.locator('#palette button').nth(pressed).click(); ok(await cube() === read, 'the first colour again does not lead back');
    // save, reload, My cubes
    await p.click('#save'); await p.locator('#check input').fill('Mine'); await p.keyboard.press('Enter'); await p.waitForTimeout(100);
    await p.reload(); await p.waitForSelector('#check:not([hidden])'); ok(await cube() === read, 'another cube after a reload');
    await p.click('#no'); await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); await p.waitForTimeout(150); ok((await p.locator('#library').textContent()).includes('Mine'), 'the saved cube is not in My cubes'); await fits('My cubes'); await shot(4);
    await p.click('#mineBack');
    // by hand: the cube of the photos, side by side as the page asks for it
    await p.click('#byHand'); const sides = await p.evaluate(async t => { const [{ byColours }, { reader }, { solvedFrom, GUIDE }, { CELLS }] = await Promise.all(['hand', 'assemble', 'solved', 'cube'].map(m => import(`./src/${m}.js`))), s = solvedFrom(await (await fetch(GUIDE + 'cube.json')).json()), at = Object.fromEntries(CELLS.map((id, i) => [id, t[i]])); return byColours(s, reader(s)).SIDES.map(l => l.cells.map(([id]) => at[id])); }, read);
    for (let s = 0; s < 6; s++) { for (let i = 0; i < 9; i++) if (i !== 4) { await p.click(`[data-key=colour${sides[s][i]}]`); await p.locator('.byhand .face > *').nth(i).click(); } if (!s) { await fits('By hand'); await shot(5); } await p.click('[data-do=on]'); }
    await p.waitForSelector('#check:not([hidden])', { timeout: 5000 }).catch(() => ok(false, 'by hand does not end')); ok((await cube()).split('.')[0] === read, 'by hand: another cube than the photos'); await shot(6);
    await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); const skip = p.locator('#cubebox button', { hasText: hebrew ? 'לדלג על ההיכרות' : 'Skip intro' }); ok(await skip.waitFor({ timeout: 3000 }).then(() => true, () => false), 'no introduction'); ok(await fits('the introduction') <= 0, 'the introduction is longer than the screen'); await skip.click(); await p.waitForFunction(() => !/learn=/.test(location.hash) && /cube=/.test(location.hash)); ok(await fits('the guiding') <= 0, 'the guiding is longer than the screen'); await shot(9);
    // the guiding: some turns, a reload in the middle, back, and to the end
    const here = () => p.evaluate(() => location.hash); for (let n = 0; n < 30 && (await p.locator('#row span').count() < 2 || await p.locator('#row .was').count()); n++) { await p.click('#next'); await p.waitForTimeout(80); } await p.click('#next'); await p.waitForSelector('#row .was'); await p.click('#pause'); await p.waitForTimeout(2500); const then = await here();
    await p.reload(); await p.waitForSelector('#guide:not([hidden])'); ok(await here() === then, 'after a reload another place'); await p.click('#back'); ok(await here() !== then, 'Back does nothing');
    // Advanced and back on the page that is begun: the cube on the screen stays, the pages before it stay, and both ways end solved
    if (w === 390) { const count = () => p.textContent('#count'), was = await count(); await p.click('[data-way=advanced]'); const adv = await count(); ok(adv.split('/')[0] === was.split('/')[0] && +adv.split('/')[1] < +was.split('/')[1], `Advanced: ${was} -> ${adv}`); const h = await here(); await p.reload(); await p.waitForSelector('#guide:not([hidden])'); ok(await here() === h && await count() === adv, 'Advanced is lost by a reload'); for (let n = 0; n < 600 && !/solved!/.test(await p.locator('#told').textContent()); n++) await p.click('#next'); ok(/solved!/.test(await p.locator('#told').textContent()), 'Advanced: no end'); await shot(11); for (let n = 0; n < 3; n++) await p.click('#back'); await shot(12); await p.click('[data-way=beginner]'); await shot(13); ok(await p.isVisible('#guide'), 'back to Beginner'); }
    const end = await p.evaluate(async t => { const load = m => import(`./src/${m}.js`), [{ engine }, { solvedFrom, GUIDE }, { CELLS }, { byColours }, { reader }] = await Promise.all(['engine', 'solved', 'cube', 'hand', 'assemble'].map(load)), solved = solvedFrom(await (await fetch(GUIDE + 'cube.json')).json()); return engine(solved).solve(byColours(solved, reader(solved)).cubeOf(Object.fromEntries(CELLS.map((id, n) => [id, t[n]])))).length; }, read);
    await p.evaluate(([t, n]) => { location.hash = `cube=${t}.${n * 100}.b`; location.reload(); }, [read, end - 2]); await p.waitForTimeout(500); await p.waitForSelector('#guide:not([hidden])');
    while (!/solved|פתורה!/.test(await p.locator('#told').textContent())) await p.click('#next'); await shot(10); await p.click('#out'); await p.waitForTimeout(100); ok(!await p.locator('#guide').isVisible(), 'Back at the top stays'); await p.evaluate(() => { document.getElementById('guide').hidden || document.getElementById('restart').click(); }); if (await p.locator('#check').isVisible()) await p.click('#no'); if (await p.locator('#hand').isVisible()) { for (let n = 0; n < 6 && await p.locator('#hand').isVisible(); n++) await p.click('[data-do=back]'); }
    // a scramble
    await p.click('#scramble'); await p.waitForSelector('#mix:not([hidden])'); await p.waitForTimeout(150); ok((await p.locator('#mixMoves').innerText()).trim().split(/\s+/).length === 24, 'not 24 moves'); await fits('Scramble'); await shot(7); await p.click('#mixGo'); await p.waitForSelector('#guide:not([hidden])'); await p.click('#restart');
    await p.click('#menuBtn'); await p.waitForTimeout(100); await shot(8); await p.keyboard.press('Escape');
    const missing = await p.evaluate(async () => [...(await import('./src/words.js')).missing]); ok(!missing.length, 'no Hebrew: ' + missing.join(' | ')); ok(!p.errors.length, p.errors.join(' | '));
    console.log(say.length ? `${w} x ${h}\n  ${say.join('\n  ')}` : `ok  ${w} x ${h}${hebrew ? ', Hebrew' : ''}`);
  }).map(j => j.catch(e => { bad++; console.log('BAD', e.message.slice(0, 700)); })));
  await app.close(); process.exit(bad ? 1 : 0);
})();
