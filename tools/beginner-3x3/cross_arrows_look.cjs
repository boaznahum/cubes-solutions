// A sample for Boaz, not the app: step 4a with the real way of the pieces (three arrows) and a small picture of the cube after the moves, beside today's page.
//   NODE_PATH=$(npm root -g) node tools/beginner-3x3/cross_arrows_look.cjs OUTDIR      -> old-L.png new-L.png old-line.png new-line.png
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.resolve(__dirname, '../..'), out = process.argv[2];
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml' };
const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
const read = f => fs.readFileSync(path.join(root, 'apps/beginner-3x3/src', f), 'utf8'), js = body => ({ contentType: 'text/javascript', body });
server.listen(0, async () => {
  const b = await chromium.launch();
  await Promise.all([['L', '4a.1', 1], ['line', '4a.2', 0]].flatMap(([name, step]) => [false, true].map(async fresh => {
    const p = await (await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true })).newPage(); p.on('pageerror', e => console.log('ERROR', e.message));
    if (fresh) await p.route('**/src/guide.js*', r => { const t = read('guide.js'), a = "return moves.length > 1 ? [...now"; if (!t.includes(a)) throw new Error('rolls() has changed'); r.fulfill(js(t.replace(a, "return moves.length > 1 ? [['round', 'UF', 'UR', 'UB']] : false ? [...now"))); });
    // the page stands still when the arrows of the row are there: nothing turns, and nobody takes them away
    await p.route('**/src/app.js*', r => r.fulfill(js(read('app.js') + `
window.big = drawing; window.Drawing = Drawing; const grow = drawing.grow, play = drawing.play;
drawing.play = function (...a) { return window.still ? new Promise(() => {}) : play.apply(this, a); };
drawing.grow = async function (c, ...a) { const row = /F R U R' U' F'/.test(document.querySelector('#guide').innerText.replace(/\\s+/g, ' ')); if (row) { window.still = true; window.cube = c.copy(); } const was = await grow.call(this, c, ...a);
  if (row) { const kept = this.arrows; Object.defineProperty(this, 'arrows', { get: () => kept, set: () => {} }); this.again(); window.ready = true; } return was; };`)));
    await p.goto(`http://localhost:${server.address().port}/apps/beginner-3x3/#ready=c07&step=${step}`); await p.waitForSelector('#guide:not([hidden])'); await p.click('#sound');
    for (let k = 1; k < 90 && !await p.evaluate(() => window.ready); k++) { if (k % 9 === 0) await p.evaluate(() => { const n = document.querySelector('#next'); if (!n.disabled && !window.still) n.click(); }); await p.waitForTimeout(400); }
    if (!await p.evaluate(() => window.ready)) throw new Error('no arrows: ' + name); await p.waitForTimeout(500);
    if (fresh) await p.evaluate(name => {
      const box = document.createElement('div'), el = document.createElement('canvas'), word = document.createElement('div'), left = name === 'L'; box.style.cssText = `position:absolute;${left ? 'left' : 'right'}:0;top:0;width:78px;text-align:center;font-size:12px;color:var(--muted);border:1px solid var(--line);border-radius:10px;background:var(--card);padding:2px 0 0`;
      word.textContent = 'After'; el.style.cssText = 'display:block;width:66px;height:74px;margin:0 auto'; box.append(word, el); const home = document.querySelector('#cubebox'); home.style.position = 'relative'; home.append(box);
      const d = new window.Drawing(el, true); d.matters = window.big.matters; d.show(window.cube.copy().turn("F R U R' U' F'"), []);
    }, name);
    await p.waitForTimeout(400); await p.screenshot({ path: path.join(out, `${fresh ? 'new' : 'old'}-${name}.png`) });
  })));
  await b.close(); server.close();
});
