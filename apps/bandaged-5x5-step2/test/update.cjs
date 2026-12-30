// After a new version is pushed: GitHub Pages lets a browser keep each file for 10 minutes, so a reload can mix old and new files. Does the page still start, with the cube at the same step?
//   NODE_PATH=$(npm root -g) node test/update.cjs [COMMIT]       COMMIT: the version of before (if left out: the files here)   (from the beginner 3x3 app)
// The new version is the files here with a button that has another name, in index.html and in apps/shared/cubes.js, and with a function that has another name, in apps/shared/ and in src/assemble.js: neither mix of old and new can work.
const { chromium, devices } = require('playwright'), { execFileSync } = require('child_process'), http = require('http'), fs = require('fs'), os = require('os'), path = require('path'), root = path.join(__dirname, '../../..'), commit = process.argv[2], APP = 'apps/bandaged-5x5-step2';
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'update-')), dir = n => { const d = path.join(tmp, n); fs.mkdirSync(d); return d; }, old = dir('old'), now = dir('new'), PARTS = [APP, 'guides/bandaged-5x5/index.html', 'guides/bandaged-5x5/algs.json', 'guides/assets', 'apps/shared'];
const here = to => { for (const f of PARTS) fs.cpSync(path.join(root, f), path.join(to, f), { recursive: true, filter: s => !/\.m4a$/.test(s) }); };
if (commit) execFileSync('sh', ['-c', 'git -C "$1" archive "$2" "$4" "$5" "$6" "$7" $(git -C "$1" ls-tree --name-only "$2" "$8") | tar x -C "$3"', 'sh', root, commit, old, ...PARTS]); else here(old);
here(now);
const edit = (f, a, b) => { const p = path.join(now, APP, f), s = fs.readFileSync(p, 'utf8'); if (!s.includes(a)) throw new Error(`${f}: no ${a}`); fs.writeFileSync(p, s.replaceAll(a, () => b)); };
edit('index.html', 'id="mine"', 'id="cubes"'); edit('../shared/cubes.js', "$('mine')", "$('cubes')");
edit('../shared/light.js', 'colourReader', 'readerOfColours'); edit('src/assemble.js', 'colourReader', 'readerOfColours');      // and a shared file (#140)
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json' }; let bad = 0;
/** A server like GitHub Pages: each file may be kept for 10 minutes. */
const serve = () => new Promise(done => { const s = http.createServer((q, r) => {
  let f = path.join(s.from, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  const data = fs.readFileSync(f), tag = `"${require('crypto').createHash('sha1').update(data).digest('hex')}"`, head = { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream', 'cache-control': 'max-age=600', etag: tag };
  if (q.headers['if-none-match'] === tag) { r.writeHead(304, head); return r.end(); } r.writeHead(200, head); r.end(data);
}); s.from = old; s.listen(0, () => { s.url = `http://localhost:${s.address().port}/${APP}/`; done(s); }); });
(async () => {
  const b = await chromium.launch(), servers = [], loader = d => /no-cache/.test(fs.readFileSync(path.join(d, APP, 'index.html'), 'utf8'));
  const visit = async () => { const s = await serve(), p = await (await b.newContext(devices['iPhone 13'])).newPage(); servers.push(s); return [s, p, s.url]; };
  const say = how => (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${how}: ${what}`); if (!is) bad++; };
  // the step: its number, from the address (a version before 2026-12-25 has none there: then only the title), and its title
  const look = async p => [/#cube=\w+;\w+;(\d+)/.exec(p.url())?.[1], await p.textContent('#title')].filter(Boolean).join(' '), same = (a, b) => a === b || a.replace(/^\d+ /, '') === b.replace(/^\d+ /, '') && !(/^\d+ /.test(a) && /^\d+ /.test(b));
  await Promise.all([...['reload', 'opened again', 'reload, a browser that keeps nothing'].map(async how => {
    const [s, p, url] = await visit(), ok = say(how), errors = [], none = /nothing/.test(how); p.on('pageerror', e => errors.push(e.message));
    if (none) await p.addInitScript(() => Object.defineProperty(window, 'localStorage', { get() { throw new DOMException('denied', 'SecurityError'); } }));
    await p.goto(url); await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(3).click(); await p.waitForSelector('#guide:not([hidden])');
    for (let k = 0; k < 4; k++) { for (let i = 0; i < 300 && await p.locator('#next').isDisabled(); i++) { await p.evaluate(() => { const e = document.getElementById('pause'); if (e.textContent === 'Pause') e.click(); }); await p.waitForTimeout(20); } await p.click('#next'); await p.waitForTimeout(30); }
    const was = await look(p); s.from = now;
    if (how !== 'opened again') await p.reload(); else { await p.goto('about:blank'); await p.goto(url); }
    await p.waitForTimeout(3000); ok(!errors.length, `no error ${errors}`);
    const guide = await p.locator('#guide').isVisible(), last = p.locator('#resume, #mine, #cubes'), button = await last.isVisible();
    if (how === 'opened again' || commit && !loader(old)) { if (none) { console.log('that version had no cube in the address yet'); return; } ok(button, 'the button to the last cube is there'); if (button) { await last.click(); await p.waitForTimeout(300); if (await p.locator('#mineList .pick').count()) { await p.locator('#mineList .pick').first().click(); await p.waitForTimeout(300); } ok(same(await look(p), was), `it goes on where it was: ${was}`); } } else {
      ok(guide || button, 'the cube is there'); ok(guide && same(await look(p), was), `at once, at the same step: ${was}`); ok(guide && await p.locator('#next').isEnabled(), 'and it waits for Next');
    }
    if (how === 'opened again' && !loader(old)) { console.log('that version could not ask for the newest files yet: it may stay old for 10 minutes'); return; }
    ok(await p.locator('#cubes').count() === 1 && await p.evaluate(async () => /'cubes'/.test(await (await fetch('../shared/cubes.js', { cache: 'force-cache' })).text())), 'and it is the new version');
  }), (async () => {      // a slow connection: a tap before the app has started is not lost
    const [s, p, url] = await visit(); s.from = now; await p.route('**/src/*.js', async r => { await new Promise(f => setTimeout(f, 400)); r.continue().catch(() => {}); }); await p.goto(url, { waitUntil: 'commit' }); await p.click('#choose'); const early = await p.locator('#bank').isVisible(); await p.waitForTimeout(6000); say('a slow connection')(!early && await p.locator('#bank').isVisible(), 'a tap before the app has started counts');
  })(), (async () => {      // the loader sees every file that the app imports
    const [s, p, url] = await visit(), asked = { fetch: new Set(), script: new Set() }; s.from = now; p.on('request', r => { const f = /\/(?:src|shared)\/(\w+\.js)$/.exec(r.url()); if (f && asked[r.resourceType()]) asked[r.resourceType()].add(f[1]); }); await p.goto(url); for (let i = 0; i < 120 && asked.script.size <= 5; i++) await p.waitForTimeout(500); await p.waitForTimeout(1500);      // a busy computer needs longer than 1.5 s
    const not = [...asked.script].filter(f => !asked.fetch.has(f)), files = fs.readdirSync(path.join(now, APP, 'src')).length; say('the loader')(asked.script.size > 5 && !not.length, `asked for the newest of ${asked.fetch.size} files; the app uses ${asked.script.size}, src/ has ${files} and apps/shared/ more${not.length ? '; not asked for: ' + not : ''}`);
  })(), (async () => {      // a cube that the version of before 2026-12-25 kept: its look had all squares by name, in the order of the photos. And then a reload
    const { ready } = await import('../src/bank.js'), { Cube, CELLS, yellowLayer } = await import('../src/cube.js'), { script } = await import('../src/guide.js'), { readPage } = await import('../src/page.js'), { cases } = readPage(fs.readFileSync(path.join(root, 'guides/bandaged-5x5/index.html'), 'utf8')), ok = say('an old saved cube'), [s, p, url] = await visit(); s.from = now;
    const bank = JSON.parse(fs.readFileSync(path.join(__dirname, '../cubes.json'), 'utf8')).map(ready).filter(yellowLayer), other = c => new Cube(Object.fromEntries([...CELLS].reverse().map(id => [id, c.colours[id]])), c.tiles), text = l => JSON.stringify(l.map(s => [s.title, s.turn, s.lines.map(x => x.text)]));
    ok(bank.every(c => ['learn', 'quick'].every(w => text(script(c, cases, w, 'bank')) === text(script(other(c), cases, w, 'bank')))), 'the order of the squares changes nothing');
    const c = other(bank[4]), steps = script(c, cases, 'quick', 'photos'), i = 7, at = () => p.evaluate(() => JSON.parse(localStorage.getItem('bandaged-step2'))), errors = []; p.on('pageerror', e => errors.push(e.message));
    await p.goto(url); await p.evaluate(k => localStorage.setItem('bandaged-step2', k), JSON.stringify({ colours: c.colours, tiles: c.tiles, from: 'photos', way: 'quick', at: i, look: JSON.stringify([steps[i].title, steps[i].after.colours]), sound: false })); await p.goto(url + '?1'); await p.click('#cubes'); await p.locator('#mineList .pick').first().click(); await p.waitForTimeout(300);
    ok((await at()).at === i, 'it goes on where it was'); const was = await look(p); for (let n = 1; n < 4; n++) { await p.reload(); await p.waitForTimeout(700); const k = await at(); ok(await p.locator('#guide').isVisible() && k.at === i && k.way === 'quick' && k.from === 'photos' && k.sound === false && await look(p) === was, `reload ${n}: ${was}, Advanced, the voice still off`); }
    await p.click('#restart'); ok(!p.url().includes('#'), 'New cube: no cube in the address'); await p.reload(); await p.waitForTimeout(500); ok(await p.locator('#cubes').isVisible(), 'and after a reload the first screen, with the button');
    for (const h of ['#cube=x', '#cube=%', '#cube=bank;learn;3;x;1;' + 'Y'.repeat(150) + ';F12-F22']) { await p.goto('about:blank'); await p.goto(url + h); await p.waitForTimeout(600); ok(await p.locator('#photos').isVisible() || h.length > 50 && await p.locator('#guide').isVisible(), `a broken address, ${h.slice(0, 20)}: the page works`); } ok(!errors.length, `no error ${errors}`);
  })()]);
  await b.close(); servers.forEach(s => s.close()); fs.rmSync(tmp, { recursive: true }); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
