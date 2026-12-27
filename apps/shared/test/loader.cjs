// After an update a phone must not mix old and new files, the shared ones too (#140, #45): the loader of the page asks for the newest of every file that the app then uses.
//   NODE_PATH=$(npm root -g) node apps/shared/test/loader.cjs APP
// A shared file is changed between two visits, on a server that lets a browser keep each file for 10 minutes, as GitHub Pages does: the second visit must have the new one.
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..'), app = process.argv[2];
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml' }; let bad = 0, now = false; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${app}: ${what}`); if (!is) bad++; };
const server = http.createServer((q, r) => {
  let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  let data = fs.readFileSync(f); if (now && /apps\/shared\/\w+\.js$/.test(f)) data = Buffer.concat([data, Buffer.from('\n(globalThis.newest = globalThis.newest || []).push(import.meta.url.split("/").pop());\n')]);
  const tag = `"${require('crypto').createHash('sha1').update(data).digest('hex')}"`, head = { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream', 'cache-control': 'max-age=600', etag: tag }; if (q.headers['if-none-match'] === tag) { r.writeHead(304, head); return r.end(); } r.writeHead(200, head); r.end(data);
});
server.listen(0, async () => {
  const b = await chromium.launch(), p = await (await b.newContext(devices['iPhone 13'])).newPage(), url = `http://localhost:${server.address().port}/apps/${app}/`, asked = { fetch: new Set(), script: new Set() }, errors = []; p.on('pageerror', e => errors.push(e.message));
  p.on('request', r => { const f = /\/apps\/(.+\.js)$/.exec(r.url()); if (f && asked[r.resourceType()]) asked[r.resourceType()].add(f[1]); }); const ready = () => p.waitForFunction(() => document.getElementById('choose').onclick, null, { timeout: 30000 });
  await p.goto(url); await ready(); const not = [...asked.script].filter(f => !asked.fetch.has(f)), shared = [...asked.script].filter(f => f.startsWith('shared/')).map(f => path.basename(f));
  ok(asked.script.size > 5 && !not.length, `the loader asked for the newest of all ${asked.script.size} files that the app uses, ${shared.length} of them shared${not.length ? '; NOT of ' + not : ''}`);
  now = true; await p.goto('about:blank'); await p.goto(url); await ready(); const got = await p.evaluate(() => globalThis.newest || []), old = shared.filter(f => !got.includes(f)); ok(!old.length, `after an update the shared files are the new ones${old.length ? '; still old: ' + old : ''}`); ok(!errors.length, `no error ${errors}`);
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
});
