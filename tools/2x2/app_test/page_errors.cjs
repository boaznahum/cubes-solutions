// Why does the app's page not load? Opens the page of this checkout and prints each error with its stack, and the console. The tests only say "Timeout" then.
//   NODE_PATH=$(npm root -g) node tools/2x2/app_test/page_errors.cjs [APP]      APP: a folder of apps/, else 2x2
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..'), app = process.argv[2] || '2x2';
const TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml' };
const server = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])).replace(/\/$/, '/index.html'); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(0, async () => {
  const b = await chromium.launch(), p = await b.newPage(); let n = 0; p.on('pageerror', e => { n++; console.log('ERROR', e.message, '\n', e.stack); }); p.on('console', m => console.log('console:', m.text())); p.on('response', r => { if (r.status() >= 400) { n++; console.log(r.status(), r.url()); } });
  await p.goto(`http://localhost:${server.address().port}/apps/${app}/`); await p.waitForTimeout(3000); console.log(n ? `${n} errors` : 'no error'); await b.close(); server.close(); process.exit(n ? 1 : 0);
});
