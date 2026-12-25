// The page in Hebrew on a phone: the button, right to left, moves left to right, no English left, every sentence has room, no English clip.
//   NODE_PATH=$(npm root -g) node test/hebrew_page.cjs [OUTDIR]
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..'), out = process.argv[2];
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json' };
const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const b = await chromium.launch(), p = await (await b.newContext({ ...devices['iPhone 13'], colorScheme: 'light' })).newPage(), { he, shown } = await import('../src/he.js'), { sentences } = await import('../build/voice_list.mjs'), { readPage } = await import('../src/page.js'), all = sentences(readPage(fs.readFileSync(path.join(root, 'guides/beginner-3x3/index.html'), 'utf8')).cases); let bad = 0; const asked = [];
  const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; }, shot = n => out && p.screenshot({ path: path.join(out, n + '.png') });
  p.on('pageerror', e => ok(false, e.message)); p.on('request', q => { if (/\/voice\//.test(q.url())) asked.push(q.url().replace(/.*\/voice\//, '')); });
  const english = async what => { const l = await p.evaluate(() => { const w = document.createTreeWalker(document.querySelector('main'), 4), l = []; for (let n; (n = w.nextNode());) if (n.parentElement.checkVisibility() && !n.parentElement.closest('#lang')) { const m = n.data.replace(/3x3/g, '').match(/[A-Za-z]{2,}/); if (m) l.push(n.data); } return l; }); ok(!l.length, `${what}: no English ${l.slice(0, 4).join(' | ')}`); const wide = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); ok(wide <= 0, `${what}: not wider than the screen`); };
  await p.goto(`http://localhost:${server.address().port}/apps/beginner-3x3/`); await p.waitForTimeout(300); ok(!(await p.locator('#lang').isVisible()), 'no Hebrew button without ?he'); await p.goto(`http://localhost:${server.address().port}/apps/beginner-3x3/?he`); await p.waitForTimeout(300); await shot('he-0-english'); asked.length = 0;
  await p.click('#lang'); await p.waitForTimeout(200); ok(await p.evaluate(() => document.documentElement.dir === 'rtl' && document.documentElement.lang === 'he'), 'right to left'); await english('first screen'); await shot('he-1-first');
  await p.click('#scramble'); await p.waitForTimeout(200); await english('scramble'); await shot('he-2-scramble'); await p.click('#mixBack');
  await p.click('#choose'); await p.waitForSelector('#list button'); await english('ready cubes'); await shot('he-3-bank'); await p.locator('#list button').nth(6).click();
  const pass = async () => { await p.evaluate(async () => { const $ = id => document.getElementById(id); if ($('next').disabled) $('pause').click(); for (let k = 0; k < 100 && $('next').disabled; k++) await new Promise(r => setTimeout(r, 20)); $('next').click(); }); await p.waitForTimeout(80); };
  const stages = new Set(), row = () => p.evaluate(() => { const t = document.querySelector('#title'); return t.children.length > 3 ? [...t.children].every((e, i, l) => !i || e.getBoundingClientRect().left > l[i - 1].getBoundingClientRect().left) : null; }); let rows = 0, wrong = 0;
  await p.waitForTimeout(400); await english('the start'); await shot('he-4-start');
  for (let k = 0; k < 330 && !/פתורה/.test(await p.textContent('#title')); k++) {
    await pass(); const w = await p.textContent('#where'), s = w.match(/\d/)?.[0], r = await row(); if (r !== null) { rows++; if (!r) wrong++; }
    if (s && !stages.has(s + (r !== null))) { stages.add(s + (r !== null)); await english(w + (r !== null ? ', a row of moves' : '')); await shot(`he-5-step${s}${r !== null ? '-row' : ''}`); }
  }
  ok(rows > 10 && !wrong, `${rows} rows of moves, ${wrong} of them not from left to right`); await english('the end');
  await p.click('#lostBtn'); await p.click('#lostNo'); await p.waitForTimeout(150); await english('lost'); await shot('he-6-lost'); await p.click('#lostYes');
  for (const [width, height] of [[375, 547], [390, 664], [390, 600], [393, 480], [844, 340]]) { await p.setViewportSize({ width, height }); await p.waitForTimeout(60); const long = await p.evaluate(all => { const s = document.querySelector('#subtitle'), was = s.textContent, l = all.filter(t => { s.textContent = t; return s.scrollHeight > s.clientHeight + 2; }); s.textContent = was; return l; }, all.map(t => shown(he(t)))); ok(!long.length, `${width}x${height}: every sentence has room ${long.slice(0, 3).join(' | ')}`); }
  await p.setViewportSize({ width: 390, height: 664 });
  ok(asked.every(f => f.startsWith('he/')), `only the Hebrew voice was asked for (${asked.length} files) ${asked.filter(f => !f.startsWith('he/')).slice(0, 3)}`);
  await p.reload(); await p.waitForTimeout(300); ok(await p.evaluate(() => document.documentElement.dir) === 'rtl', 'opened again: still Hebrew'); await p.click('#lang'); ok(/Take six photos/.test(await p.textContent('main')) && await p.evaluate(() => document.documentElement.dir) === 'ltr', 'and back to English');
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
});
