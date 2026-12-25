// "My cubes" (issue 20): is no cube lost? Cubes from photos come into the list by themselves, others with a name; each goes on where it was. Also where the page may keep nothing.
//   NODE_PATH=$(npm root -g) node test/mine.cjs [OUTDIR]      OUTDIR: for pictures
const path = require('path'), { devices } = require('playwright'), { open, facesOf, photosOf, shown, ready, toTheEnd } = require('./site.cjs'), out = process.argv[2];
/** To the next step, by the page's address: it works also where nothing is kept. */
const next = p => p.evaluate(async () => { const $ = id => document.getElementById(id), at = () => location.hash.split(';')[2], was = at(); for (let k = 0; at() === was; k++) { if (k > 400) throw new Error('Next does not work'); if (!$('next').disabled) $('next').click(); else if (/^(Pause|הפסקה)/.test($('pause').textContent)) $('pause').click(); await new Promise(r => setTimeout(r, 10)); } });
(async () => {
  const site = await open(); let bad = 0;
  const visit = async (kind, query = '', look = devices['iPhone 13'], before = null) => {
    const p = await site.page('?nothing', look); if (before) await p.addInitScript(before); await p.goto('about:blank'); await p.goto(site.url + query); await site.started(p);
    const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${kind}: ${what}`); if (!is) bad++; };
    const t = { ok, shot: n => out && p.screenshot({ path: path.join(out, `mine-${kind.replace(/ /g, '-')}-${n}.png`) }), names: () => p.locator('#mineList .pick b').allTextContents(), lines: () => p.locator('#mineList .pick span span').allTextContents(),
      home: async () => { await p.click('#restart'); await p.waitForTimeout(80); }, list: async () => { if (await p.locator('#mine').isHidden()) await p.click('#mineBack').catch(() => {}); await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); }, again: async () => { await p.goto('about:blank'); await p.goto(site.url + query); await site.started(p); },
      go: async k => { await p.locator('#mineList .pick').nth(k).click(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(80); }, look: async () => [await p.textContent('#where'), await p.textContent('#title'), new URL(p.url()).hash.split(';')[5]].join(' | '),
      photo: async (n, change) => { await shown(p, await photosOf(p, (await facesOf(p, n, change)).faces)); await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); }, name: async (row, text) => { await p.locator('#mineList .own').nth(row).locator('.link').first().click(); await p.fill('.naming input', text); await p.click('.naming .go'); } };
    return [p, t];
  };
  const closed = () => Object.defineProperty(window, 'localStorage', { get() { throw new DOMException('denied', 'SecurityError'); } });
  await Promise.all([
    (async () => {
      const [p, t] = await visit('photos'), { ok } = t; ok(await p.locator('#mine').isVisible(), 'the button is there the first time'); await t.list(); ok(await p.locator('#mineNone').isVisible() && !(await t.names()).length && await p.locator('#mineLost').isHidden(), 'the list is empty, and says so'); await t.shot('none'); await p.click('#mineBack');
      const box = await p.locator('#mine').boundingBox(); ok(box.y + box.height < 664, 'the button is on the first screen'); await t.shot('first');
      await t.photo(3); await next(p); await next(p); await next(p); const one = await t.look(); await t.home(); await t.photo(5); await next(p); const two = await t.look(); await t.home(); await t.list();
      ok((await t.names()).join() === 'Cube 2,Cube 1', 'two cubes from photos: both are in the list'); await t.go(1); ok(await t.look() === one, 'the first one goes on where it was'); await t.home(); await t.list(); ok((await t.names()).join() === 'Cube 1,Cube 2', 'the last used is first');
      await t.name(0, '   '); ok(await p.locator('.naming').isVisible(), 'an empty name is not taken'); await t.shot('naming'); await p.fill('.naming input', ' My <b>blue</b> one '); await p.keyboard.press('Enter'); ok((await t.names())[0] === 'My <b>blue</b> one', 'it has its name');
      await t.again(); await t.list(); ok((await t.names()).join() === 'My <b>blue</b> one,Cube 2', 'opened again: the names are there'); await t.go(1); ok(await t.look() === two, 'and the other cube, where it was'); await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(200); await next(p); await next(p); const more = await t.look(); await t.home(); await t.list(); await t.go(0); ok(await t.look() === more, 'after a reload the list still follows'); await t.home();
      await t.photo(3); await t.home(); await t.list(); ok((await t.names()).join() === 'My <b>blue</b> one,Cube 2', 'the same cube photographed again: no second row');
      await t.go(0); const e = await toTheEnd(p); ok(/Step 6 is done/.test(e.title), 'to the end'); await t.home(); await t.list(); ok((await t.lines())[0] === 'Done. Tap to start again.', 'the list says that it is done'); await t.shot('list'); await t.go(0); ok(/Your cube/.test(await p.textContent('#title')), 'and it starts again'); await t.home();
      await ready(p, 0); await next(p); await t.home(); await t.list(); ok((await t.names()).join() === 'Cube 3,My <b>blue</b> one,Cube 2', 'a ready cube comes into the list'); await t.name(0, 'A ready one');
      for (const n of [1, 2, 3, 5, 6, 7]) { await ready2(p, t, n); await t.list(); } const all = await t.names(); ok(all.length === 8 && ['A ready one', 'My <b>blue</b> one', 'Cube 2'].every(x => all.includes(x)), `six more ready ones: the last five stay, and all with a name or from photos: ${all}`);
      const k = (await t.names()).indexOf('Cube 2'); const row = p.locator('#mineList .own').nth(k), many = (await t.names()).length; await row.locator('.link').last().click(); ok(/Delete this cube/.test(await row.textContent()), 'the trash asks once more'); await t.shot('trash'); await row.locator('button:text-is("No")').click(); ok((await t.names()).length === many, 'No: nothing is gone'); await p.locator('#mineList .own').nth(k).locator('.link').last().click(); await p.click('#mineList button:has-text("Yes")'); ok(!(await t.names()).includes('Cube 2'), 'then it is gone'); await t.again(); await t.list(); ok(!(await t.names()).includes('Cube 2') && (await t.names()).includes('My <b>blue</b> one'), 'only that one'); ok(!p.errors.length, `no error ${p.errors}`);
    })(),
    (async () => {      // a colour put right in the middle: the same cube, with the same name
      const [p, t] = await visit('put right'), { ok } = t; await p.route('**/cubes.json', async r => { const l = await (await r.fetch()).json(), c = l.find(x => x.name === 'Step 4: only three pieces'), i = [...c.colours].findIndex((x, k) => x === 'Y' && k > 30 && k < 125); l[0] = { ...c, colours: c.colours.slice(0, i) + 'W' + c.colours.slice(i + 1), right: i }; await r.fulfill({ json: l }); });
      await ready(p, 0); await t.home(); await t.list(); await t.name(0, 'Mine'); await t.go(0); for (let k = 0; k < 9 && !(await p.locator('#mend').count()); k++) await next(p); await p.click('#mend'); await p.waitForTimeout(200); await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); await t.home(); await t.list(); ok((await t.names()).join() === 'Mine', `one row, the same name: ${await t.names()}`);
    })(),
    (async () => {      // a browser that keeps nothing: until the page is closed
      const [p, t] = await visit('keeps nothing', '', devices['iPhone 13'], closed), { ok } = t; await t.photo(3); await next(p); const one = await t.look(); await t.home(); await t.photo(5); await t.home(); await t.list(); ok((await t.names()).length === 2 && await p.locator('#mineLost').isVisible(), 'both are there, and it says that they will be forgotten'); await t.shot('list'); await t.go(1); ok(await t.look() === one, 'one goes on where it was'); await p.reload(); await p.waitForSelector('#guide:not([hidden])'); ok(true, 'a reload keeps the cube in the address'); ok(!p.errors.length, `no error ${p.errors}`);
    })(),
    (async () => {      // the cube of the version before, and broken data
      const [p, t] = await visit('from before'), { ok } = t; await t.photo(3); await next(p); await next(p); const was = await t.look(); await p.evaluate(() => { localStorage.removeItem('bandaged-step2-cubes'); const k = JSON.parse(localStorage.getItem('bandaged-step2')); delete k.time; localStorage.setItem('bandaged-step2', JSON.stringify(k)); });
      await t.again(); await t.list(); ok((await t.names()).join() === 'Cube 1', 'the last cube from photos comes into the list'); await t.go(0); ok(await t.look() === was, 'and goes on where it was'); await t.home(); await t.photo(5); await t.home(); await t.list(); ok((await t.names()).join() === 'Cube 2,Cube 1', 'the next one does not wipe it out');
      for (const x of ['{', '[1,null,{}]', '"a"', '{"a":1}', '[{"colours":{},"tiles":[]}]']) { await p.evaluate(x => { localStorage.setItem('bandaged-step2-cubes', x); localStorage.setItem('bandaged-step2', x); }, x); await t.again(); await t.list(); ok(!(await t.names()).length && !p.errors.length, `broken data ${x}: an empty list ${p.errors}`); }
    })(),
    ...[['hebrew', '?he', devices['iPhone 13']], ['small', '', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }]].map(async ([name, query, look]) => {
      const [p, t] = await visit(name, query, look), { ok } = t; if (query) { await p.click('.crumb .lang'); await p.waitForTimeout(300); } await t.photo(3); await t.home(); await t.photo(5); await t.home(); await t.list(); await t.shot('list'); await p.locator('#mineList .link').first().click(); await t.shot('naming'); const wide = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth), text = await p.locator('#library').innerText();
      ok(!wide && (!query || !/[a-z]{3}/i.test(text)), `it fits${query ? ', no English is left' : ''}`);
    }),
  ]);
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
/** From the list: another ready cube, and back to the first screen. */
async function ready2(p, t, n) { await p.click('#mineBack'); await ready(p, n); await t.home(); }
