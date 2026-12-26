// The page in Hebrew, phone size: right to left, no English left on any screen, the moves not turned round, and the language changes in the middle.
//   NODE_PATH=$(npm root -g) node test/hebrew.cjs [OUTDIR]
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const root = path.join(__dirname, '../../..'), out = process.argv[2], TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml' };
const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html'); if (!fs.existsSync(f)) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
const errors = [], n = 2400, wav = Buffer.alloc(44 + n * 2); wav.write('RIFF', 0); wav.writeUInt32LE(36 + n * 2, 4); wav.write('WAVEfmt ', 8); wav.writeUInt32LE(16, 16); wav.writeUInt16LE(1, 20); wav.writeUInt16LE(1, 22); wav.writeUInt32LE(8000, 24); wav.writeUInt32LE(16000, 28); wav.writeUInt16LE(2, 32); wav.writeUInt16LE(16, 34); wav.write('data', 36); wav.writeUInt32LE(n * 2, 40);
server.listen(0, async () => {
  const b = await chromium.launch(), base = `http://localhost:${server.address().port}/apps/bandaged-5x5-step2/`;
  try {
    const list = fs.readFileSync(path.join(__dirname, '../voice/he/sentences.txt'), 'utf8').trim().split('\n').map(l => l.split('\t'));
    const open = async () => { const p = await b.newPage({ viewport: { width: 402, height: 714 }, deviceScaleFactor: 2, isMobile: true }); p.on('pageerror', e => errors.push(e.message));
      await p.route('**/voice/he/index.json', r => r.fulfill({ json: Object.fromEntries(list.map(([f, t]) => [t, f])) })); await p.route('**/voice/**/*.m4a', r => { asked.add(new URL(r.request().url()).pathname.split('/voice/')[1]); r.fulfill({ contentType: 'audio/wav', body: wav }); });
      await p.addInitScript(() => { window.byPhone = []; if (window.speechSynthesis) speechSynthesis.speak = u => { if (u.text) window.byPhone.push(u.text); setTimeout(() => u.onend && u.onend(), 50); }; }); return p; };
    const asked = new Set(), shot = (p, name) => out && p.screenshot({ path: path.join(out, `he-${name}.png`) });
    // the English that is seen: words of two letters and more that are no move
    const english = p => p.evaluate(() => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), bad = []; for (; w.nextNode();) { const e = w.currentNode.parentElement; if (e.closest('script,style,.lang') || !e.checkVisibility()) continue; const t = w.currentNode.data.replace(/GitHub/g, '').replace(/\b[UDFBLR]w(?![A-Za-z])|5x5/g, ''); if (/[A-Za-z]{2,}/.test(t)) bad.push(t.trim()); } return bad; });
    const look = async (p, name) => { const e = await english(p); if (e.length) errors.push(`${name}: English left: ${e.join(' | ')}`); const wide = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); if (wide > 0) errors.push(`${name}: ${wide} px too wide`); await shot(p, name); };
    const cube = async (p, i) => { await p.click('#choose'); await p.locator('#list button').nth(i).waitFor(); if (i === 0) await look(p, 'bank'); await p.locator('#list button').nth(i).click(); await p.waitForSelector('#guide:not([hidden])'); };
    const solve = async (p, name) => { let steps = 0; const seen = new Set(); for (const t0 = Date.now(); Date.now() - t0 < 170000;) {
      const s = await p.evaluate(() => ({ done: document.querySelector('#skip').hidden && document.querySelector('#next').disabled && document.querySelector('#pause span').dataset.en !== 'Pause', pause: document.querySelector('#pause span').dataset.en, next: !document.querySelector('#next').disabled, title: document.querySelector('#title').textContent, dir: document.querySelector('#title').className === 'big' && getComputedStyle(document.querySelector('#title')).direction }));
      const e = await english(p); if (e.length) errors.push(`${name}, step ${steps}: English left: ${e.join(' | ')}`); if (s.dir && s.dir !== 'ltr') errors.push('the moves run from right to left');
      if (s.done) return steps; if (s.next) { await p.click('#next'); steps++; } else if (s.pause === 'Pause') await p.click('#pause').catch(() => {}); if (errors.length > 5) return steps; } errors.push(`${name}: not at the end in 170 s`); return steps; };
    await Promise.all([(async () => {
      const p = await open(); await p.goto(base + '?lang=he'); await p.waitForSelector('html.ready'); if (await p.evaluate(() => getComputedStyle(document.body).direction) !== 'rtl') errors.push('not from right to left');
      await look(p, 'first'); await cube(p, 0); await p.waitForFunction(() => document.querySelector('#pause span').dataset.en === 'Repeat', null, { timeout: 30000 }); await look(p, 'start');
      await p.click('#next'); await p.waitForFunction(() => document.querySelector('#pause span').dataset.en === 'Repeat', null, { timeout: 30000 }); await look(p, 'cases');
      const by = await p.evaluate(() => window.byPhone); if (by.length) errors.push(`by the phone's voice: ${by[0]}`); if (![...asked].some(f => f.startsWith('he/'))) errors.push('no Hebrew clip');
      await p.click('#lostBtn'); await look(p, 'lost'); if (await p.locator('#lostNo').isEnabled()) { await p.click('#lostNo'); await look(p, 'lost-back'); } await p.click('#lostYes'); await p.click('#again'); await p.waitForTimeout(150); await look(p, 'again');
      // the other language in the middle, and back; it is kept
      await p.locator('#guide .lang').click(); await p.waitForTimeout(400); const en = await p.textContent('#next'), dir = await p.evaluate(() => document.documentElement.dir); if (en !== 'Next' || dir !== 'ltr') errors.push(`to English: ${en} ${dir}`); if (out) await p.screenshot({ path: path.join(out, 'he-to-english.png') });
      await p.locator('#guide .lang').click(); await p.waitForTimeout(400); if (await p.textContent('#next') !== 'הבא') errors.push('back to Hebrew'); await p.goto(base); await p.waitForSelector('html.ready'); if (await p.evaluate(() => document.documentElement.lang) !== 'he') errors.push('the language is not kept');
    })(), ...[[4, 'learn'], [10, 'quick'], [9, 'quick']].map(async ([i, way]) => { const p = await open(); await p.goto(base + '?lang=he'); await p.waitForSelector('html.ready'); await cube(p, i); if (way === 'quick') await p.click('[data-way=quick]'); console.log(`cube ${i}, ${way}: ${await solve(p, 'cube ' + i)} steps to the end`); await shot(p, `end-${i}`); })]);
    const e = await open(); await e.goto(base); await e.waitForSelector('html.ready'); if (await e.evaluate(() => document.documentElement.lang + document.documentElement.dir) !== 'enltr' || await e.textContent('#mine') !== 'My cubes') errors.push('English is not the first language');
  } catch (e) { errors.push(e.message); } finally { await b.close(); server.close(); }
  console.log(errors.length ? [...new Set(errors)].join('\n') : 'no errors'); process.exit(errors.length ? 1 : 0);
});
