// The page in a browser: no error, everything for the guiding on one screen without scrolling, English and Hebrew; >> runs through a whole cube, back after A and B, to the solved one.
//   node test/screen.cjs [folder for pictures]        about a minute
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..', '..', '..'), out = process.argv[2], TYPE = { html: 'text/html', js: 'text/javascript', json: 'application/json', css: 'text/css', svg: 'image/svg+xml', png: 'image/png' }, bad = [];
const server = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith(path.sep)) f += 'index.html'; fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(e ? '' : b); }); });
const SIZES = { phone: [390, 844], small: [320, 568], side: [844, 390] }, STOPS = [['d10', '', 'start'], ['d10', '1.2', 'centre'], ['d10', '1.3', 'centre2'], ['d10', '2.2', 'pair'], ['d10', '3.1', 'cross'], ['d05', 'A', 'A'], ['d03', 'B', 'B'], ['d06', '3.4', 'last']];
(async () => {
  await new Promise(r => server.listen(0, r)); const at = `http://localhost:${server.address().port}/apps/4x4/`, browser = await chromium.launch();
  const open = async ([width, height], lang, hash = '') => {
    const c = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: 1 }); await c.addInitScript(l => localStorage.setItem('4x4-lang', l), lang);
    const p = await c.newPage(); p.on('pageerror', e => bad.push(`${lang} ${hash}: ${e.message}`)); p.on('response', r => r.status() > 399 && !r.url().includes('favicon') && bad.push(`${r.status()} ${r.url()}`)); await p.goto(at + hash); await p.waitForFunction(() => document.getElementById('version').textContent && !document.querySelector('section#home[hidden]') || !document.getElementById('guide').hidden); return p;
  };
  const shot = async (p, name) => { if (out) await p.screenshot({ path: path.join(out, name + '.png') }); };
  /** What lies outside of the screen, or is cut. */
  const fits = (p, ids) => p.evaluate(ids => ids.flatMap(id => { const e = document.getElementById(id), r = e.getBoundingClientRect(); return !r.width || r.left < -1 || r.top < -1 || r.right > innerWidth + 1 || r.bottom > innerHeight + 1 ? [`#${id} is not whole on the screen`] : id === 'title' && e.scrollWidth > e.clientWidth + 1 ? ['the heading is cut'] : []; }), ids);
  const jobs = [];
  for (const [size, wh] of Object.entries(SIZES)) for (const lang of ['en', 'he']) jobs.push(async () => {
    const p = await open(wh, lang), say = (l, w) => l.forEach(x => bad.push(`${size} ${lang} ${w}: ${x}`)); await shot(p, `${size}-${lang}-home`);
    if (size !== 'side') { await p.click('#scramble'); await p.waitForFunction(() => document.getElementById('mixMoves').textContent); await shot(p, `${size}-${lang}-mix`); if (size === 'phone') say(await fits(p, ['mixMoves', 'mixCube', 'mixGo']), 'mix');
      await p.click('#mixBack'); await p.click('#choose'); await p.waitForSelector('#list button'); await shot(p, `${size}-${lang}-bank`); }
    const left = await p.evaluate(() => { const w = document.createTreeWalker(document.body, 4), l = []; for (let n; (n = w.nextNode());) if (!n.parentElement.closest('script, style, #version, #lang, #mixMoves, #pace') && /[A-Za-z]{4}/.test(n.data.replace(/GitHub/g, ''))) l.push(n.data.trim()); return l; }); if (lang === 'he' && left.length) say(left.map(t => 'English left: ' + t), 'texts');
    await p.context().close();
    for (const [cube, step, name] of STOPS) {
      const p = await open(wh, lang, `#ready=${cube}&step=${step}`); await p.waitForFunction(() => document.getElementById('subtitle').textContent); await p.waitForTimeout(2600); await p.click('#pause');
      say(await fits(p, ['where', 'title', 'steps', 'rolled', 'cube', 'bar', 'next', 'skip', 'movesBtn', 'lostBtn', 'restart']), name); await shot(p, `${size}-${lang}-${name}`); await p.context().close();
    }
  });
  // a whole run with >>, from page to page; the bar of steps goes back after A (Beginner) and after B
  for (const [cube, way, back] of [['d01', 'beginner', true], ['d03', 'advanced', true], ['d06', 'beginner', false]]) jobs.push(async () => {
    const p = await open(SIZES.phone, 'en', `#ready=${cube}&way=${way}&step=3.4`), seen = []; await p.waitForFunction(() => document.getElementById('subtitle').textContent);
    await p.evaluate(() => { window.parts = []; const s = document.getElementById('steps'); const look = () => { const i = [...s.children].findIndex(e => e.className === 'here'), l = window.parts; if (i >= 0 && l[l.length - 1] !== i) l.push(i); }; look(); new MutationObserver(look).observe(s, { attributes: true, subtree: true }); });
    for (let n = 0; n < 400; n++) { if (await p.evaluate(() => document.getElementById('skip').disabled && document.getElementById('next').disabled)) break; await p.evaluate(() => document.getElementById('skip').disabled || document.getElementById('skip').click()); await p.waitForTimeout(40); }
    const parts = await p.evaluate(() => window.parts), title = await p.textContent('#title'), went = parts.some((x, i) => i && x < parts[i - 1]);
    if (title !== 'Solved!') bad.push(`${cube} ${way}: ends at "${title}"`); if (went !== back) bad.push(`${cube} ${way}: the bar of steps ${went ? 'goes back' : 'never goes back'}: ${parts}`); await shot(p, `end-${cube}`); await p.context().close();
  });
  // Next, turn after turn: the text of a page and the cube go on; the other way; "I'm lost"; a reload
  jobs.push(async () => {
    const p = await open(SIZES.phone, 'en', '#ready=d08'); for (let n = 0; n < 12; n++) { await p.click('#next'); await p.waitForTimeout(150); }
    await p.click('[data-way=advanced]'); await p.click('#lostBtn'); await shot(p, 'lost'); await p.click('#lostNo'); await p.click('#lostYes'); await p.click('#pause').catch(() => {}); await p.waitForTimeout(300);
    const was = await p.textContent('#where'); await p.reload(); await p.waitForFunction(() => !document.getElementById('guide').hidden); if (await p.textContent('#where') !== was) bad.push(`a reload: "${await p.textContent('#where')}" in place of "${was}"`);
    await p.click('#restart'); await p.click('#mine'); await p.waitForSelector('#mineList .pick'); await shot(p, 'mine'); await p.context().close();
  });
  let k = 0; await Promise.all(Array.from({ length: 4 }, async () => { while (k < jobs.length) { const j = jobs[k++]; await j().catch(e => bad.push(e.message.split('\n')[0])); } }));
  await browser.close(); server.close(); console.log(bad.length ? [...new Set(bad)].join('\n') : `${Object.keys(SIZES).length} sizes, 2 languages, ${STOPS.length} places each; 3 whole runs`); process.exit(bad.length ? 1 : 0);
})();
