// After a new version is pushed: GitHub Pages lets a browser keep each file for 10 minutes, so a reload can mix old and new files. Does the page still start, and is it the new one?
//   NODE_PATH=$(npm root -g) node test/update.cjs [COMMIT]       COMMIT: the version of before (if left out: the last one with another app in it; while there is only one version, a made-up one before it)
const { chromium, devices } = require('playwright'), { execFileSync } = require('child_process'), fs = require('fs'), os = require('os'), path = require('path'), { serve } = require('./site.cjs'), root = path.join(__dirname, '../../..');
const git = (...a) => execFileSync('git', ['-C', root, ...a]).toString().trim(), old = fs.mkdtempSync(path.join(os.tmpdir(), 'before-')), file = f => path.join(f, 'apps/polaris-cube/src/version.js');
const read = f => fs.readFileSync(file(f), 'utf8').match(/VERSION = '([^']+)'/)[1], now = read(root);
const before = process.argv[2] || git('log', '--format=%H', '--', 'apps/polaris-cube/src/version.js').split('\n').find(c => { try { return !git('show', `${c}:apps/polaris-cube/src/version.js`).includes(`'${now}'`); } catch { return false; } });
if (before) execFileSync('sh', ['-c', `git -C "$1" archive "$2" apps/polaris-cube apps/shared guides/polaris-cube guides/assets | tar x -C "$3"`, 'sh', root, before, old]);
else {      // no version before this one: the same app with another number, another title, and a file of today with less in it than the new app.js needs
  for (const d of ['apps/polaris-cube', 'apps/shared', 'guides/polaris-cube', 'guides/assets']) fs.cpSync(path.join(root, d), path.join(old, d), { recursive: true });
  const change = (f, a, b) => { const n = path.join(old, 'apps/polaris-cube', f), t = fs.readFileSync(n, 'utf8'); if (!t.includes(a)) throw new Error(`${f} has changed: ${a}`); fs.writeFileSync(n, t.replaceAll(a, b)); };
  change('src/version.js', `'${now}'`, "'0.0'"); change('src/cube.js', 'nameOf', 'calledOf'); change('src/app.js', 'nameOf', 'calledOf'); change('index.html', '<title>', '<title>Old ');
}
(async () => {
  let from = old, bad = 0; const { server, url } = await serve(() => from, true), b = await chromium.launch(), was = read(old); console.log(`from ${was}${before ? '' : ' (made up)'} to ${now}`);
  for (const how of ['reload', 'opened again']) {
    from = old; const p = await (await b.newContext(devices['iPhone 13'])).newPage(), errors = [], ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${how}: ${what}`); if (!is) bad++; }; p.on('pageerror', e => errors.push(e.message));
    const there = () => p.waitForFunction(() => globalThis.polaris && document.getElementById('version').textContent, null, { timeout: 30000 }).then(() => true, () => false);
    await p.goto(url + '#turn'); ok(await there() && await p.textContent('#version') === was, 'first the version of before');
    from = root; if (how === 'reload') await p.reload(); else { await p.goto('about:blank'); await p.goto(url + '#turn'); } await p.waitForTimeout(1500);
    ok(await there(), 'the page starts'); ok(await p.textContent('#version') === now, `the new version: ${await p.textContent('#version')}`); ok(!/^Old/.test(await p.title()), 'the page itself is new too');
    await p.click('#all'); ok(await p.waitForFunction(() => polaris.state().open, null, { timeout: 60000 }).then(() => true, () => false), 'the cube moves'); ok(!errors.length, `no error ${errors}`); await p.context().close();
  }
  {      // a slow connection: a tap before the app has started is not lost
    const p = await (await b.newContext(devices['iPhone 13'])).newPage(); await p.route('**/src/*.js', async r => { await new Promise(f => setTimeout(f, 400)); r.continue(); }); await p.goto(url, { waitUntil: 'commit' }); await p.click('#choose'); const early = await p.evaluate(() => !globalThis.app);
    const is = early && await p.waitForFunction(() => document.querySelector('#list button'), null, { timeout: 60000 }).then(() => true, () => false); console.log(`${is ? 'ok' : 'WRONG'}: a tap before the app has started is done later`); if (!is) bad++;
  }
  await b.close(); server.close(); fs.rmSync(old, { recursive: true }); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
