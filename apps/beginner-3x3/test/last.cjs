// "My cubes" and a reload: is no cube lost? The last cube, the one from photos, names; also where the page may keep nothing, and on the private Claude page.
//   NODE_PATH=$(npm root -g) node test/last.cjs [OUTDIR]
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..'), out = process.argv[2];
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json' };
const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const b = await chromium.launch(), url = `http://localhost:${server.address().port}/apps/beginner-3x3/`; let bad = 0;
  const tools = (p, kind) => {
    const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${kind}: ${what}`); if (!is) bad++; }; p.on('pageerror', e => ok(false, e.message));
    const t = { ok, guide: () => p.waitForSelector('#guide:not([hidden])'), names: () => p.locator('#mineList .pick b').allTextContents(), lines: () => p.locator('#mineList .pick span span').allTextContents(), shot: n => out && p.screenshot({ path: path.join(out, `last-${n}.png`) }),
      look: async () => [await p.textContent('#where'), await p.textContent('#title')].join(' | '), home: async () => { await p.click('#restart'); await p.waitForTimeout(80); }, open: async k => { await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); if (k !== undefined) { await p.locator('#mineList .pick').nth(k).click(); await t.guide(); } },
      ready: async k => { await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(k).click(); await t.guide(); },
      next: async n => { for (let k = 0; k < n; k++) { for (let i = 0; i < 300 && await p.locator('#next').isDisabled(); i++) { await p.evaluate(() => { const b = document.getElementById('pause'); if (b.textContent === 'Pause') b.click(); }); await p.waitForTimeout(20); } await p.click('#next'); await p.waitForTimeout(30); } } };
    return t;
  };
  const closed = p => p.addInitScript(() => Object.defineProperty(window, 'localStorage', { get() { throw new DOMException('denied', 'SecurityError'); } }));
  await Promise.all([true, false].map(async storage => {
    const p = await (await b.newContext(devices['iPhone 13'])).newPage(), t = tools(p, storage ? 'storage' : 'no storage'), { ok } = t; if (!storage) await closed(p);
    await p.goto(url); ok(!(await p.locator('#mine').isVisible()), 'the first time: no "My cubes"');
    await t.ready(6); await t.next(6); const where = await t.look();
    // a reload: right there again, also where nothing is kept
    await p.reload(); await t.guide(); await p.waitForTimeout(200); ok(await t.look() === where, `a reload goes on where it was: ${where}`); ok(await p.locator('#next').isEnabled(), 'and waits for Next'); await t.shot(`reload-${storage}`); await t.next(1); ok(!(await p.locator('#next').isEnabled()) || await t.look() !== where, 'Next works');
    const now = await t.look();
    await t.home(); ok(!p.url().includes('#'), 'the first screen: no cube in the address'); const y = await p.locator('#mine').boundingBox(); ok(y && y.y + y.height < 664, 'after "New cube": the button is on the first screen'); await t.shot(`first-${storage}`);
    await t.open(); ok((await t.names()).join() === 'Last cube', 'one row: the last cube'); ok(await p.locator('#mineLost').isVisible() === !storage, storage ? 'no warning' : 'it says that this browser forgets');
    // a name, then other cubes
    await p.click('#mineList .link'); await t.shot(`naming-${storage}`); await p.click('.naming .go'); ok(await p.locator('.naming').isVisible(), 'an empty name is not taken'); await p.fill('.naming input', '  Blue <b>cube</b> '); await p.click('.naming .go');
    ok((await t.names()).join() === 'Blue <b>cube</b>', 'it has its name, and only one row'); await p.click('#mineBack');
    await t.ready(2); await t.next(2); const other = await t.look(); await t.home(); await t.open(); ok((await t.names()).join() === 'Last cube,Blue <b>cube</b>', 'another cube: the named one stays'); await t.shot(`list-${storage}`);
    await p.locator('#mineList .pick').nth(1).click(); await t.guide(); ok(await t.look() === now, 'the named one goes on where it was'); await t.next(3); const later = await t.look(); await t.home();
    await t.ready(1); await t.home(); await t.open(1); ok(await t.look() === later, 'and it remembers how far it came'); await t.home();
    await t.open(); await p.click('#mineList .own:has-text("Blue") .link'); ok(await p.inputValue('.naming input') === 'Blue <b>cube</b>', 'Edit shows the name'); await p.fill('.naming input', 'הקובייה שלי'); await p.keyboard.press('Enter'); ok((await t.names()).includes('הקובייה שלי'), 'another name'); ok((await t.names()).length === 1, 'the named cube was the last one: one row');
    if (storage) {
      await p.goto(url); await p.waitForTimeout(600); ok((await p.locator('#mine').isVisible()) && !(await p.locator('#guide').isVisible()), 'opened again: the first screen, with "My cubes"'); await t.open(); ok((await t.names()).join() === 'הקובייה שלי', 'the name is still there');
      // the cube from photos is not wiped out by another one
      await p.evaluate(() => { const k = { ...JSON.parse(localStorage.getItem('beginner-3x3')), from: 'photos', id: null }, s = JSON.stringify(k); localStorage.setItem('beginner-3x3', s); localStorage.setItem('beginner-3x3-photos', s); }); await p.goto(url); await t.ready(0); await t.home(); await t.open(); ok((await t.names()).slice(0, 2).join() === 'Last cube,The cube from your photos', 'a ready cube after one from photos: both are there'); await p.locator('#mineList .pick').nth(1).click(); await t.guide(); ok(await t.look() === later, 'the one from the photos goes on where it was'); await t.home();
    }
    if (storage) await t.open(); const n = (await t.names()).length, mine = p.locator('#mineList .own:has-text("הקובייה")'); await mine.locator('.link').click(); await p.click('.naming button:has-text("Remove")'); ok(await p.locator('.naming').isVisible(), 'Remove asks once more'); await p.click('.naming button:has-text("Yes")'); await p.waitForTimeout(150); ok(!(await t.names()).includes('הקובייה שלי') && (storage ? (await t.names()).length === n - 1 : !(await p.locator('#library').isVisible())), 'removed');
    // a cube that is read from photos but not started
    await p.goto(url + '#check=' + 'x'); await p.reload(); await p.waitForTimeout(200); ok(await p.locator('#photos').isVisible(), 'a broken address: the first screen'); await p.goto(url); await p.goto(url + '#cube=photos;;3;x;abc'); await p.reload(); await p.waitForTimeout(300); ok(await p.locator('#photos').isVisible(), 'a broken cube in the address: the first screen');
    const cube = JSON.parse(fs.readFileSync(path.join(__dirname, '../cubes.json'), 'utf8'))[5].colours; await p.goto(url); await p.goto(url + '#check=' + cube); await p.reload(); await p.waitForTimeout(300); ok(await p.locator('#check').isVisible() && await p.locator('#yes').isEnabled(), 'a reload at "Is this your cube?": it is still there'); await p.click('#yes'); await t.guide(); ok(p.url().includes('#cube=photos'), 'and it starts');
  }));
  // solved, then opened again: from the start. After a change of the way in the middle: a reload keeps both parts
  { const p = await (await b.newContext(devices['iPhone 13'])).newPage(), t = tools(p, 'more'), { ok } = t; await p.goto(url); await t.ready(0); await t.next(5); const at = () => p.evaluate(() => JSON.parse(localStorage.getItem('beginner-3x3'))); await p.click('[data-way=advanced]'); await t.next(1); const k = await at(), was = await t.look(); await p.reload(); await t.guide(); await p.waitForTimeout(200); const n = await at(), same = l => JSON.stringify(l.map(p => [Object.keys(p.colours).sort().map(x => p.colours[x]).join(''), p.way, p.base, p.cut, p.open && p.open.stage, !!(p.open && p.open.intro)])); ok(n.at === k.at && same(n.parts) === same(k.parts) && await t.look() === was, `after a change of the way: ${k.parts.length} parts, step ${k.at} ${was} / ${n.parts.length} parts, step ${n.at} ${await t.look()} ${same(n.parts) === same(k.parts)}`);
    for (let i = 0; i < 80 && await p.textContent('#title') !== 'Solved!'; i++) await t.next(1); await t.home(); await t.open(); ok((await t.lines())[0] === 'Solved. Tap to start again.', 'a solved cube says so'); await p.locator('#mineList .pick').first().click(); await t.guide(); ok((await at()).at === 0, 'and begins again'); }
  // a cube that the version of before 2026-12-25 kept (its look had all squares by name, in the order of the photos), and then a reload
  { const { Cube, SOLVED, CELLS } = await import('../src/cube.js'), { held, script } = await import('../src/guide.js'), { readPage } = await import('../src/page.js'), { simple } = await import('../src/simple.js'), rules = simple(readPage(fs.readFileSync(path.join(root, 'guides/beginner-3x3/index.html'), 'utf8')).cases);
    const c = held(new Cube(SOLVED).turn("R U F2 D' L B2 U' R2 F D L2 B' U R' D2")), colours = Object.fromEntries([...CELLS].reverse().map(id => [id, c.colours[id]])), steps = script(new Cube(colours), rules, 'beginner', { base: 'W' }), i = 40, p = await (await b.newContext(devices['iPhone 13'])).newPage(), t = tools(p, 'an old saved cube'), at = () => p.evaluate(() => JSON.parse(localStorage.getItem('beginner-3x3')).at);
    await p.goto(url); await p.evaluate(k => localStorage.setItem('beginner-3x3', k), JSON.stringify({ parts: [{ colours, way: 'beginner', base: 'W', open: null, cut: 0 }], from: 'photos', at: i, look: JSON.stringify([steps[i].title, steps[i].after.colours]), sound: true, time: 1 })); await p.goto(url + '?1'); await t.open(0); t.ok(await at() === i, 'it goes on where it was'); const look = await t.look(); await p.reload(); await t.guide(); await p.waitForTimeout(200); t.ok(await at() === i && await t.look() === look, `and after a reload: ${look}`); }
  // the private Claude page: its browser keeps nothing between two versions, its store does. A new page each time, as after a new version
  const db = {}, visit = async () => {
    const p = await (await b.newContext(devices['iPhone 13'])).newPage(); await p.exposeFunction('dbGet', k => db[k] || null); await p.exposeFunction('dbSet', (k, v) => { db[k] = v; }); await closed(p);
    await p.addInitScript(() => { window.claude = { use: async () => ({ doc: k => ({ get: async () => { const v = await window.dbGet(k); return { exists: !!v, data: () => v }; }, set: v => window.dbSet(k, v) }) }) }; });
    await p.goto(url); await p.waitForTimeout(400); return [p, tools(p, 'Claude page')];
  };
  let [p, t] = await visit(); t.ok(!(await p.locator('#mine').isVisible()), 'the first time: no "My cubes"'); await t.ready(6); await t.next(6); const look = await t.look(); await t.home(); await t.open(); await p.click('#mineList .link'); await p.fill('.naming input', 'Mine'); await p.click('.naming .go'); await p.waitForTimeout(2300);
  [p, t] = await visit(); await t.open(); t.ok((await t.names()).join() === 'Mine', 'after a new version: the cube with its name is there'); await p.locator('#mineList .pick').first().click(); await t.guide(); t.ok(await t.look() === look, `it goes on where it was: ${look}`);
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
});
