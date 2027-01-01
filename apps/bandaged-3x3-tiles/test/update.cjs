// After a new version is pushed: GitHub Pages lets a browser keep each file for 10 minutes, so a reload can mix old and new files. Does the page still start, and is it the new one? The version of before is made up: another number, another title, and a name that the new files don't know.
//   NODE_PATH=$(npm root -g) node test/update.cjs
const { chromium } = require('playwright'), fs = require('fs'), os = require('os'), path = require('path'), { ready, serve } = require('./site.cjs'), root = path.join(__dirname, '../../..'), old = fs.mkdtempSync(path.join(os.tmpdir(), 'before-')), APP = 'apps/bandaged-3x3-tiles';
const now = fs.readFileSync(path.join(root, APP, 'src/version.js'), 'utf8').match(/VERSION = '([^']+)'/)[1];
for (const d of [APP, 'apps/shared', 'guides/bandaged-3x3-tiles', 'guides/assets']) fs.cpSync(path.join(root, d), path.join(old, d), { recursive: true });
const change = (f, a, b) => { const n = path.join(old, APP, f), t = fs.readFileSync(n, 'utf8'); if (!t.includes(a)) throw new Error(`${f} has changed: ${a}`); fs.writeFileSync(n, t.replaceAll(a, b)); };
change('src/version.js', `'${now}'`, "'0.0'"); change('src/engine.js', 'pointsAt', 'looksAt'); change('src/engine.js', 'armOf', 'handOf'); change('src/guide.js', 'armOf', 'handOf'); change('src/lesson.js', 'armOf', 'handOf'); change('index.html', '<title>', '<title>Old ');
(async () => {
  let from = old, bad = 0; const { server, url } = await serve(() => from, true), b = await chromium.launch();
  for (const how of ['reload', 'opened again']) {
    from = old; const p = await (await b.newContext({ viewport: { width: 390, height: 664 } })).newPage(), errors = [], ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${how}: ${what}`); if (!is) bad++; }, version = () => p.textContent('#version'); p.on('pageerror', e => errors.push(e.message));
    await p.goto(url); await ready(p); ok(await version() === '0.0', 'first the version of before'); from = root; if (how === 'reload') await p.reload(); else { await p.goto('about:blank'); await p.goto(url); } await p.waitForTimeout(1500);
    ok(await ready(p).then(() => true, () => false), 'the page starts'); ok(await version() === now, `the new version: ${await version()}`); await p.click('#scramble'); await p.click('#mixGo'); ok(await p.waitForSelector('#guide:not([hidden])').then(() => true, () => false), 'a cube opens'); ok(!errors.length, `no error ${errors}`);
  }
  await b.close(); server.close(); fs.rmSync(old, { recursive: true }); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
