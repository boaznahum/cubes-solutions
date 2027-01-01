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
    const rest = () => p.waitForFunction(() => document.querySelectorAll('#thumbs button').length === 6 && !/^(Reading|Analyzing|Waiting)/.test(document.getElementById('problem').textContent), null, { timeout: 90000 });
    await p.setInputFiles('#files', Q.map(q => `${dir}${q[0]}.jpg`)); await rest(); await p.waitForTimeout(600); const alone = 6 - await p.locator('#thumbs button.bad').count(); let taps = 0;
    if (alone < 6) {
      await p.locator('#thumbs button.bad').first().click();
      for (; taps < 6 && await p.isVisible('#corners'); taps++) {
        const i = await p.evaluate(() => [...document.querySelectorAll('#thumbs button')].findIndex(b => b.classList.contains('bad'))), b = await p.locator('#big').boundingBox();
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
    const p = await page('', { look: { ...devices['iPhone 13'], viewport: { width: 320, height: 568 } } }), at = () => p.evaluate(() => { const b = document.getElementById('bankBack'), q = b.getBoundingClientRect(); return !!(b.compareDocumentPosition(document.getElementById('list')) & 4) && q.top >= 0 && q.bottom <= innerHeight && q.height >= 44 && document.elementFromPoint(q.x + q.width / 2, q.y + q.height / 2) === b && document.documentElement.scrollWidth <= innerWidth; }), got = [];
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
