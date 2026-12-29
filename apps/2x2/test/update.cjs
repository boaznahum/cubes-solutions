// After a new version is pushed: GitHub Pages lets a browser keep each file for 10 minutes, so a reload can mix old and new files. Does the page still start, with the cube?
//   NODE_PATH=$(npm root -g) node test/update.cjs [COMMIT]       COMMIT: the version of before (if left out: the last one that was on the site with another src/app.js than this checkout's)
const { chromium, devices } = require('playwright'), { execFileSync } = require('child_process'), http = require('http'), fs = require('fs'), os = require('os'), path = require('path'), root = path.join(__dirname, '../../..'), before = process.argv[2] || wasLive();
/** What was on the site, from GitHub's successful builds, the newest first. Not from git log: a commit of a branch never was live, and may not even start; --first-parent finds such ones too, because the merges are made on the branches. */
function wasLive() {
  const git = (...a) => execFileSync('git', ['-C', root, ...a], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }), app = 'apps/2x2/src/app.js', now = git('hash-object', path.join(root, app)).trim();
  git('fetch', '-q', 'origin', 'main');
  for (let page = 1; page <= 10; page++) {
    const live = execFileSync('gh', ['api', `repos/boaznahum/cubes-solutions/actions/runs?branch=main&status=success&event=dynamic&per_page=100&page=${page}`, '--jq', '.workflow_runs[] | select(.name == "pages build and deployment") | .head_sha'], { encoding: 'utf8' }).split('\n').filter(Boolean); if (!live.length) break;
    for (const c of live) { let is = now; try { is = git('rev-parse', `${c}:${app}`).trim(); } catch { /* not in this clone */ } if (is !== now) return c; }
  }
  throw new Error('no older version found on the site: give the COMMIT');
}
console.log(`the version of before: ${before.slice(0, 8)}`);
const old = fs.mkdtempSync(path.join(os.tmpdir(), 'before-')); execFileSync('sh', ['-c', `git -C "$1" archive "$2" apps/2x2 apps/shared guides/2x2 guides/assets | tar x -C "$3"`, 'sh', root, before, old]);
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json' }; let from = old, bad = 0;
const server = http.createServer((q, r) => {
  let f = path.join(from, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  const data = fs.readFileSync(f), tag = `"${require('crypto').createHash('sha1').update(data).digest('hex')}"`, head = { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream', 'cache-control': 'max-age=600', etag: tag };
  if (q.headers['if-none-match'] === tag) { r.writeHead(304, head); return r.end(); } r.writeHead(200, head); r.end(data);
});
server.listen(0, async () => {
  { const own = [...fs.readFileSync(path.join(root, 'apps/2x2/index.html'), 'utf8').matchAll(/<link rel="stylesheet" href="([^"]+)"/g)].map(m => m[1]).filter(f => !f.startsWith('../')); console.log(`${own.length ? 'WRONG' : 'ok'}: the looks are in the page itself ${own}`); if (own.length) bad++; }      // Boaz, issue 45
  const b = await chromium.launch(), url = `http://localhost:${server.address().port}/apps/2x2/`;
  for (const how of ['reload', 'opened again']) {
    from = old; const p = await (await b.newContext(devices['iPhone 13'])).newPage(), ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${how}: ${what}`); if (!is) bad++; }, errors = []; p.on('pageerror', e => errors.push(e.message));
    await p.goto(url); await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(5).click(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(400);
    await p.addInitScript(() => { if (!location.protocol.startsWith('http')) return; const look = () => { const l = [...document.querySelectorAll('#ways svg')].map(e => e.getBoundingClientRect().height), was = +sessionStorage.high || 0; if (l.length) sessionStorage.high = Math.max(was, ...l); requestAnimationFrame(look); }; look(); });
    from = root; if (how === 'reload') await p.reload(); else { await p.goto('about:blank'); await p.goto(url); } await p.waitForTimeout(2500);
    const high = await p.evaluate(() => +sessionStorage.high || 0); ok(high < 60, `the buttons of the first screen are never without their looks (a symbol was at most ${Math.round(high)} px)`);
    ok(!errors.length, `no error ${errors}`); const there = await p.locator('#guide').isVisible() || await p.locator('#mine').isVisible().catch(() => false) || await p.locator('#resume').isVisible().catch(() => false); ok(there, 'the cube is there');
    if (how !== 'reload' && !/no-cache/.test(fs.readFileSync(path.join(old, 'apps/2x2/index.html'), 'utf8'))) { console.log('that version could not ask for the newest files yet: it may stay old for 10 minutes'); continue; }
    const now = await p.evaluate(async () => (await (await fetch('src/app.js', { cache: 'force-cache' })).text()).length); ok(now === fs.readFileSync(path.join(root, 'apps/2x2/src/app.js'), 'utf8').length, 'and it is the new version');
  }
  // a slow connection: a tap before the app has started is not lost
  { const p = await (await b.newContext(devices['iPhone 13'])).newPage(); await p.route('**/src/*.js', async r => { await new Promise(f => setTimeout(f, 400)); r.continue(); }); await p.goto(url, { waitUntil: 'commit' }); await p.click('#scramble'); const early = await p.locator('#mix').isVisible(); await p.waitForTimeout(6000); const is = !early && await p.locator('#mix').isVisible(); console.log(`${is ? 'ok' : 'WRONG'}: a tap before the app has started`); if (!is) bad++; }
  await b.close(); server.close(); fs.rmSync(old, { recursive: true }); process.exit(bad ? 1 : 0);
});
