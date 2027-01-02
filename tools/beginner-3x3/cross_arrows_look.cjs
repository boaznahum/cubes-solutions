// Pictures of the rows of the yellow cross (4a) in the app: the three pink edges, their arrows and the small "After", with the arrows and in the middle of a turn. To look at, not a test.
//   NODE_PATH=$(npm root -g) node tools/beginner-3x3/cross_arrows_look.cjs OUTDIR NAME=HASH[,he][,WIDTHxHEIGHT][,dark] ...      e.g. L=ready=c07&step=4a.1,he      -> NAME-1.png, NAME-2.png
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.resolve(__dirname, '../..'), [out, ...list] = process.argv.slice(2);
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml' };
const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const b = await chromium.launch();
  await Promise.all(list.map(async one => {
    const [, name, rest] = /^([^=]+)=(.*)$/.exec(one), [hash, ...how] = rest.split(','), [width, height] = (how.find(x => /^\d+x\d+$/.test(x)) || '390x760').split('x').map(Number);
    const p = await (await b.newContext({ viewport: { width, height }, deviceScaleFactor: 1, isMobile: true, hasTouch: true, colorScheme: how.includes('dark') ? 'dark' : 'light', locale: how.includes('he') ? 'he-IL' : 'en-US' })).newPage(); p.on('pageerror', e => console.log('ERROR', name, e.message));
    await p.route('**/src/app.js*', r => r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(path.join(root, 'apps/beginner-3x3/src/app.js'), 'utf8') + '\nwindow.big = drawing; window.turns = 0; const play = drawing.play; drawing.play = function (...a) { window.turns++; return play.apply(this, a); };' }));
    await p.goto(`http://localhost:${server.address().port}/apps/beginner-3x3/#${hash}`); await p.waitForSelector('#guide:not([hidden])'); await p.click('#sound');
    if (how.includes('he') && await p.evaluate(() => document.documentElement.lang !== 'he')) await p.evaluate(() => [...document.querySelectorAll('#guide button')].find(x => /עב/.test(x.textContent)).click());
    const shot = k => p.screenshot({ path: path.join(out, `${name}-${k}.png`) }), three = () => window.big.arrows.length === 3 && document.getElementById('after').style.visibility !== 'hidden';
    for (let k = 1; k < 100 && !await p.evaluate(three); k++) { if (k % 20 === 0) await p.evaluate(() => { const n = document.querySelector('#next'); if (!n.disabled) n.click(); }); await p.waitForTimeout(200); }
    if (!await p.evaluate(three)) { console.log('no arrows:', name); await shot(1); return; }
    await p.waitForTimeout(450); await shot(1); await p.evaluate(() => { window.turns = 0; }); await p.waitForFunction(() => window.turns > 0, null, { timeout: 9000 }).catch(() => console.log('no turn:', name)); await p.waitForTimeout(260); await shot(2);
  }));
  await b.close(); server.close();
});
