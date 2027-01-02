// A cube from real photos (test/sets/white-shine), saved by one version of the 3x3 app, goes on in another one: same address, same storage (#140).
//   NODE_PATH=$(npm root -g) node tools/beginner-3x3/app_test/upgrade.cjs OLD_CHECKOUT NEW_CHECKOUT
// Prints both versions and lists, "same place: true", the list after saving again, and the page errors. Exit 1: not the same place, a cube is lost, or an error.
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [OLD, NEW] = process.argv.slice(2).map(a => path.resolve(a)), TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml' };
let root = OLD;
(async () => {
  const s = http.createServer((q, a) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { a.writeHead(e ? 404 : 200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream', 'cache-control': 'no-store' }); a.end(d); }); });
  await new Promise(r => s.listen(0, r));
  const url = `http://localhost:${s.address().port}/apps/beginner-3x3/`, b = await chromium.launch(), p = await (await b.newContext(devices['iPhone 13'])).newPage(), errors = [];
  p.on('pageerror', e => errors.push(e.message));
  const files = [1, 2, 3, 4, 5, 6].map(n => `${NEW}/apps/beginner-3x3/test/sets/white-shine/${n}.jpg`);
  const load = async () => { await p.goto('about:blank'); await p.goto(url); await p.waitForFunction(() => document.getElementById('choose')?.onclick, null, { timeout: 60000 }); await p.waitForTimeout(800); };
  const version = () => p.textContent('#version');
  const photos = async () => { await p.setInputFiles('#files', files); await p.waitForFunction(() => !document.getElementById('which').hidden || !document.getElementById('check').hidden, null, { timeout: 120000 });
    for (let i = 0; i < 5 && await p.isVisible('#which'); i++) { await p.locator('#cubes button').first().click(); await p.waitForTimeout(400); }
    await p.waitForSelector('#check:not([hidden])'); };
  const save = async name => { await p.click('#save'); await p.waitForSelector('.naming input'); await p.fill('.naming input', name); await p.keyboard.press('Enter'); await p.waitForSelector('.naming', { state: 'detached' }); };
  const list = async () => { await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); return p.locator('#mineList .pick').allTextContents(); };
  const state = () => p.evaluate(() => decodeURIComponent(location.hash));
  const next = () => p.evaluate(async () => { const $ = id => document.getElementById(id), at = () => location.hash, was = at(); let tapped = false; for (let k = 0; at() === was && k < 3000; k++) { if (!tapped && !$('next').disabled) { tapped = true; $('next').click(); } else if (!tapped && /^Pause/.test($('pause').getAttribute('aria-label'))) $('pause').click(); await new Promise(r => setTimeout(r, 10)); } });
  await load(); console.log('old version', await version()); await photos(); await save('From photos'); await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); await p.waitForFunction(() => /^#cube=/.test(location.hash)); await next(); await next(); const before = await state(); await p.click('#restart'); console.log('old list', await list());
  root = NEW; await load(); console.log('new version', await version()); const l = await list(); console.log('new list', l);
  await p.locator('#mineList .own .pick').first().click(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForFunction(() => /^#cube=/.test(location.hash)); const same = (await state()) === before; console.log('same place:', same, before.slice(0, 80), (await state()).slice(0, 80));
  await next(); await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.click('#restart');
  await photos(); await save('Again on new'); console.log('saved icon label:', await p.getAttribute('#save', 'aria-label')); await p.click('#no'); await p.click('#restart').catch(() => {}); await load(); const after = await list(); console.log('list after save on new', after);
  console.log('errors', errors); await b.close(); s.close(); process.exit(same && l.length === 1 && after.length === 1 && !errors.length ? 0 : 1);
})().catch(e => { console.error(e); process.exit(1); });
