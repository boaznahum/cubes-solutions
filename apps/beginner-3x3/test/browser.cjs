// The page in a phone-size browser.   NODE_PATH=$(npm root -g) node test/browser.cjs DIR [OUTDIR]
// DIR: one cube of test/make_photos.py (1.jpg ... 6.jpg). OUTDIR: for pictures of the screens. APP=DIR: another copy of the page (build/preview.py).
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const own = path.join(__dirname, '..'), APP = process.env.APP || own, root = APP === own ? path.join(own, '../..') : APP, [dir, out] = process.argv.slice(2), TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', svg: 'image/svg+xml', json: 'application/json' };
const server = http.createServer((q, r) => {
  let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html';
  if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f));
});
(async () => {
  await new Promise(r => server.listen(0, r));
  const url = `http://localhost:${server.address().port}${APP === own ? '/apps/beginner-3x3/' : '/'}`, b = await chromium.launch(), p = await (await b.newContext(devices['iPhone 13'])).newPage(), errors = [];
  p.on('pageerror', e => errors.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/404/.test(m.text())) errors.push(m.text()); });
  const shot = n => out && p.screenshot({ path: path.join(out, n + '.png') }), ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) errors.push(what); };
  const photos = [1, 2, 3, 4, 5, 6].map(k => path.join(dir, k + '.jpg'));
  await p.goto(url); await shot('1-start');
  await p.setInputFiles('#files', photos.slice(0, 4)); await p.waitForFunction(() => /more to go/.test(document.querySelector('#problem').textContent), null, { timeout: 60000 }); await shot('2-four');
  const t = Date.now(); await p.setInputFiles('#files', photos.slice(4)); await p.waitForSelector('#check:not([hidden])', { timeout: 60000 }); console.log(`the last two photos: ${Date.now() - t} ms`);
  await p.waitForTimeout(200); await shot('3-check'); ok(await p.locator('#yes').isEnabled(), 'the cube can be solved: Yes is on');
  // tap squares all over the cube: the colour that the palette shows is the one of the true cube there
  const seen = {}, box = await p.locator('#checkCube').boundingBox();
  for (let x = .06; x < 1; x += .055) for (let y = .05; y < 1; y += .055) {
    const id = await p.evaluate(([x, y]) => { const c = document.querySelector('#checkCube'), r = c.getBoundingClientRect(); c.dispatchEvent(new MouseEvent('click', { clientX: r.left + x * r.width, clientY: r.top + y * r.height })); const on = document.querySelector('#palette:not([hidden]) [aria-pressed=true]'); return on && on.getAttribute('aria-label'); }, [x, y]);
    if (id) seen[id] = (seen[id] || 0) + 1;
  }
  ok(Object.keys(seen).length === 6, 'squares can be tapped, of all six colours: ' + JSON.stringify(seen));
  // a wrong colour is noticed, and can be put right
  await p.mouse.click(box.x + box.width * .5, box.y + box.height * .36); await shot('4-tapped');
  const was = await p.getAttribute('#palette [aria-pressed=true]', 'aria-label'), other = was === 'red' ? 'blue' : 'red';
  await p.click(`#palette [aria-label=${other}]`); await p.waitForTimeout(100); await shot('5-wrong'); ok(await p.locator('#yes').isDisabled() && (await p.textContent('#warn')).length > 20, 'a wrong colour: ' + await p.textContent('#warn'));
  await p.mouse.click(box.x + box.width * .5, box.y + box.height * .36); await p.click(`#palette [aria-label=${was}]`); ok(await p.locator('#yes').isEnabled(), 'and put right again');
  // corners by hand, and one face twice
  await p.click('#no'); await p.locator('#thumbs button').first().click(); await shot('6-corners'); await p.click('#cornersOk'); await p.waitForSelector('#check:not([hidden])');
  await p.click('#no'); await p.locator('#thumbs button').first().click(); await p.click('#remove'); await p.setInputFiles('#files', photos.slice(1, 2)); await p.waitForFunction(() => /Two photos/.test(document.querySelector('#problem').textContent), null, { timeout: 60000 }); ok(true, await p.textContent('#problem')); await shot('7-twice');
  await b.close(); server.close(); console.log(errors.length ? 'ERRORS\n' + errors.join('\n') : 'no errors'); process.exit(errors.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
