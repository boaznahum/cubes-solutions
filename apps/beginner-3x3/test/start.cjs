// Where the guiding starts, on the page: Advanced from what is done already, Beginner from white. Every way into Advanced: a new solve, an old saved one
// (it has no start colour, or white), "Start again", and the button Advanced at the start and in step 1.
//   NODE_PATH=$(npm root -g) node test/start.cjs [OUTDIR]
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..'), out = process.argv[2];
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json' };
const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const done = name => name.replace(/^(\w+) (\w+)$/, (_, c, what) => `The ${what === 'cross' ? 'cross of the first layer' : 'first layer'}, the ${c} one, is done already. We start from it.`);
  const { Cube, SOLVED } = await import('../src/cube.js'), { held, script } = await import('../src/guide.js'), { real } = await import('../src/colours.js'), { readPage } = await import('../src/page.js');
  const { cases } = readPage(fs.readFileSync(path.join(root, 'guides/beginner-3x3/index.html'), 'utf8')), all = script(held(new Cube(SOLVED).turn("R U F2 D' L B2 U' R2 F D L2 B' U R' D2 F' L U2 B R")), cases, 'advanced', { base: 'W' });
  const made = (stage, base) => real(all.find(s => s.stage === stage).cube, base).colours, NAME = { Y: 'yellow', B: 'blue', R: 'red', G: 'green', O: 'orange' };
  const b = await chromium.launch(), url = `http://localhost:${server.address().port}/apps/beginner-3x3/`; let bad = 0;
  await Promise.all([['middle', 'Y'], ['corners', 'R'], ['middle', 'B'], ['corners', 'G']].flatMap(x => [[...x, 1], [...x, 2], [...x, 3]]).map(async ([stage, base, part]) => {
    const p = await (await b.newContext(devices['iPhone 13'])).newPage(), name = `${NAME[base]} ${stage === 'middle' ? 'layer' : 'cross'}`, ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${name}: ${what}`); if (!is) bad++; };
    p.on('pageerror', e => ok(false, e.message));
    const open = async part => { await p.goto(url); await p.evaluate(t => { localStorage.clear(); localStorage.setItem('beginner-3x3', t); }, JSON.stringify({ parts: [{ colours: made(stage, base), open: null, cut: 0, ...part }], from: 'photos', at: 0, look: '', sound: false })); await p.reload(); await p.click('#mine'); await p.locator('#mineList .pick').first().click(); await p.waitForSelector('#guide:not([hidden])'); };
    const heard = async () => { const all = new Set(); for (let k = 0; k < 400; k++) { all.add(await p.textContent('#subtitle')); if (await p.locator('#pause').getAttribute('aria-label') === 'Repeat') break;      /* the page is over; without the voice Next is on at any moment (#95) */ await p.waitForTimeout(50); } return [...all].join(' '); };
    const next = async () => { await p.click('#next'); await p.waitForTimeout(150); }, way = w => p.click(`[data-way=${w}]`);
    if (part === 1) {
    await open({ way: 'beginner', base: 'W' }); ok(!/done already\. We start/.test(await heard()), 'Beginner says nothing of it'); await next(); ok(/Step 1/.test(await p.textContent('#where')), 'Beginner: step 1');
    await p.click('#back'); await p.waitForTimeout(150); await way('advanced'); const says = await heard(); ok(says.includes(done(name)), `Advanced: ${says}`);
    if (out) await p.screenshot({ path: path.join(out, `start-${base}-0.png`) });
    await next(); ok(new RegExp(stage === 'middle' ? 'Step 3' : `Step 2 of 6: ${NAME[base]}`, 'i').test(await p.textContent('#where')), `then ${await p.textContent('#where')}`);
    await heard(); if (out) await p.screenshot({ path: path.join(out, `start-${base}-1.png`) });
    await way('beginner'); await p.waitForTimeout(200); ok(new RegExp(stage === 'middle' ? 'Step 3' : `Step 2 of 6: ${NAME[base]}`, 'i').test(await p.textContent('#where')), 'Beginner in the middle keeps the colour');
    }
    const we = done(name), there = async () => new RegExp(stage === 'middle' ? 'Step 3' : `Step 2 of 6: ${NAME[base]}`, 'i').test(await p.textContent('#where'));
    if (part === 2) for (const old of [{}, { base: 'W' }]) {
      await open({ way: 'advanced', ...old }); ok((await heard()).includes(we), `an old saved solve ${JSON.stringify(old)}: it starts from what is done`); await next(); ok(await there(), 'and goes on there');
      await heard(); await p.click('#again'); await p.waitForTimeout(150); ok((await heard()).includes(we), 'Start again'); await next(); ok(await there(), 'and goes on there');
    }
    if (part !== 3) return;
    await open({ way: 'beginner', base: 'W' }); await heard(); await next(); await heard(); await way('advanced'); await p.waitForTimeout(150); ok((await heard()).includes(we), 'Advanced in step 1'); await next(); ok(await there(), 'and goes on there');
    await p.click('#back'); await p.waitForTimeout(150); await way('beginner'); await p.waitForTimeout(150); ok(!(await heard()).includes(we), 'and back to Beginner there: nothing of it'); await next(); ok(/Step 1/.test(await p.textContent('#where')), 'step 1');
    await p.click('#restart'); await p.click('#mine'); await p.locator('#mineList .pick').first().click(); await p.waitForTimeout(300); ok(/Step 1/.test(await p.textContent('#where')), 'opened again: Beginner stays with white');
  }));
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
});
