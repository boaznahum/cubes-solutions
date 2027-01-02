// Is each issue of the Skewb app done? From outside, as a reader on a phone.   NODE_PATH=$(npm root -g) node test/comments.cjs [live] [issues] [NUMBER ...: only these]
// One test for each issue, by its number. It says FIXED or OPEN; that an issue is open is not an error.
// issues: also compares with GitHub: an open issue of the app without a test here, or live (../../shared/test/_live.cjs) and not done (exit 1 for each).
const { live } = require('../../shared/test/_live.cjs'), { execFileSync } = require('child_process'), { devices } = require('playwright'), { open, ready, next } = require('./site.cjs'), args = process.argv.slice(2), only = args.filter(a => /^\d+$/.test(a));
const GUIDE = '**/guides/skewb/index.html', state = p => p.evaluate(() => JSON.parse(localStorage.getItem('skewb'))), title = p => p.evaluate(() => document.getElementById('title').textContent.trim());
const few = l => [...new Set(l)].slice(0, 4).join(' | ');
/** Next, until the last page; look(p) on each. How many pages there were. */
async function walk(p, look) { for (let n = 0; n < 150; n++) { await look(p, n); if (await p.locator('#next').isDisabled()) return n + 1; await next(p); await p.waitForTimeout(25); } throw new Error('no end after 150 pages'); }
const TESTS = {
  147: { says: 'the solution comes from the guide', test: async ({ page }) => {
    // The page's own solution, on 60 random Skewbs, both ways; then what the reader hears when the guide was changed or can't be read
    const p = await page(), r = await p.evaluate(async () => {
      const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Cube, SOLVED } = await load('cube.js'), { script } = await load('guide.js'), { readPage } = await load('page.js');
      const { cases } = readPage(await (await fetch('../../guides/skewb/index.html')).text()), M = ['R', "R'", 'L', "L'", 'y', 'side']; let good = 0, all = 0;
      for (let n = 0; n < 60; n++) { const c = new Cube(SOLVED).turn(Array.from({ length: 40 }, () => M[Math.floor(Math.random() * 6)]).join(' ')); for (const way of ['beginner', 'advanced']) { all++; const s = script(c, cases, way); if (s[s.length - 1].after.solved() && !s.some(x => x.none)) good++; } }
      return [good, all];
    });
    const other = async change => { const q = await page('', { guide: change }); await q.waitForTimeout(500); return q.evaluate(() => { const n = document.getElementById('notice'); return n.hidden ? '' : n.textContent; }); };
    const words = await other(t => t.replace('Two corners next to each other', 'Two corners somewhere')), gone = await other(null);
    return [r[0] === r[1] && /has changed/.test(words) && /could not be read/.test(gone), `${r[0]} of ${r[1]} solved; other words in the guide: "${words}"; no guide: "${gone}"`];
  } },
  148: { says: 'the guiding, with ready Skewbs and a scramble', test: async ({ page }) => {
    const wrong = [], p = await page();
    // a scramble: the moves on the screen lead to the Skewb that is guided
    await p.click('#scramble'); await p.waitForSelector('#mixMoves li'); const rows = await p.locator('#mixMoves li').allInnerTexts();
    await p.click('#mixGo'); await p.waitForSelector('#guide:not([hidden])');
    const same = await p.evaluate(async rows => { const { Cube, SOLVED, CELLS } = await import(new URL('src/cube.js', location.href.split(/[?#]/)[0]).href); const c = new Cube(SOLVED); for (const r of rows) c.turn(r.replace(/then .*/s, '').match(/[RL]'?/g).join(' ') + (/turn left/.test(r) ? ' y' : /on its side/.test(r) ? ' side' : '')); const k = JSON.parse(localStorage.getItem('skewb')).parts[0].colours, inv = t => CELLS.map(id => t[id]).join(''); return inv(c.colours) === inv(k); }, rows);
    if (rows.length !== 5 || !same) wrong.push('the moves of the scramble give another Skewb than the one that is guided');
    // every ready Skewb to the end; the longest one page by page: nothing moves, nothing is cut
    const n = await p.evaluate(async () => (await (await fetch('cubes.json')).json()).length); let pages = 0;
    await Promise.all([0, 1, n - 1].map(async i => {
      const q = await page('', { quick: true, look: i === 1 ? { viewport: { width: 320, height: 640 }, hasTouch: true } : devices['iPhone 13'] }); await ready(q, i); let was = null;
      pages += await walk(q, async q => {
        const s = await q.evaluate(() => { const box = id => { const r = document.getElementById(id).getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(Math.round).join(); }, b = document.getElementById('bar').getBoundingClientRect(), w = document.getElementById('where'); return { cube: box('cube'), bar: box('bar'), below: b.bottom > innerHeight + 1, wide: document.documentElement.scrollWidth > innerWidth + 1, cut: w.scrollWidth > w.clientWidth + 1, title: document.getElementById('title').textContent }; });
        if (was && (s.cube !== was.cube || s.bar !== was.bar)) wrong.push(`the Skewb or the buttons move at "${s.title}"`); if (s.below || s.wide || s.cut) wrong.push(`${s.below ? 'the buttons are below the screen' : s.wide ? 'wider than the screen' : 'the line at the top is cut'} at "${s.title}"`); was = s;
      });
      if (!/Solved/.test(await title(q))) wrong.push(`ready Skewb ${i + 1} ends with "${await title(q)}"`); if (q.errors.length) wrong.push(...q.errors);
    }));
    return [!wrong.length, wrong.length ? few(wrong) : `the scramble is right, ${n} ready Skewbs, ${pages} pages looked at, nothing moves and nothing is cut`];
  } },
  149: { says: 'photos', test: async ({ page }) => {
    // As the reader does it: the six real photos of the solved Skewb, a finger on the four dots, "Is this your Skewb?". Drawn photos, scrambled ones and Hebrew: photo_page.cjs
    const p = await page(); if (!await p.locator('#files').count()) return [false, 'no photos yet'];
    const dir = require('path').join(__dirname, '../../../tools/skewb/photos/solved-'), W = 620, H = 827;      // the corners in a photo of this size; two of the faces are cut by its edge
    const Q = [['white-front-green-top', [110, 245], [584, 208], [579, 617], [132, 662]], ['red-front-green-top', [173, 165], [619, 135], [619, 568], [185, 598]], ['blue-front-yellow-top', [68, 132], [611, 134], [602, 612], [92, 614]], ['yellow-front-green-top', [213, 200], [619, 185], [619, 622], [223, 632]], ['green-front-white-top', [8, 133], [553, 130], [552, 608], [50, 610]], ['orange-front-green-top', [68, 263], [512, 225], [516, 617], [97, 654]]];
    const rest = () => p.waitForFunction(() => document.querySelectorAll('#thumbs > div').length === 6 && !/^(Reading|Analyzing|Waiting)/.test(document.getElementById('problem').textContent), null, { timeout: 90000 });
    await p.setInputFiles('#files', Q.map(q => `${dir}${q[0]}.jpg`)); await rest(); await p.waitForTimeout(600); const alone = 6 - await p.locator('#thumbs .bad > button').count(); let taps = 0;
    if (alone < 6) {
      await p.locator('#thumbs .bad > button').first().click();
      for (; taps < 6 && await p.isVisible('#corners'); taps++) {
        const i = await p.evaluate(() => [...document.querySelectorAll('#thumbs > div')].findIndex(b => b.classList.contains('bad'))), b = await p.locator('#big').boundingBox();
        for (const [x, y] of Q[i].slice(1)) { const at = [b.x + x * b.width / W, b.y + y * b.height / H]; await p.mouse.move(...at); await p.mouse.down(); await p.mouse.move(at[0] + 1, at[1], { steps: 2 }); await p.mouse.up(); }
        await p.click('#cornersOk'); await p.waitForTimeout(200);
      }
      await rest(); await p.waitForTimeout(900);
    }
    const there = await p.isVisible('#check'), got = there ? await p.evaluate(() => decodeURIComponent(location.hash).split('=')[1]) : '', cells = await p.evaluate(async () => (await import(new URL('src/cube.js', location.href.split(/[?#]/)[0]).href)).CELLS), solved = there && new Set(cells.map((id, k) => id[0] + got[k])).size === 6;
    return [solved && await p.isEnabled('#yes') && !p.errors.length, there ? `six real photos: ${alone} faces found by itself, ${taps} with the four dots; "Is this your Skewb?" shows the solved one: ${solved}` : `it stands: ${await p.textContent('#problem')}`];
  } },
  150: { says: 'the voice', test: async () => {
    // Each sentence that the app can say has its clip in both languages, and the clips play through the guiding: real_voice.cjs, voice_check.py. Here: the lists, against the app's sentences and the files
    const fs = require('fs'), path = require('path'), { sentences } = await import('../build/sentences.mjs'), all = sentences(), out = [];
    for (const dir of ['voice', 'voice/he']) { const d = path.join(__dirname, '..', dir), index = JSON.parse(fs.readFileSync(path.join(d, 'index.json'), 'utf8')); out.push(all.filter(t => index[t] && fs.existsSync(path.join(d, index[t]))).length); }
    return [out.every(n => n === all.length), `${all.length} sentences; with a clip: English ${out[0]}, Hebrew ${out[1]}`];
  } },
  151: { says: 'on the site, with links', test: async () => {
    // of this checkout, or with "live" of the site: links at the top of the guide and in both lists, no flag and no noindex
    const get = async f => { if (!args.includes('live')) return require('fs').readFileSync(require('path').join(__dirname, '../../..', f, 'index.html'), 'utf8'); const r = await fetch('https://boaznahum.github.io/cubes-solutions/' + f).catch(() => null); return r && r.ok ? r.text() : ''; };
    const [app, guide, main, apps] = await Promise.all(['apps/skewb/', 'guides/skewb/', 'guides/', 'apps/'].map(get)), item = (t, to) => (t.match(new RegExp(`<li><a href="${to}">[^]*?</li>`)) || [''])[0], top = /href="[^"]*apps\/skewb\/"/.test(guide.split('id="contents"')[0]);
    const lists = [item(main, '../apps/skewb/'), item(apps, 'skewb/')], ok = lists.map(t => !!t && !/construction/i.test(t)), hidden = !app || /noindex/.test(app);
    return [top && ok.every(Boolean) && !hidden, `a link at the top of the guide: ${top}; in both lists without a flag: ${ok}; search engines may show it: ${!hidden}`];
  } },
  152: { says: 'Hebrew', test: async ({ page }) => {
    const p = await page('', { quick: true }), left = [], english = () => p.evaluate(() => { const l = [], w = document.createTreeWalker(document.body, 4); for (let n; (n = w.nextNode());) { const e = n.parentElement; if (e.closest('script, style, [data-own], [dir=ltr]') || !e.checkVisibility()) continue; const t = n.data.replace(/GitHub|\b[RL]'?(?![a-z])/g, ''); if (/[A-Za-z]{2}/.test(t)) l.push(n.data.trim()); } return l; });
    await p.click('#lang'); await p.waitForTimeout(200); left.push(...await english()); const rtl = await p.evaluate(() => document.documentElement.dir); await p.click('#scramble'); await p.waitForTimeout(200); left.push(...await english()); await p.click('#mixBack');
    await ready(p, 6); const pages = await walk(p, async () => left.push(...await english()));
    const q = await page(); await ready(q, 4); for (let k = 0; k < 5; k++) await next(q); const was = (await state(q)).at; await q.click('#lang2'); await q.waitForTimeout(400); const he = /[א-ת]/.test(await q.textContent('#where')), kept = (await state(q)).at === was; await q.click('#lang2'); await q.waitForTimeout(400); const back = !/[א-ת]/.test(await q.textContent('#where')) && (await state(q)).at === was;
    return [rtl === 'rtl' && !left.length && he && kept && back && !p.errors.length && !q.errors.length, left.length ? `still English: ${few(left)}` : `${pages} pages in Hebrew, ${rtl}; changed while solving: ${he}, the same step: ${kept}, and back: ${back}`];
  } },
  188: { says: 'enter the Skewb by hand', test: async ({ page }) => {
    // One side and a fault; all of it, with the whole way, the reloads and small phones: hand.cjs, hand.mjs
    const p = await page(); if (!await p.locator('#byHand').count()) return [false, 'no "By hand"']; await p.click('#byHand'); const put = async (n, k) => { await p.click(`#hand [data-key=colour${k}]`); await p.locator('#hand .face button').nth(n).evaluate(e => e.click()); }, say = () => p.textContent('#hand .say');
    const squares = l => l.reduce((w, k, n) => w.then(() => put(n, k)), Promise.resolve()); await squares(['W', 'W', 'B', 'W', 'W']); await p.click('#hand [data-do=on]'); await put(0, 'W'); const early = await say(); await put(1, 'W'); const fault = await say(), framed = await p.locator('#hand .sides i.wrong').count(); await p.reload(); await p.waitForSelector('#hand:not([hidden])'); const kept = await p.locator('#hand .sides i.has').count(); await p.click('#hand [data-do=undo]'); const after = await say();
    return [/24 fields/.test(early) && /There are 6 white/.test(fault) && framed === 6 && kept === 7 && /24 fields/.test(after) && !p.errors.length, `"${early}", a fault: "${fault}", ${framed} squares framed; ${kept} there after a reload; one tap back: "${after}"`];
  } },
  256: { says: 'in the list of ready cubes, Back at the top, not at the bottom', test: async ({ page }) => {      // on a 320 px phone: whole on the screen when the list opens, still there at its end, and it leads to the first screen
    const p = await page('', { ...devices['iPhone 13'], viewport: { width: 320, height: 568 } }), at = () => p.evaluate(() => { const b = document.getElementById('bankBack'), q = b.getBoundingClientRect(); return !!(b.compareDocumentPosition(document.getElementById('list')) & 4) && q.top >= 0 && q.bottom <= innerHeight && q.height >= 44 && document.elementFromPoint(q.x + q.width / 2, q.y + q.height / 2) === b && document.documentElement.scrollWidth <= innerWidth; }), got = [];
    await p.click('#choose'); await p.waitForSelector('#list button'); got.push(await at()); await p.evaluate(() => scrollTo(0, 1e6)); await p.waitForTimeout(200); got.push(await at()); await p.click('#bankBack'); got.push(await p.isVisible('#photos')); return [got.every(Boolean) && !p.errors?.length, `first, at the end of the list, back: ${got}`];
  } },
  219: { says: 'a link opens a ready cube at a step', test: async () => new Promise(r => require('child_process').execFile('node', [require('path').join(__dirname, '../../shared/test/link.cjs'), 'skewb', ...(args.includes('live') ? ['live'] : [])], { encoding: 'utf8' }, (e, out) => r([!e, out.trim().replace(/\n/g, '; ')]))) },      // which page each link opens: link.mjs
  225: { says: 'a fourth speed, between normal and fast', test: async ({ page }) => { const p = await page(), l = []; await ready(p, 5); for (let k = 0; k < 4; k++) { l.push(await p.getAttribute('#speed', 'data-now')); await p.click('#speed'); } return [l.join() === 'normal,quick,fast,slow' && !p.errors.length, `the button: ${l}`]; } },
  204: { says: '"My Skewbs": Back at the top, not at the bottom', test: async ({ page }) => {
    // Twelve Skewbs with names on a 320 px phone: Back above the first row, whole on the screen when the list opens, and still there at its end; it works from both places
    const wrong = []; for (const he of [false, true]) { const p = await page(); await p.setViewportSize({ width: 320, height: 568 }); if (he) await p.click('#lang');
      await p.click('#choose'); await p.locator('#list button').first().click(); await p.waitForSelector('#guide:not([hidden])'); await p.evaluate(() => { const k = JSON.parse(localStorage.getItem('skewb')); localStorage.setItem('skewb-mine', JSON.stringify({ time: Date.now(), list: Array.from({ length: 12 }, (_, i) => ({ ...k, id: 'n' + i, name: 'Skewb ' + (i + 1), time: i + 1 })) })); }); await p.click('#restart');
      for (const end of [false, true]) { await p.click('#mine'); await p.waitForSelector('#mineList .own'); if (end) await p.evaluate(() => scrollTo(0, document.documentElement.scrollHeight)); await p.waitForTimeout(150);
        const r = await p.evaluate(() => { const b = document.getElementById('mineBack'), q = b.getBoundingClientRect(), h = document.querySelector('#library h2'), over = document.elementFromPoint(q.x + q.width / 2, q.y + q.height / 2); return { rows: document.querySelectorAll('#mineList .own').length, before: !!(b.compareDocumentPosition(document.getElementById('mineList')) & 4), there: q.top >= 0 && q.bottom <= innerHeight && over === b, high: q.height, cut: h.scrollWidth > h.clientWidth + 1 || document.documentElement.scrollWidth > 320, long: document.documentElement.scrollHeight > innerHeight }; });
        if (r.rows < 12 || !r.long || !r.before || !r.there || r.high < 44 || r.cut) wrong.push(`${he ? 'Hebrew' : 'English'}, ${end ? 'the end' : 'the start'} of the list: ${JSON.stringify(r)}`); if (process.env.SHOT) await p.screenshot({ path: `${process.env.SHOT}/mine${he ? '-he' : ''}${end ? '-end' : ''}.png` }); await p.click('#mineBack'); if (!await p.isVisible('#photos')) wrong.push('Back does not lead back'); }
      if (p.errors.length) wrong.push(p.errors.join()); } return [!wrong.length, wrong[0] || 'above the list, and there at its end too, in both languages'];
  } },
  201: { says: '"By hand" in the words of the Skewb: fields, no squares', test: async ({ page }) => {
    const said = []; for (const he of [false, true]) { const p = await page(); if (he) await p.click('#lang'); await p.click('#byHand'); const text = () => p.evaluate(() => [document.getElementById('hand').innerText, ...[...document.querySelectorAll('#hand [aria-label]')].map(e => e.getAttribute('aria-label'))].join(' | ')), t = [await text()]; await p.click('#hand [data-key=colourW]'); for (let n = 0; n < 5; n++) await p.locator('#hand .face button').nth(n).evaluate(e => e.click()); t.push(await text()); await p.click('#hand [data-do=on]'); await p.locator('#hand .face button').nth(0).evaluate(e => e.click()); t.push(await text()); await p.click('#hand [data-do=back]'); t.push(await text());
      const all = t.join(' | '); if (/square|cube|משבצ|קובי/i.test(all) || !(he ? /הזינו את הסקיוב/ : /Enter your Skewb/).test(all) || !(he ? /25 שדות/ : /25 fields/).test(all) || !(he ? /6 שדות לבנים/ : /6 white fields/).test(all)) said.push(all.slice(0, 300)); } return [!said.length, said[0] || 'both languages'];
  } },
  202: { says: 'the outline that a sentence names flashes, and no sentence ends in a colour', test: async ({ page }) => {
    // The first corner of a ready Skewb, voice off; every kind of sentence, Pause, Hebrew, reduced motion: flash.cjs
    const p = await page(); await p.evaluate(async () => { localStorage.setItem('skewb-sound', '{"on":false,"time":0}'); }); await p.reload(); await p.waitForFunction(() => document.getElementById('choose').onclick); await p.waitForTimeout(500);
    await p.evaluate(async () => { const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), P = Drawing.prototype, show = P.show; window.log = []; P.show = function (c, m = [], t) { if (this.el.id === 'cube') log.push([document.getElementById('subtitle').textContent, m.map(x => [x.colour, x.alpha ?? 1])]); return show.call(this, c, m, t); }; });
    await p.click('#choose'); await p.locator('#list button').nth(4).click(); await p.waitForSelector('#guide:not([hidden])'); const end = Date.now() + 90000; let r = [0, 0]; while (Date.now() < end && !(r[0] && r[1])) { await p.waitForTimeout(300); await p.evaluate(() => { const n = document.getElementById('next'); if (n.classList.contains('calls')) n.click(); });
      r = await p.evaluate(() => [['pink', 'orange'], ['cyan', 'cyan']].map(([word, colour]) => { const a = log.filter(l => l[0].includes('highlighted in ' + word)).map(l => l[1].find(m => m[0] === colour)?.[1]).filter(x => x !== undefined); let n = 0; for (let j = 2; j < a.length; j++) if (a[j - 1] < a[j - 2] && a[j - 1] <= a[j] && a[j - 1] < .5) n++; return n; })); }
    const ends = await p.evaluate(async () => { const { SAY } = await import(new URL('src/say.js', location.href.split(/[?#]/)[0]).href); return JSON.stringify([SAY, SAY.any(['white', 'red', 'green']), SAY.now(['white', 'red', 'green'])]).match(/: (pink|cyan)/g); }); return [r[0] > 0 && r[1] > 0 && !ends, `pink flashed ${r[0]} times, cyan ${r[1]}; sentences that end in a colour: ${ends ? ends.length : 0}`];
  } },
  203: { says: 'by hand, a side may be held any way round', test: async ({ page }) => {
    // One Skewb whose sides are all entered some way round; the rest: hand.cjs, hand.mjs
    const { SIDES } = await import('../src/hand.js'), { Cube, SOLVED } = await import('../src/cube.js'), c = new Cube(SOLVED).turn("R L' y R side L R' y L side R").colours, p = await page(); if (!await p.locator('#byHand').count()) return [false, 'no "By hand"']; await p.click('#byHand'); const faults = [];
    for (let n = 0; n < 6; n++) { const w = SIDES[n].cells.map(x => c[x[0]]), v = [...w]; [0, 1, 4, 3].forEach((to, i, ring) => { v[to] = w[ring[(i + 1 + n % 3) % 4]]; }); for (const [i, k] of v.entries()) { await p.click(`#hand [data-key=colour${k}]`); await p.locator('#hand .face button').nth(i).evaluate(e => e.click()); if (await p.locator('#hand .say.bad').count()) faults.push(await p.textContent('#hand .say')); } if (n < 5) await p.click('#hand [data-do=on]'); }
    const said = await p.textContent('#hand .say'); await p.click('#hand [data-do=on]'); const there = await p.isVisible('#check') && await p.isEnabled('#yes'); return [!faults.length && there && !p.errors.length, `${faults.length} faults ${faults[0] || ''}, "${said}", ${there ? 'and' : 'but not'} "Is this your Skewb?"`];
  } },
  196: { says: 'every picture comes back after the background', test: async ({ page }) => {
    // The small pictures of the list and the hidden faces beside the Skewb; the photos and all other screens: picture_lost.cjs
    const p = await page(), wipe = sel => p.evaluate(async sel => { const sum = () => [...document.querySelectorAll(sel)].map(c => { const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let h = 0, n = 0; for (let i = 0; i < d.length; i++) { h = (h * 31 + d[i]) % 4294967291; n += d[i] > 0; } return n && h; }).join(), was = sum(); for (const c of document.querySelectorAll('canvas')) if (c.width) c.getContext('2d').clearRect(0, 0, c.width, c.height); const none = sum(); document.dispatchEvent(new Event('visibilitychange')); await new Promise(r => setTimeout(r, 500)); return was !== none && was === sum(); }, sel);
    await p.click('#choose'); await p.waitForSelector('#list canvas'); await p.waitForTimeout(400); const list = await wipe('#list canvas'); await p.click('#bankBack'); await p.click('#scramble'); await p.waitForTimeout(400); const faces = await wipe('#mixCube'); return [list && faces, `the small pictures of the list: ${list}, the Skewb with its hidden faces: ${faces}`];
  } },
  183: { says: 'a second tap on Next jumps to the next page', test: async () => { const r = require('child_process').spawnSync('node', [require('path').join(__dirname, 'second_tap.cjs'), ...(args.includes('live') ? ['live'] : [])], { encoding: 'utf8' }), l = r.stdout.trim().split('\n'); return [r.status === 0, `${l.filter(x => x.startsWith('ok')).length} of ${l.length} pages`]; } },
  178: { says: 'narrow phones: every sentence and title whole', test: async () => { const r = [['320', '568'], ['360', '640']].map(a => require('child_process').spawnSync('node', [require('path').join(__dirname, 'narrow.cjs'), ...a], { encoding: 'utf8' })); return [r.every(x => x.status === 0), r.map(x => x.stdout.trim().split('\n').map(l => l.slice(0, 90)).join('; ')).join('; ')]; } },
  163: { says: 'the speaker at the top', test: async ({ page }) => {
    // All that it does, with made-up clips: voice_button.cjs. Here: does the reader have it, and are there clips behind it?
    const p = await page(); await ready(p, 5); const there = await p.isVisible('#sound'), clips = ['voice/index.json', 'voice/he/index.json'].map(f => { try { return Object.keys(JSON.parse(require('fs').readFileSync(require('path').join(__dirname, '..', f), 'utf8'))).length; } catch { return 0; } });
    return [there && clips.every(n => n > 0), `the speaker is there: ${there}; sentences with a clip: English ${clips[0]}, Hebrew ${clips[1]}`];
  } },
  160: { says: 'the Skewb looks like the real one', test: async ({ page }) => {
    // The thick black gaps are gone, thin seams are there, and the yellow is the guide's: how much of the Skewb in the middle of the picture is black
    const p = await page(), r = await p.evaluate(async () => {
      const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing } = await load('draw.js'), { Cube, SOLVED } = await load('cube.js');
      const c = document.createElement('canvas'); c.style.width = '390px'; document.body.append(c); new Drawing(c).show(new Cube(SOLVED), []); await new Promise(x => setTimeout(x, 300));
      const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let black = 0, dark = 0, all = 0, yellow = 0;
      for (let k = 0; k < d.length; k += 4) { if (d[k + 3] < 250) continue; const m = Math.max(d[k], d[k + 1], d[k + 2]); all++; if (m < 45) black++; if (m < 110) dark++; if (d[k] > 200 && d[k + 1] > 200 && d[k + 2] < 90) yellow++; }
      return { black: black / all, dark: dark / all, yellow: yellow / all };
    });
    return [r.black < .02 && r.dark > .005 && r.yellow > .03, `black ${(r.black * 100).toFixed(1)} %, seams and black ${(r.dark * 100).toFixed(1)} %, the guide's yellow ${(r.yellow * 100).toFixed(1)} %`];
  } },
};
Object.assign(TESTS, require('../../shared/test/_common.cjs')('skewb'));
// The issues of all apps (tools/skewb/PLAN.md, line 13). One shared script or test of this app at a time: beside each other they are too slow for their time limits.
const LOCAL = ['_kept.mjs', '_click.cjs'], LIVE_TOO = ['_settings.cjs', '_top.cjs', 'features.cjs', 'hand.cjs'];
let turn = Promise.resolve(); const done_ = new Map(), once = (key, f) => { if (!done_.has(key)) done_.set(key, turn = turn.then(f, f)); return done_.get(key); };
const path = require('path'), APP = path.join(__dirname, '..'), SHARED = path.join(APP, '../shared/test');
const script = (file, more = []) => new Promise(done => require('child_process').execFile(file.endsWith('.py') ? 'python3' : process.execPath, [file, ...more], { cwd: APP, timeout: 600000, maxBuffer: 1 << 26 }, (e, out, err) => done(e ? (out + err).split('\n').filter(l => /WRONG|Error/.test(l)).slice(0, 3).join(' | ') || `${path.basename(file)} failed` : '')));
/** cmds: [script, ...its arguments]; 'live' is added for those that know it. */
const run = (says, ...cmds) => ({ says, test: () => once(JSON.stringify(cmds), async () => { for (const [file, ...more] of cmds) { const name = path.basename(file), live = args.includes('live') && (file.startsWith(SHARED) ? !LOCAL.includes(name) : LIVE_TOO.includes(name)) ? ['live'] : []; const r = await script(file, [...more, ...live]); if (r) return [false, r]; } return [true, cmds.map(c => path.basename(c[0])).join(', ') + ': all ok']; }) });
const shared = (says, file, ...more) => run(says, [path.join(SHARED, file), 'skewb', ...more]);
const PHOTOS = ['white-front-green-top', 'red-front-green-top', 'blue-front-yellow-top', 'yellow-front-green-top', 'green-front-white-top', 'orange-front-green-top'].map(n => path.join(APP, `../../tools/skewb/photos/solved-${n}.jpg`));
Object.assign(TESTS, {
  209: shared('each photo has a number and a trash, the texts name photos by number', '_numbers.cjs'),
  223: shared('after switching apps the step goes on where it was', '_reload.cjs'),
  224: { says: 'it pauses when the reader leaves', test: async ({ page }) => {      // Auto on, then the page is hidden: meanwhile no page turns
    const p = await page('', { quick: true }); await ready(p, 5); await p.getByRole('button', { name: /Auto/ }).first().click(); await p.waitForTimeout(1500);
    const see = () => p.evaluate(() => JSON.parse(localStorage.getItem('skewb')).at + ' ' + document.getElementById('subtitle').textContent), first = await see(); await p.waitForTimeout(6000); const ran = first !== await see();
    await p.evaluate(() => { Object.defineProperty(document, 'hidden', { configurable: true, value: true }); Object.defineProperty(document, 'visibilityState', { configurable: true, value: 'hidden' }); document.dispatchEvent(new Event('visibilitychange')); });
    await p.waitForTimeout(1500); const a = await see(); await p.waitForTimeout(6000); const b = await see();
    return [ran && a === b && !p.errors.length, !ran ? 'Auto did not go on even with the reader here' : a === b ? 'hidden: nothing goes on' : `hidden: it went on from "${a.slice(0, 40)}" to "${b.slice(0, 40)}"`];
  } },
  226: shared('a help that says how to use the app', 'help.cjs'),
  229: { says: '"Home" in place of "New cube"', test: async ({ page }) => { const p = await page(); await ready(p, 5); const t = (await p.textContent('#restart')).trim(); await p.click('#restart'); return [t === 'Home' && await p.isVisible('#photos') && !p.errors.length, `the button says "${t}"`]; } },
  230: run('one link "Tutorial", an introduction that can be skipped', [path.join(APP, 'test/tutorial.cjs')], [path.join(SHARED, '_slow.cjs'), 'skewb']),
  231: shared('"Back" at the top, beside "Home"', '_back.cjs'),
  232: shared('what a step has finished keeps its colours', '_kept.mjs'),
  257: shared('a list "Moves", and back to the same step', 'moves_page.cjs'),
  258: run('hidden faces near the Skewb, the Skewb large', [path.join(APP, 'test/view.cjs')]),
  259: run('the words and arrows first, then all moves on one page', [path.join(APP, 'test/script.mjs')]),
  260: { says: 'an axis and a ring when the whole Skewb turns', test: async () => { const a = await import('../src/arrows.js'), bad = ['y', "y'", 'side'].filter(m => !a.ring(m).some(x => x.axis)); return [!bad.length, bad.length ? `no axis for ${bad}` : "y, y' and side have an axis"]; } },
  261: { says: 'the six photos on one page', test: async ({ page }) => {
    const p = await page('', { look: { viewport: { width: 320, height: 568 }, hasTouch: true } }); await p.setInputFiles('#files', PHOTOS);
    await p.waitForFunction(() => document.querySelectorAll('#thumbs > div').length === 6 && !/^(Reading|Analyzing|Waiting)/.test(document.getElementById('problem').textContent), null, { timeout: 90000 });
    const r = await p.evaluate(() => [...document.querySelectorAll('#thumbs > div')].map(i => { const b = i.getBoundingClientRect(); return b.width > 20 && b.left >= 0 && b.right <= innerWidth; }));
    return [r.length === 6 && r.every(Boolean) && !p.errors.length, `${r.length} photos shown, ${r.filter(Boolean).length} whole within 320 px`];
  } },
  262: { says: '"Save" on "Is this your Skewb?"', test: async ({ page }) => {      // a solved Skewb entered by hand, saved, and there after a new load
    const { SIDES } = await import('../src/hand.js'), { SOLVED } = await import('../src/cube.js'), p = await page(); await p.click('#byHand');
    for (let n = 0; n < 6; n++) { for (const [i, x] of SIDES[n].cells.entries()) { await p.click(`#hand [data-key=colour${SOLVED[x[0]]}]`); await p.locator('#hand .face button').nth(i).evaluate(e => e.click()); } await p.click('#hand [data-do=on]'); }
    await p.waitForSelector('#check:not([hidden])'); await p.click('#save'); await p.getByRole('button', { name: 'OK', exact: true }).click(); await p.waitForTimeout(500);
    await p.goto(await p.evaluate(() => location.href.split('#')[0])); await p.waitForLoadState('networkidle'); await p.waitForTimeout(1000); await p.click('#mine'); await p.waitForTimeout(500); const t = (await p.locator('body').innerText()).includes('Skewb 1');
    return [t && !p.errors.length, `after Save and a new load "My Skewbs" ${t ? 'has' : 'lacks'} "Skewb 1"`];
  } },
  263: shared('on a phone held sideways all fits', 'sideways.cjs'),
  265: run('an arrow from the piece to its place', [path.join(APP, 'test/script.mjs')]),
  266: run('signs on the pieces: done, wrong, safe', [path.join(APP, 'test/signs.mjs')]),
  267: run('lessons during a step, and back', [path.join(APP, 'test/tutorial.cjs')], [path.join(APP, 'test/lesson.mjs')]),
  268: run('the best view for each step', [path.join(APP, 'test/view.cjs')]),
  271: run('a smooth zoom when hidden faces come or go', [path.join(APP, 'test/zoom.cjs')]),
  272: shared('the settings, with a switch for the signs', '_settings.cjs'),
  274: run('a click when a layer turns', [path.join(SHARED, '_click.cjs'), '']),      // its only argument is a folder for pictures
  275: shared('icons at the top', '_top.cjs'),
  276: run('the signs travel with their piece', [path.join(APP, 'test/signs.mjs')]),
  280: shared('the outlines stay during the turns', 'outlines.cjs'),
});
// The older issues of all apps: mostly one test each of features.cjs, named by its number or its words.
const feature = (says, word) => run(says, [path.join(APP, 'test/features.cjs'), word]), own = n => path.join(APP, 'test', n);
const first = async page => { const p = await page(); return [p, await p.locator('body').innerText()]; };
Object.assign(TESTS, {
  33: feature('fast play sequences', '(#82)'),
  38: { says: 'a button to the start of the step, then to the previous step', test: async ({ page }) => { const p = await page('', { quick: true }); await ready(p, 5); for (let i = 0; i < 14; i++) await next(p);
    const at = async () => (await state(p)).at, a = await at(); await p.click('#first'); await p.waitForTimeout(500); const b = await at(); await p.click('#first'); await p.waitForTimeout(500); const c = await at();
    return [a > b && b > c && !p.errors.length, `page ${a} -> ${b} -> ${c}`]; } },
  39: feature('all ways to start a Skewb in one row', 'one row'),
  42: shared('delete a Skewb with a trash', 'cubes.cjs'),
  50: { says: 'save a Skewb before it is started', test: a => TESTS[262].test(a) },
  57: run('photos that fit two Skewbs: which one', [own('hand.mjs')], [own('hand.cjs')]),
  65: run('a Skewb that cannot be solved is not started', [own('legal.mjs')], [own('hand.mjs')]),
  69: { says: '"Back" one page, then "Go on"', test: async ({ page }) => {      // the reader's way of #149 to "Is this your Skewb?", then Back
    let p; await TESTS[149].test({ page: async (...a) => (p = await page(...a)) }); await p.click('#no'); await p.waitForSelector('#onward', { state: 'visible', timeout: 10000 }); await p.click('#onward'); await p.waitForTimeout(800);
    const on = await p.isVisible('#check'); return [on && !p.errors.length, `Back, then "Go on" leads to the check again: ${on}`]; } },
  82: feature('">>" runs to the next sub-step', '(#82)'),
  90: { says: 'a short text says that the app is safe', test: async ({ page }) => { const [p, t] = await first(page); return [/photos stay on your phone/.test(t) && !p.errors.length, 'the line on the first screen']; } },
  94: run('voice off: the text rolls, and the pace can be set', [own('features.cjs'), 'the text rolls']),
  97: { says: 'the version number at the top', test: async ({ page }) => { const [p] = await first(page), t = (await p.textContent('#version')).trim(), y = (await p.locator('#version').boundingBox()).y; return [/^\d+\.\d+$/.test(t) && y < 60 && !p.errors.length, `"${t}" at y ${Math.round(y)}`]; } },
  107: run('photos in very uneven light', [own('read_photos.mjs'), '3', 'shine', '11', 'plastic'], [own('plastic.mjs'), '2'], [own('real_photos.mjs'), '20']),
  127: feature('the version takes no line of its own', '(#127)'),
  135: shared('a menu at the top left', 'menu.cjs'),
  312: shared('the last line of the rolling text after a turn of the phone', '_rolled.cjs'),
});
TESTS[146] = { says: 'the whole app', test: async ({ done }) => { const l = Object.keys(TESTS).filter(n => +n > 146), open = l.filter(n => !done[n]); return [!open.length, open.length ? `still open: ${open.map(n => '#' + n).join(', ')}` : 'all its stages are done']; } };
(async () => {
  const site = await open(args.includes('live') ? 'live' : '', false), done = {}; let bad = 0;
  /** A new phone. quick: turns and pauses of 30 ms, to go through many pages (Next never skips a turn; how a turn looks is for turns.cjs). guide: another page of the guide (null: it can't be read). */
  const page = async (query = '', { look = devices['iPhone 13'], guide, quick } = {}) => { if (guide === undefined) return site.page(query, look, quick ? p => p.route('**/pace.js', async r => { const a = await r.fetch(); return r.fulfill({ response: a, body: (await a.text()).replace(/^( *(?:turn|wholeTurn|halfTurn|afterTurn|outline|arrow|firstWords|beforeMoves): )[\d.]+/gm, '$130') }); }) : null); return site.page(query, look, p => p.route(GUIDE, async r => { if (!guide) return r.abort(); const a = await r.fetch(); return r.fulfill({ response: a, body: guide(await a.text()) }); })); };
  const numbers = Object.keys(TESTS).filter(n => !only.length || only.includes(n)).sort((a, b) => (a === '146') - (b === '146') || a - b), run = async n => { let r; try { r = await TESTS[n].test({ page, site, done }); } catch (e) { r = [false, 'ERROR ' + e.message.split('\n')[0]]; bad++; } done[n] = r[0]; console.log(`${r[0] ? 'FIXED' : 'OPEN '} #${n} ${TESTS[n].says}: ${r[1]}`); };
  await Promise.all(numbers.filter(n => n !== '146').map(run)); if (numbers.includes('146')) { if (only.length) console.log('#146 needs all the others'); else await run('146'); }
  if (args.includes('issues')) for (const i of JSON.parse(execFileSync('gh', ['api', 'repos/boaznahum/cubes-solutions/issues?state=open&labels=skewb-app&per_page=100'], { encoding: 'utf8' }))) {
    if (!TESTS[i.number]) { bad++; console.log(`WRONG #${i.number} has no test: ${i.title}`); } else if (live(i.labels.map(l => l.name), 'skewb') && done[i.number] === false) { bad++; console.log(`WRONG #${i.number} is live and not done`); }
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
