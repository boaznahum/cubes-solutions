// The page in a phone-size browser.   NODE_PATH=$(npm root -g) node test/browser.cjs DIR|- [OUTDIR]
// PART=1..4: only that part, so that they can run at the same time (4: the photos).
// DIR: one cube of test/make_photos.py (1.jpg ... 6.jpg). OUTDIR: for pictures of the screens. APP=DIR: another copy of the page (build/preview.py).
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const own = path.join(__dirname, '..'), APP = process.env.APP || own, root = APP === own ? path.join(own, '../..') : APP, [given, out] = process.argv.slice(2), dir = given === '-' ? '' : given, TYPE = { html: 'text/html', txt: 'text/plain', js: 'text/javascript', css: 'text/css', svg: 'image/svg+xml', json: 'application/json' };
const server = http.createServer((q, r) => {
  let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html';
  if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f));
});
(async () => {
  await new Promise(r => server.listen(0, r));
  const url = `http://localhost:${server.address().port}${APP === own ? '/apps/2x2/' : '/'}`, b = await chromium.launch(), p = await (await b.newContext(devices['iPhone 13'])).newPage(), errors = [];
  p.on('pageerror', e => errors.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/404/.test(m.text())) errors.push(m.text()); });
  const shot = n => out && p.screenshot({ path: path.join(out, n + '.png') }), ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) errors.push(what); };
  const photos = [1, 2, 3, 4, 5, 6].map(k => path.join(dir, k + '.jpg'));
  const part = async n => { if (process.env.PART && process.env.PART !== n) return false; await p.goto(url); await p.evaluate(() => localStorage.clear()); await p.goto(url); return true; };
  // the test browser can't say anything: a short sound stands in for every clip, and every sentence gets a clip
  const n = 1200, wav = Buffer.alloc(44 + n * 2); wav.write('RIFF', 0); wav.writeUInt32LE(36 + n * 2, 4); wav.write('WAVEfmt ', 8); wav.writeUInt32LE(16, 16); wav.writeUInt16LE(1, 20); wav.writeUInt16LE(1, 22); wav.writeUInt32LE(8000, 24); wav.writeUInt32LE(16000, 28); wav.writeUInt16LE(2, 32); wav.writeUInt16LE(16, 34); wav.write('data', 36); wav.writeUInt32LE(n * 2, 40);
  const { sentences } = await import('../build/voice_list.mjs'), { readPage } = await import('../src/page.js'), all = sentences(readPage(fs.readFileSync(path.join(own, '../../guides/2x2/index.html'), 'utf8')).cases);
  await p.route('**/voice/index.json', r => r.fulfill({ json: Object.fromEntries(all.map((t, i) => [t, i + '.m4a'])) })); await p.route('**/voice/*.m4a', r => r.fulfill({ contentType: 'audio/wav', body: wav }));
  const kept = () => p.evaluate(() => JSON.parse(localStorage.getItem('2x2')));
  // to the next step: while the page speaks Next is off: Pause first, then Next
  const next = () => p.evaluate(async () => {
    const $ = id => document.getElementById(id), at = () => JSON.parse(localStorage.getItem('2x2')).at, was = at(); let tapped = false;      // one tap: the turns of the page come first (issue 157)
    for (let k = 0; at() === was; k++) { if (k > 5000) throw new Error('Next does not work'); if (tapped) { /* wait */ } else if (!$('next').disabled) { tapped = true; $('next').click(); } else if ($('pause').getAttribute('aria-label') === 'Pause') $('pause').click(); await new Promise(r => setTimeout(r, 5)); }
    window.strokes = 0;
  });
  // the cube never changes its size or place from step to step, and nothing is cut off
  const place = () => p.evaluate(() => { const r = document.querySelector('#cube').getBoundingClientRect(), t = document.querySelector('#title'), s = document.querySelector('#subtitle'); return { at: [r.x, r.y, r.width].map(Math.round).join(), cut: t.scrollWidth > t.clientWidth + 1 ? t.textContent : s.scrollHeight > s.clientHeight + 2 ? s.textContent : '' }; });
  const end = async name => { let k = 0; const seen = new Set(), cut = new Set(), look = async () => { const o = await place(); seen.add(o.at); if (o.cut) cut.add(o.cut); }; await look(); const done = () => ok(seen.size === 1 && !cut.size, `${name}: the cube stays where it is: ${[...seen].slice(0, 4).join(' | ')}${cut.size ? ', cut off: ' + [...cut].slice(0, 4).join(' | ') : ''}`); while (await p.textContent('#title') !== 'Solved!') { await next(); await look(); if (++k > 400) throw new Error('no end'); } await p.waitForTimeout(150); done(); console.log(`${name}: ${k} times Next, then "Solved!"`); };
  const choose = async k => { await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(k).click(); await p.waitForSelector('#guide:not([hidden])'); };
  const rest = () => p.waitForFunction(() => document.querySelector('#pause').getAttribute('aria-label') === 'Repeat' && !document.querySelector('#next').disabled, null, { timeout: 60000 });
  const fitsScreen = async what => { const o = await p.evaluate(() => { const r = id => document.getElementById(id).getBoundingClientRect(), c = r('cube'), b = r('bar'), s = r('subtitle'), t = r('title'); return { cube: Math.round(c.width), ok: c.top >= s.bottom - 1 - (c.right <= s.left ? 1e4 : 0) && c.bottom <= Math.max(b.top, c.right <= b.left ? innerHeight : 0) + 1 && b.bottom <= innerHeight + 1 && document.getElementById('title').scrollWidth <= document.getElementById('title').clientWidth + 1 && document.documentElement.scrollWidth <= innerWidth && t.top >= 0 }; }); ok(o.ok && o.cube > 150, `${what}: everything on one screen, the cube is ${o.cube} pixels wide`); };

  if (await part('1')) {                                             // a whole cube, beginner: the start, a piece, a slow row; then the end
    await p.click('#choose'); await p.waitForSelector('#list button'); await shot('8-bank'); await p.click('#bankBack'); await choose(6);
    await rest(); await shot('9-start'); await fitsScreen('the start');
    const seen = new Set();
    for (let k = 0; k < 90 && seen.size < 6; k++) { await next(); const kind = await p.evaluate(() => { const t = document.querySelector('#title'); return /^Step/.test(document.querySelector('#where').textContent) && (t.className !== 'big' ? /its place/.test(t.textContent) ? 'compare' : /-.*corner$/.test(t.textContent) ? 'corner' : /first corner/.test(t.textContent) ? 'first' : 'step' : t.children.length > 6 ? 'long' : t.children.length > 2 ? 'row' : null); }); if (kind && !seen.has(kind)) { seen.add(kind); await p.evaluate(() => document.querySelector('#pause').getAttribute('aria-label') === 'Go on' && document.querySelector('#pause').click()); await rest(); await shot('A-' + kind); await fitsScreen(kind); } }
    await p.click('#lostBtn'); await shot('B-lost'); let back = 0; while (!(await p.locator('#lostNo').isDisabled())) { await p.click('#lostNo'); back++; } ok(back > 5, `lost: ${back} turns back to the start`); await p.click('#lostYes'); await end('a whole cube, beginner, from the start again after being lost'); await shot('C-solved');
  }
  if (await part('2')) {                                             // one after the other: no turn while a sentence is said; Pause; the other way; opened again
    await choose(4); await p.click('[data-way=advanced]');
    await p.evaluate(() => { window.both = 0; window.turns = 0; let saying = 0; const V = HTMLMediaElement.prototype, play = V.play; V.play = function () { saying++; const over = () => { saying--; this.removeEventListener('ended', over); this.removeEventListener('pause', over); }; this.addEventListener('ended', over); this.addEventListener('pause', over); return play.call(this); };
      const c = document.querySelector('#cube').getContext('2d'), alpha = Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype, 'globalAlpha'); Object.defineProperty(c, 'globalAlpha', { get() { return alpha.get.call(c); }, set(v) { if (v === .3) { window.turns++; if (saying > 0) window.both++; } alpha.set.call(c, v); } }); });
    await rest(); await p.click('#next'); await rest(); await p.click('#next'); await p.waitForTimeout(500);
    ok(await p.locator('#next').isDisabled(), 'Next is off while the app speaks and turns'); await rest();
    const [turns, both] = await p.evaluate(() => [window.turns, window.both]); ok(turns > 5 && both < 3, `voice and turn never together: ${turns} pictures while turning, ${both} of them while a clip played`); await shot('D-advanced');
    await p.click('#next'); await p.waitForTimeout(150); await p.click('#pause'); const t1 = await p.textContent('#subtitle'), on = await p.locator('#next').isEnabled(); await p.waitForTimeout(1200); ok(on && t1 === await p.textContent('#subtitle') && await p.getAttribute('#pause', 'aria-label') === 'Go on', 'Pause holds it and turns Next on'); await p.click('#pause'); await rest();
    const w = await kept(); await p.click('[data-way=beginner]'); await rest(); const v = await kept(); ok(v.parts.length === 2 && v.at <= w.at && v.at > 0, `the other way, from the start of this round: step ${w.at} -> ${v.at}`); await next(); await next();
    const before = await p.textContent('#title'), k = (await kept()).at; await p.reload(); await p.waitForTimeout(600); ok(await p.locator('#guide').isVisible() && await p.textContent('#title') === before, 'a reload: the same cube, where it was'); await shot('E-again');
    await p.goto(p.url().split('#')[0]); await p.waitForTimeout(300); await p.click('#mine'); await p.locator('#mineList .pick').first().click(); await p.waitForSelector('#guide:not([hidden])'); ok(await p.textContent('#title') === before && (await kept()).at === k, 'and it goes on where it was'); await end('the last layer, both ways');
  }
  if (await part('3')) {                                             // step 1: an arrow for every turn while the words are said, and none in a step without a turn
    await p.evaluate(() => { window.strokes = 0; const c = document.querySelector('#cube').getContext('2d'), s = c.stroke; c.stroke = function () { window.strokes++; return s.call(this); }; });
    const seen = {}, others = [];
    for (const k of [7, 8, 9]) {
      await choose(k);
      for (let i = 0; i < 60 && !/^Step 2/.test(await p.textContent('#where')); i++) {
        const t = (await p.textContent('#title')).trim(), turn = /^[UDFBRL]['2]?$/.test(t); await (turn ? p.waitForFunction(() => window.strokes, null, { timeout: 9000 }).catch(() => 0) : p.waitForTimeout(60)); await p.evaluate(() => { if (document.querySelector('#pause').getAttribute('aria-label') === 'Pause') document.querySelector('#pause').click(); });
        const n = await p.evaluate(() => window.strokes); if (/^B'?$/.test(t) && n) await shot('H-arrow'); if (!turn && n) others.push(t + ': ' + await p.textContent('#subtitle')); (seen[turn ? 'turn' : 'other'] ||= []).push(n > 0); await next();      // (it counts from the click: the next arrow can be there at once)
      }
      await p.goto(url); await p.evaluate(() => { localStorage.clear(); window.strokes = 0; const c = document.querySelector('#cube').getContext('2d'), s = c.stroke; c.stroke = function () { window.strokes++; return s.call(this); }; });
    }
    ok(seen.turn?.length > 5 && seen.turn.every(x => x) && others.every(t => /whole cube/.test(t)), `the arrow: at ${seen.turn?.filter(x => x).length} of ${seen.turn?.length} turns, at ${seen.other.filter(x => x).length} of ${seen.other.length} other steps (the whole cube turns) ${others}`);
  }
  if (await part('3')) {                                             // scramble, small and big screens
    await p.click('#scramble'); await p.waitForTimeout(200); await shot('F-scramble'); const m = await p.textContent('#mixMoves'); await p.click('#mixNew'); ok(m !== await p.textContent('#mixMoves'), 'another scramble: ' + await p.textContent('#mixMoves')); await p.click('#mixGo'); await p.waitForSelector('#guide:not([hidden])');
    await p.click('[data-way=advanced]'); for (let k = 0; k < 200 && !/^Step 2/.test(await p.textContent('#where')) && (await p.textContent('#title')).trim() !== 'Solved!'; k++) await next(); for (let tries = 0; await p.evaluate(() => document.querySelector('#title').children.length < 8); ) {      // (one scramble in six has nothing to do in Step 2, one in 160 is solved after Step 1: then another one)
      if (!/^Solved!/.test((await p.textContent('#title')).trim())) { await next(); continue; }
      if (++tries > 9) throw new Error('no scramble with a Step 2'); await p.goto(url); await p.evaluate(() => localStorage.clear()); await p.goto(url); await p.click('#scramble'); await p.waitForTimeout(200); await p.click('#mixGo'); await p.waitForSelector('#guide:not([hidden])'); await p.click('[data-way=advanced]'); await p.waitForTimeout(100);
    }
    for (const [width, height] of [[375, 547], [390, 664], [440, 796], [390, 600], [393, 480], [844, 340], [1200, 800]]) { await p.setViewportSize({ width, height }); await p.waitForTimeout(150); await fitsScreen(`${width}x${height}`); const long = await p.evaluate(all => { const s = document.querySelector('#subtitle'), was = s.textContent, bad = all.filter(t => { s.textContent = t; return s.scrollHeight > s.clientHeight + 2; }); s.textContent = was; return bad; }, all); ok(!long.length, `${width}x${height}: every sentence has room ${long.slice(0, 3).join(' | ')}`); await shot(`G-${width}x${height}`); }
    await p.setViewportSize({ width: 390, height: 664 }); await end('a scrambled cube, advanced');
  }
  if (dir && await part('4')) {                                      // the photos
    await shot('1-start');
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
    await p.click('#no'); await p.locator('#thumbs > div > button').first().click(); await shot('6-corners'); await p.click('#cornersOk'); await p.waitForSelector('#check:not([hidden])');
    await p.click('#no'); await p.locator('#thumbs > div > button').first().click(); await p.click('#remove'); await p.setInputFiles('#files', photos.slice(1, 2)); await p.waitForFunction(() => /^Photos \d and \d seem/.test(document.querySelector('#problem').textContent), null, { timeout: 60000 }); ok(true, await p.textContent('#problem')); await shot('7-twice');
    await p.locator('#thumbs > div > button').first().click(); await p.click('#remove'); await p.setInputFiles('#files', photos.slice(0, 1)); await p.waitForSelector('#check:not([hidden])', { timeout: 60000 });
    await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); await p.click('[data-way=advanced]'); await end('photos, advanced');
  }
  await b.close(); server.close(); console.log(errors.length ? 'ERRORS\n' + errors.join('\n') : 'no errors'); process.exit(errors.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
