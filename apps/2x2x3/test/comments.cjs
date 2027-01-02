// Is each issue of the cube app done? From outside, as a reader on a phone.   NODE_PATH=$(npm root -g) node test/comments.cjs [live] [issues] [NUMBER ...: only these]
// One test for each issue, by its number. It says FIXED or OPEN; that an issue is open is not an error.
// issues: also compares with GitHub: an open issue of the app without a test here, or live (../../shared/test/_live.cjs) and not done (exit 1 for each).
const { live } = require('../../shared/test/_live.cjs'), { execFileSync } = require('child_process'), { devices } = require('playwright'), { open, ready, next, begun, drawn } = require('./site.cjs'), args = process.argv.slice(2), only = args.filter(a => /^\d+$/.test(a));
const GUIDE = '**/guides/2x2x3/index.html', state = p => p.evaluate(() => JSON.parse(localStorage.getItem('2x2x3'))), title = p => p.evaluate(() => document.getElementById('title').textContent.trim());
const few = l => [...new Set(l)].slice(0, 4).join(' | ');
/** A mixed cube that only one cube fits, in photos and by hand: colours by the name of the square. And its six drawn photos. */
const FACES = c => [...'UDFBRL'].map(f => ['11', '12', '21', '22', '31', '32'].slice(0, 'UD'.includes(f) ? 4 : 6).map(k => c[f + k]));
const oneFit = async () => { const { Cube, SOLVED } = await import('../src/cube.js'), { cubes: canBe } = await import('../src/hand.js'), { scramble } = await import('./solve.mjs'); for (let k = 1; k < 2000; k++) { const c = new Cube(SOLVED).turn(scramble(k)).colours; if (canBe(c).cubes?.length === 1) return c; } throw new Error('no cube that fits in one way only'); };
const sixPhotos = async p => drawn(p, FACES(await oneFit()));
/** Next, until the last page; look(p) on each. How many pages there were. */
async function walk(p, look) { for (let n = 0; n < 150; n++) { await look(p, n); if (/^(Solved!|פתורה!)$/.test(await title(p))) { if (n < 4) throw new Error(`only ${n + 1} pages`); return n + 1; } await next(p); await p.waitForTimeout(25); } throw new Error('no end after 150 pages'); }
const TESTS = {
  305: { says: "the QA's tests", test: async () => {
    // Every test file is run by the full test or by the test of an issue; the rest are helpers, or need photos made with Blender
    const fs = require('fs'), path = require('path'), helpers = ['ask.mjs', 'hand_cube.cjs', 'solve.mjs', 'site.cjs', 'sentences.mjs', 'show.mjs', 'sheet.py', 'live.cjs', 'frame_time.cjs', 'stress.py', 'make_photos.py', 'photos.py', 'qa.py'], text = fs.readFileSync(path.join(__dirname, 'qa.py'), 'utf8') + fs.readFileSync(__filename, 'utf8');
    const left = fs.readdirSync(__dirname).filter(f => /\.(py|c?m?js)$/.test(f) && !helpers.includes(f) && !text.includes(f)); return [!left.length, left.length ? 'nobody runs: ' + few(left) : 'each test file is run by qa.py'];
  } },
  309: { says: 'realistic pictures in the guide and the app', test: async () => { const there = require('fs').existsSync(require('path').join(__dirname, '../../../tools/2x2x3/real3d_guide.py')); return [there, there ? 'made by real3d_guide.py' : 'not yet: they wait for photos of the real puzzle']; } },
  103: { says: 'one name for the layer in the middle', test: async () => {      // "middle layer", "middle piece", as in the guide; never "second layer"
    const { all } = await import('./sentences.mjs'), guide = require('fs').readFileSync(require('path').join(__dirname, '../../../guides/2x2x3/index.html'), 'utf8'), other = /second layer|equator|slice/i, bad = all.filter(s => other.test(s)), n = all.filter(s => /middle (layer|piece)/i.test(s)).length;
    return [n > 0 && !bad.length && !other.test(guide), bad.length ? 'another name: ' + few(bad) : `"middle" in ${n} sentences of the app, no other name there; in the guide another name: ${other.test(guide)}`]; } },
  101: { says: 'no moves on the back in the cross', test: async () => {      // this cube has no cross; no move on the back or the left anywhere, in both ways
    const { steps } = await import('./sentences.mjs'), back = steps.flatMap(s => s.turn).filter(m => /^[BL]/.test(m)); return [steps.length > 100 && !back.length, `no cross here; ${steps.length} steps, moves on the back or the left: ${back.length}`]; } },
  311: { says: 'photos in uneven light with strong shine', test: async () => [false, 'better in 1.2, not done: on 48 unseen cubes 43 right with the first uneven light (90 of 100 wanted), the other kinds of light over 90, none wrong; measured by the App with photos.py'] },
  316: { says: 'no "Home gate": the name is "Launch position"', test: async () => { const fs = require('fs'), src = require('path').join(__dirname, '../src'), with_ = fs.readdirSync(src).filter(f => /\.(js|json|html|css)$/.test(f) && /home.?gate|שער הבית/i.test(fs.readFileSync(require('path').join(src, f), 'utf8'))); return [!with_.length, with_.length ? `still said in ${with_.join(', ')}` : 'this app never says "home gate"']; } },
  312: { says: 'the last line of the text stays whole after the phone is turned', test: () => run('', ['test/turned.cjs']).test() },
  301: { says: 'the solution comes from the guide', test: async ({ page }) => {
    // The page's own solution, on 60 random cubes, both ways; then what the reader hears when the guide was changed or can't be read
    const p = await page(), r = await p.evaluate(async () => {
      const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Cube, SOLVED } = await load('cube.js'), { script } = await load('guide.js'), { readPage } = await load('page.js');
      const { cases } = readPage(await (await fetch('../../guides/2x2x3/index.html')).text()), M = ['R2', "U'", 'F2', 'D', 'L2', 'E', 'B2', "D'"]; let good = 0, all = 0;
      for (let n = 0; n < 60; n++) { const c = new Cube(SOLVED).turn(Array.from({ length: 40 }, () => M[Math.floor(Math.random() * 8)]).join(' ')); for (const way of ['beginner', 'advanced']) { all++; const s = script(c, cases, way); if (s[s.length - 1].after.solved() && !s.some(x => x.none)) good++; } }
      return [good, all];
    });
    const other = async change => { const q = await page('', { guide: change }); await q.waitForTimeout(500); return q.evaluate(() => { const n = document.getElementById('notice'); return n.hidden ? '' : n.textContent; }); };
    const words = await other(t => t.replace(/right below/g, 'far below')), gone = await other(null);
    return [r[0] === r[1] && /has changed/.test(words) && /could not be read/.test(gone), `${r[0]} of ${r[1]} solved; other words in the guide: "${words}"; no guide: "${gone}"`];
  } },
  302: { says: 'the guiding, with ready cubes and a scramble', test: async ({ page }) => {
    const wrong = [], p = await page();
    await p.click('#scramble'); await p.waitForSelector('#mixMoves span'); const moves = (await p.locator('#mixMoves span').allInnerTexts()).join(' '); await p.click('#mixGo'); await begun(p);
    const same = await p.evaluate(async moves => { const { Cube, SOLVED, CELLS } = await import(new URL('src/cube.js', location.href.split(/[?#]/)[0]).href), look = t => CELLS.map(id => t[id]).join(''); return look(new Cube(SOLVED).turn('z2 ' + moves).colours) === look(JSON.parse(localStorage.getItem('2x2x3')).parts[0].colours); }, moves);
    if (!same || moves.split(' ').length !== 12) wrong.push('the moves of the scramble give another cube than the one that is guided');
    // every ready cube to the end; the longest one page by page: nothing moves, nothing is cut
    const n = await p.evaluate(async () => (await (await fetch('cubes.json')).json()).length); let pages = 0;
    await Promise.all([0, 1, n - 1].map(async i => {
      const q = await page('', { quick: true, look: i === 1 ? { viewport: { width: 320, height: 640 }, hasTouch: true } : devices['iPhone 13'] }); await ready(q, i); let was = null;
      const k = await walk(q, async q => {
        const s = await q.evaluate(() => { const box = id => { const r = document.getElementById(id).getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(Math.round).join(); }, b = document.getElementById('bar').getBoundingClientRect(), w = document.getElementById('where'); return { cube: box('cube'), bar: box('bar'), below: b.bottom > innerHeight + 1, wide: document.documentElement.scrollWidth > innerWidth + 1, cut: w.scrollWidth > w.clientWidth + 1, title: document.getElementById('title').textContent }; });
        if (was && (s.cube !== was.cube || s.bar !== was.bar)) wrong.push(`the cube or the buttons move at "${s.title}"`); if (s.below || s.wide || s.cut) wrong.push(`${s.below ? 'the buttons are below the screen' : s.wide ? 'wider than the screen' : 'the line at the top is cut'} at "${s.title}"`); was = s;
      });
      if (!/Solved/.test(await title(q))) wrong.push(`ready cube ${i + 1} ends with "${await title(q)}"`); if (q.errors.length) wrong.push(...q.errors);
    }));
    return [!wrong.length, wrong.length ? few(wrong) : `the scramble is right, ${n} ready cubes, ${pages} pages looked at, nothing moves and nothing is cut`];
  } },
  300: { says: 'set up: README, plan, its column in the list of features', test: async () => {
    const fs = require('fs'), dir = require('path').join(__dirname, '..'), bad = ['README.md', 'PLAN.md'].filter(f => !fs.existsSync(require('path').join(dir, f)));
    const list = fs.readFileSync(require('path').join(dir, '../../how-to-create-a-cube/CAPABILITIES.md'), 'utf8').split('\n'), head = list.find(l => /^\| Feature \|.*2x2x3 app/.test(l)) || '', k = head.split('|').findIndex(c => /2x2x3 app/.test(c));
    if (k < 0) bad.push('no column "2x2x3 app"'); else { const from = list.indexOf(head), rows = list.slice(from + 2); let empty = 0, todo = 0; for (const l of rows) { if (!l.startsWith('|')) break; const c = (l.split('|')[k] || '').trim(); if (/^\| \*\*[^|]*\|[\s|]*$/.test(l)) continue; if (!c) empty++; if (/^todo: built/.test(c)) todo++;      /* a todo with its issue, as the voice, is an answer */
      } if (empty) bad.push(`${empty} rows without an answer`); if (todo) bad.push(`${todo} rows wait for the QA's test`); }
    return [!bad.length, bad.length ? 'missing: ' + few(bad) : 'README, PLAN, and every row has its answer'];
  } },
  303: { says: 'the first screen: each way to a cube, and everything behind it, opens', test: async ({ page }) => {
    const wrong = [], ways = { scramble: '#mixMoves', choose: '#list button', byHand: '#hand .face', mine: '#library', learn: '#tutorial .lesson' };
    await Promise.all(Object.entries(ways).map(async ([id, sees]) => { const p = await page('', { quick: true }); if (!await p.isVisible('#' + id)) { wrong.push(`no button ${id}`); return; } await p.click('#' + id, { timeout: 20000 }).catch(() => wrong.push(`${id} can't be tapped`)); await p.waitForSelector(sees, { state: 'visible', timeout: 20000 }).catch(() => wrong.push(`${id} opens nothing`)); wrong.push(...p.errors); }));
    return [!wrong.length, wrong.length ? few(wrong) : Object.keys(ways).join(', ') + ': each one opens its page'];
  } },
  304: { says: 'photos', test: async ({ page }) => {
    // The reader's way, with drawn photos, all cases and Hebrew: photo_page.cjs. Realistic ones: photos.py. Here: the buttons are there, and a picture without a cube is not taken for one
    const p = await page(), there = await p.isVisible('#camera') && await p.locator('#files').count() === 1, one = await p.evaluate(() => { const c = document.createElement('canvas'); c.width = 300; c.height = 400; const g = c.getContext('2d'); g.fillStyle = '#999'; g.fillRect(0, 0, 300, 400); return c.toDataURL().split(',')[1]; });
    await p.setInputFiles('#files', [{ name: 'a.png', mimeType: 'image/png', buffer: Buffer.from(one, 'base64') }]); await p.waitForSelector('#thumbs .bad', { timeout: 60000 }); await p.waitForTimeout(500);
    return [there && /corners/.test(await p.textContent('#problem')) && !p.errors.length, `the buttons are there: ${there}; a picture without a cube: "${await p.textContent('#problem')}"`];
  } },
  308: { says: 'the voice', test: async ({ page }) => {
    // The clips themselves: voice_check.py, real_voice.cjs; the speaker: voice_button.cjs. Here: does every sentence have its clip, and does the reader have the speaker?
    const fs = require('fs'), path = require('path'); if (!fs.existsSync(path.join(__dirname, '../voice/index.json'))) return [false, 'no voice yet'];
    const { all } = await import('./sentences.mjs'), index = JSON.parse(fs.readFileSync(path.join(__dirname, '../voice/index.json'), 'utf8')), got = all.filter(t => index[t] && fs.existsSync(path.join(__dirname, '../voice', index[t]))).length, p = await page(); await ready(p, 6);
    const there = await p.isVisible('#sound'); return [got === all.length && there, `${got} of ${all.length} sentences have an English clip; the speaker is there: ${there}`];
  } },
  306: { says: 'on the site, with links', test: async () => {
    const live = async f => { const r = await fetch('https://boaznahum.github.io/cubes-solutions/' + f).catch(() => null); return r && r.ok ? r.text() : ''; };
    const [app, guide, main] = await Promise.all(['apps/2x2x3/', 'guides/2x2x3/', 'guides/'].map(live)), link = t => /href="[^"]*apps\/2x2x3\/?"/.test(t), top = link(guide.split('id="contents"')[0]);
    return [!!app && top && link(main), `the app is on the site: ${!!app}; a link at the top of the guide: ${top}; on the main page: ${link(main)}`];
  } },
  177: { says: 'Hebrew', test: async ({ page }) => {
    const p = await page('', { quick: true }), left = [], english = () => p.evaluate(() => { const l = [], w = document.createTreeWalker(document.body, 4); for (let n; (n = w.nextNode());) { const e = n.parentElement; if (e.closest('script, style, [data-own], [dir=ltr]') || !e.checkVisibility()) continue; const t = n.data.replace(/GitHub|\b[UDFBRLxyz][2']?(?![a-z])/g, ''); if (/[A-Za-z]{2}/.test(t)) l.push(n.data.trim()); } return l; });
    await p.click('#lang'); await p.waitForTimeout(200); left.push(...await english()); const rtl = await p.evaluate(() => document.documentElement.dir); await p.click('#scramble'); await p.waitForTimeout(200); left.push(...await english()); await p.click('#mixBack');
    await ready(p, 5); const pages = await walk(p, async () => left.push(...await english()));
    const q = await page(); await ready(q, 6); for (let k = 0; k < 5; k++) await next(q); const was = (await state(q)).at; await q.click('#lang2'); await q.waitForTimeout(400); const he = /[א-ת]/.test(await q.textContent('#where')), kept = (await state(q)).at === was; await q.click('#lang2'); await q.waitForTimeout(400); const back = !/[א-ת]/.test(await q.textContent('#where')) && (await state(q)).at === was;
    return [rtl === 'rtl' && !left.length && he && kept && back && !p.errors.length && !q.errors.length, left.length ? `not yet: ${few(left)}` : `${pages} pages in Hebrew, ${rtl}; changed while solving: ${he}, the same step: ${kept}, and back: ${back}${[...p.errors, ...q.errors].length ? '; ERRORS on the page: ' + few([...p.errors, ...q.errors]) : ''}`];
  } },
  196: { says: 'pictures come back after the background', test: async ({ page }) => {
    // Every canvas emptied, as a phone may do it; all screens, point for point: picture_lost.cjs. Here: a photo, and the cubes of the list
    const p = await page(), blank = sel => p.evaluate(async sel => { const full = () => [...document.querySelectorAll(sel)].filter(c => c.width && c.getContext('2d').getImageData(0, 0, c.width, c.height).data.some(v => v)).length, was = full(); for (const c of document.querySelectorAll(sel)) c.getContext('2d').clearRect(0, 0, c.width, c.height); const gone = full(); document.dispatchEvent(new Event('visibilitychange')); await new Promise(r => setTimeout(r, 600)); return [was, gone, full()]; }, sel);
    await p.setInputFiles('#files', (await sixPhotos(p))[0]); await p.waitForFunction(() => document.querySelectorAll('#thumbs canvas').length === 1 && !document.getElementById('problem').classList.contains('busy'), null, { timeout: 60000 });
    const photo = await blank('#thumbs canvas'); await p.click('#choose'); await p.waitForSelector('#list canvas'); await p.waitForTimeout(800); const list = await blank('#list canvas'), good = ([was, gone, now]) => was > 0 && gone === 0 && now === was;
    return [good(photo) && good(list), `emptied and drawn again: the photo ${good(photo)}, the ${list[0]} cubes of the list ${good(list)}`]; } },
  188: { says: 'enter the cube by hand', test: async ({ page }) => {
    // A mixed cube, from the button to the guiding, with a fault on the way. All the rest: hand.mjs, hand.cjs
    const p = await page('', { quick: true }), real = await oneFit(), { SIDES } = await import('../src/hand.js'), put = async (id, k = real[id]) => { await p.click(`#hand [data-key=colour${k}]`); await p.click(`#hand .face [data-key=${id}]`); };
    await p.click('#byHand'); let fault = '', early = 1; for (const [n, s] of SIDES.entries()) { if (n) await p.click('#hand [data-do=on]'); for (const [id] of s.cells) { if (id === SIDES[2].cells[0][0]) { await put(id, [...'BGRO'].find(k => k !== real[id])); early = await p.locator('#hand .say.bad').count(); } await put(id); } if (n === 3) await p.reload(); }
    const L = SIDES[5].cells[0][0]; await put(L, 'WYBGRO'.split('').find(k => k !== real[L])); fault = await p.textContent('#hand .say'); await put(L);
    await p.click('#hand [data-do=on]'); const right = await p.isEnabled('#yes'); await p.click('#yes'); await begun(p); const good = right && !early && /^There are \d/.test(fault) && !p.errors.length;
    return [good, `the cube goes through: ${right}; a wrong square is noticed at once: "${fault}" ${p.errors.join()}`];
  } },
  203: { says: 'by hand, a side may be held any way round', test: async ({ page }) => {
    // A mixed cube, each side entered turned: no fault on the way, and the check lets it through. A wrong colour is still refused (#189, hand.cjs)
    const p = await page('', { quick: true }), real = await oneFit(), { SIDES } = await import('../src/hand.js'), faults = []; await p.click('#byHand');
    for (const [n, s] of SIDES.entries()) { if (n) await p.click('#hand [data-do=on]'); let f = s.cells.map(([id]) => real[id]); if (f.length === 4) for (let k = 0; k <= n % 3; k++) f = [f[2], f[0], f[3], f[1]]; else if (n % 2) f = f.reverse(); for (const [i, [id]] of s.cells.entries()) { await p.click(`#hand [data-key=colour${f[i]}]`); await p.click(`#hand .face [data-key=${id}]`); if (await p.locator('#hand .say.bad').count()) faults.push(await p.textContent('#hand .say')); } }
    await p.click('#hand [data-do=on]'); const right = await p.isVisible('#check') && await p.isEnabled('#yes'); return [right && !faults.length && !p.errors.length, `each side turned: ${faults.length} false faults, goes on to "Is this your cube?": ${right} ${p.errors.join()}`];
  } },
  210: { says: 'on a small phone "Is this your cube?" fits on the screen', test: async ({ page }) => {
    // Six drawn photos. The same page with a twisted corner, and "None of these": SIZE=320,568 node test/photo_page.cjs
    const over = [];
    for (const [width, height, lang] of [[320, 568, 'en'], [375, 547, 'he']]) {
      const p = await page('', { look: { viewport: { width, height }, hasTouch: true } }); if (lang === 'he') await p.click('#lang');
      await p.setInputFiles('#files', await sixPhotos(p)); await p.waitForSelector('#check:not([hidden])', { timeout: 60000 }); await p.waitForTimeout(300);
      over.push([`${width} x ${height}, ${lang}`, await p.evaluate(() => Math.max(0, document.documentElement.scrollHeight - innerHeight))]);
    }
    return [over.every(([, n]) => n < 2), over.map(([w, n]) => `${w}: ${n} pixels too long`).join('; ')];
  } },
  209: { says: 'each photo has a number and a trash, the texts name photos by number', test: async ({ page }) => {
    // Two pictures without a cube; the reader's way with real faces, both of one face and a seventh photo: photo_page.cjs
    const wrong = [], said = [];
    for (const lang of ['en', 'he']) {
      const p = await page('', { look: { viewport: { width: 320, height: 568 }, hasTouch: true } }); if (lang === 'he') await p.click('#lang');
      const one = await p.evaluate(() => { const c = document.createElement('canvas'); c.width = 300; c.height = 400; const g = c.getContext('2d'); g.fillStyle = '#999'; g.fillRect(0, 0, 300, 400); return c.toDataURL().split(',')[1]; }), file = name => ({ name, mimeType: 'image/png', buffer: Buffer.from(one, 'base64') });
      const see = async (numbers, text) => { await p.waitForFunction(n => [...document.querySelectorAll('#thumbs b')].map(b => b.textContent).join('') === n && !document.getElementById('problem').classList.contains('busy'), numbers, { timeout: 60000 }); const t = await p.textContent('#problem'); said.push(t); if (!text.test(t) || /\bred\b|אדומ/.test(t)) wrong.push(`photos ${numbers}: "${t}"`); };
      await p.setInputFiles('#files', [file('a.png'), file('b.png')]); await see('12', /photos 1 and 2 |תמונות 1 ו-2 /);
      if (await p.locator('#thumbs .link').evaluateAll(l => l.length !== 2 || l.some(b => { const r = b.getBoundingClientRect(); return r.width < 44 || r.height < 44; }))) wrong.push('a trash is missing or too small');
      await p.locator('#thumbs .link').first().click(); if (!await p.isVisible('#photos')) wrong.push('the trash opens a page'); await see('2', /photo 2 |תמונה 2 /);
      await p.setInputFiles('#files', [file('c.png')]); await see('12', /1 (and|ו-)/); wrong.push(...p.errors);
    }
    return [!wrong.length, wrong.length ? few(wrong) : few(said)];
  } },
  211: { says: 'Auto plays the solution to the end', test: async ({ page }) => {
    // One tap, and it runs to the solved cube without Next; Pause holds it, a second tap goes back to Next. All the rest: auto.cjs
    const p = await page('', { quick: true }), at = async () => (await state(p)).at, on = () => p.getAttribute('#auto', 'aria-pressed'); await ready(p, 5); await p.click('#sound'); await p.evaluate(async () => { const { PACE } = await import(new URL('src/pace.js', location.href.split(/[?#]/)[0]).href); Object.assign(PACE, { sentence: 60, letter: 0, shortest: 60, nextPage: 60, autoBreak: 200, autoTurn: 50 }); });
    const seen = await p.locator('#auto').isVisible(); await p.click('#auto'); await p.waitForFunction(() => JSON.parse(localStorage.getItem('2x2x3')).at > 3, null, { timeout: 60000 }); await p.click('#pause'); const a = await at(); await p.waitForTimeout(1500); const held = await at() === a && await on() === 'true'; await p.click('#pause');
    await p.waitForFunction(n => JSON.parse(localStorage.getItem('2x2x3')).at > n, a, { timeout: 60000 }); await p.click('#auto'); await p.waitForFunction(() => /Repeat/.test(document.getElementById('pause').getAttribute('aria-label')), null, { timeout: 60000 }); await p.waitForTimeout(800); const b = await at(); await p.waitForTimeout(1200); const waits = await at() === b && await on() === 'false';
    await p.click('#auto'); const end = await p.waitForFunction(() => document.getElementById('title').textContent === 'Solved!' && document.getElementById('auto').disabled, null, { timeout: 200000 }).then(() => true, () => false);
    return [seen && held && waits && end && !p.errors.length, `the switch is there: ${seen}; Pause holds it: ${held}; off: it waits for Next: ${waits}; to the solved cube: ${end} ${p.errors.join()}`];
  } },
  212: { says: 'the speed, also with the voice', test: async ({ page }) => {
    // One button, there with the voice and without it, and the recorded voice follows. All the rest: auto.cjs
    const p = await page(); await ready(p, 5); const now = () => p.getAttribute('#speed', 'data-now'), l = [await p.locator('#speed').isVisible() && await now()]; for (let k = 0; k < 4; k++) { await p.click('#speed'); l.push(await now()); }
    await p.evaluate(() => { const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { window.media = this; return play.call(this); }; }); await p.click('#speed'); await p.click('#pause'); await p.click('#pause'); await p.waitForFunction(() => window.media, null, { timeout: 30000 }); await p.waitForTimeout(300); const rate = await p.evaluate(() => window.media.playbackRate);
    await p.click('#sound'); l.push(await now()); return [l.join() === 'normal,quick,fast,slow,normal,quick' && rate === 1.12, `with the voice, tap by tap, then without it: ${l.join(', ')}; the voice at Quick: ${rate} times`];
  } },
  256: { says: 'in the list of ready cubes, Back at the top, not at the bottom', test: async ({ page }) => {      // on a 320 px phone: whole on the screen when the list opens, still there at its end, and it leads to the first screen
    const p = await page('', { ...devices['iPhone 13'], viewport: { width: 320, height: 568 } }), at = () => p.evaluate(() => { const b = document.getElementById('bankBack'), q = b.getBoundingClientRect(); return !!(b.compareDocumentPosition(document.getElementById('list')) & 4) && q.top >= 0 && q.bottom <= innerHeight && q.height >= 44 && document.elementFromPoint(q.x + q.width / 2, q.y + q.height / 2) === b && document.documentElement.scrollWidth <= innerWidth; }), got = [];
    await p.click('#choose'); await p.waitForSelector('#list button'); got.push(await at()); await p.evaluate(() => scrollTo(0, 1e6)); await p.waitForTimeout(200); got.push(await at()); await p.click('#bankBack'); got.push(await p.isVisible('#photos')); return [got.every(Boolean) && !p.errors?.length, `first, at the end of the list, back: ${got}`];
  } },
  219: { says: 'a link opens a ready cube at a step', test: async () => new Promise(r => require('child_process').execFile('node', [require('path').join(__dirname, '../../shared/test/link.cjs'), '2x2x3', ...(args.includes('live') ? ['live'] : [])], { encoding: 'utf8' }, (e, out) => r([!e, out.trim().replace(/\n/g, '; ')]))) },      // which page each link opens: link.mjs
  225: { says: 'a fourth speed, between normal and fast', test: async ({ page }) => { const p = await page(), l = []; await ready(p, 5); for (let k = 0; k < 4; k++) { l.push(await p.getAttribute('#speed', 'data-now')); await p.click('#speed'); } return [l.join() === 'normal,quick,fast,slow' && !p.errors.length, `the button: ${l}`]; } },
  204: { says: '"My cubes": Back at the top', test: async ({ page }) => {
    // Twelve cubes with a name, so the list is longer than the screen; the smallest phone too, both languages, and the empty list
    const wrong = [];
    await Promise.all([[320, 568, 'en'], [320, 568, 'he'], [390, 780, 'en'], [844, 390, 'he']].map(async ([width, height, lang]) => {
      const p = await page('', { look: { viewport: { width, height }, isMobile: true, hasTouch: true } }), at = `${width} ${lang}`; if (lang === 'he') await p.click('#lang');
      for (const n of [0, 12]) {
        if (n) { await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(5).click(); await p.waitForSelector('#guide:not([hidden])'); await p.evaluate(() => document.getElementById('restart').click()); await p.click('#mine'); await p.waitForSelector('#mineList .own'); await p.locator('#mineList .link').first().click(); await p.fill('.naming input', 'Mine'); await p.click('.naming .go');
          await p.evaluate(n => { const kept = JSON.parse(localStorage['2x2x3-mine']), one = kept.list[0]; localStorage['2x2x3-mine'] = JSON.stringify({ ...kept, time: Date.now(), list: Array.from({ length: n }, (_, i) => ({ ...one, id: 'n' + i, name: 'Cube ' + i })) }); }, n); await p.click('#mineBack'); }
        await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); await p.waitForTimeout(200);
        const l = await p.evaluate(n => { const l = [], b = document.getElementById('mineBack').getBoundingClientRect(), h = document.querySelector('#library h2').getBoundingClientRect(), first = document.querySelector('#mineList .own'), rows = document.querySelectorAll('#mineList .own').length, all = [...document.querySelectorAll('#library button')].filter(e => /^(Back|חזרה)$/.test(e.textContent)).length;
          if (n && rows < n) l.push(`only ${rows} cubes`); if (n && document.documentElement.scrollHeight <= innerHeight) l.push('the list is not long'); if (scrollY || b.top < 0 || b.bottom > innerHeight) l.push('Back is not on the screen'); if (first && b.bottom > first.getBoundingClientRect().top) l.push('Back is not above the list'); if (b.height < 44 || b.width < 44) l.push('Back is small'); if (b.left < h.right && h.left < b.right) l.push('Back lies on the heading'); if (all !== 1) l.push(`${all} times Back`); if (document.documentElement.scrollWidth > innerWidth) l.push('scrolls sideways'); return l; }, n);
        wrong.push(...l.map(x => `${at}, ${n} cubes: ${x}`)); if (process.env.SHOT) await p.screenshot({ path: `${process.env.SHOT}-${width}-${lang}-${n}.png` }); await p.click('#mineBack'); if (!await p.isVisible('#photos')) wrong.push(`${at}: Back leads elsewhere`);
      }
      wrong.push(...p.errors);
    })); return [!wrong.length, wrong.length ? few(wrong) : 'beside the heading, on the screen with 12 cubes and with none; 3 screens, English and Hebrew'];
  } },
  202: { says: 'the named outline flashes, new English words', test: async ({ page }) => {
    // The first corner of a whole cube: the pink outline goes down and up while the sentence is said, then stands. In Hebrew too. All sentences: flash.cjs
    const { all } = await import('./sentences.mjs'), old = all.filter(t => /: (pink|cyan)\./.test(t));
    const seen = async he => { const p = await page(''); if (he) await p.click('#lang'); await p.evaluate(async () => { const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), P = Drawing.prototype, show = P.show; window.log = []; P.show = function (c, m = [], t) { const o = m.find(x => x.colour === 'orange'); if (this.el.id === 'cube' && o && !t) log.push([o.alpha ?? 1, performance.now()]); return show.call(this, c, m, t); }; });
      await ready(p, 7); for (let k = 0; k < 2; k++) { await next(p); await p.waitForTimeout(200); } await p.waitForFunction(() => /highlighted|\u05d5\u05e8\u05d5\u05d3/.test(document.getElementById('subtitle').textContent), null, { timeout: 40000 }); await p.waitForFunction(() => /Repeat|שוב/.test(document.getElementById('pause').getAttribute('aria-label')), null, { timeout: 60000 }); const raw = await p.evaluate(() => log), l = raw.map(x => x[0]); if (process.env.TELL) console.log(he, raw.length, 'pictures', JSON.stringify(raw.map(([a, t]) => [+a.toFixed(2), Math.round(t - raw[0][1])]).slice(0, 60))); let n = 0; for (let j = 2; j < l.length; j++) if (l[j - 1] < l[j - 2] && l[j - 1] <= l[j] && l[j - 1] < .5) n++; return [n, l.at(-1), p.errors.length]; };
    const [en, he] = await Promise.all([seen(false), seen(true)]), good = !old.length && en[0] > 1 && en[1] === 1 && he[0] > 1 && he[1] === 1 && !en[2] && !he[2]; return [good, `English: ${en[0]} flashes, then it stands: ${en[1] === 1}; Hebrew: ${he[0]}, ${he[1] === 1}; sentences that end in the colour: ${old.length}`];
  } },
};
Object.assign(TESTS, require('../../shared/test/_common.cjs')('2x2x3'));
const LOCAL = ['help.cjs', '_kept.mjs'];      // these two look at this checkout only, and would take 'live' for another argument
// The older issues of all apps whose test is a shared script of apps/shared/test (PLAN.md, line 13).
const sh = (says, script, ...more) => ({ says, test: () => new Promise(r => execFile(process.execPath, [require('path').join(__dirname, '../../shared/test', script), '2x2x3', ...more, ...args.includes('live') && !LOCAL.includes(script) ? ['live'] : []], { timeout: 300000 }, (e, out, err) => r([!e, (out + err).trim().split('\n').filter(l => /WRONG|Error/.test(l)).slice(0, 3).join(' | ') || (e ? 'failed' : 'all ok')]))) });
Object.assign(TESTS, {
  223: sh('after switching apps the step goes on where it was', '_reload.cjs'),
  226: sh('a help that says how to use the app', 'help.cjs'),
  229: { says: '"Home" in place of "New cube"', test: async ({ page }) => { const p = await page(); await ready(p, 5); const t = (await p.textContent('#restart')).trim(); await p.click('#restart'); return [t === 'Home' && await p.isVisible('#photos'), `the button says "${t}"`, !p.errors.length]; } },
  224: { says: 'it pauses when the reader leaves', test: async ({ page }) => {      // Auto on, then the page is hidden: meanwhile no page turns and no layer moves
    const p = await page('', { quick: true }); await ready(p, 5); await p.getByRole('button', { name: /Auto/ }).first().click(); await p.waitForTimeout(1500);
    const see = () => p.evaluate(() => JSON.parse(localStorage.getItem('2x2x3')).at + ' ' + document.getElementById('subtitle').textContent), first = await see(); await p.waitForTimeout(6000); const ran = first !== await see();      // it does go on while the reader is here
    await p.evaluate(() => { Object.defineProperty(document, 'hidden', { configurable: true, value: true }); Object.defineProperty(document, 'visibilityState', { configurable: true, value: 'hidden' }); document.dispatchEvent(new Event('visibilitychange')); });
    await p.waitForTimeout(1500); const a = await see(); await p.waitForTimeout(6000); const b = await see();
    return [ran && a === b, !ran ? 'Auto did not go on even with the reader here' : a === b ? 'hidden: nothing goes on' : `hidden: it went on from "${a.slice(0, 40)}" to "${b.slice(0, 40)}"`, !p.errors.length];
  } },
  231: sh('"Back" at the top, beside "Home"', '_back.cjs'),
  232: sh('what a step has finished keeps its colours', '_kept.mjs'),
  257: sh('a list "Moves", and back to the same step', 'moves_page.cjs'),
  263: sh('on a phone held sideways all fits', 'sideways.cjs'),
  261: { says: 'the six photos on one page', test: async ({ page }) => {
    const p = await page('', { look: { viewport: { width: 320, height: 568 }, hasTouch: true } }); await p.setInputFiles('#files', await sixPhotos(p)); await p.waitForSelector('#check:not([hidden])', { timeout: 60000 }); await p.click('#no'); await p.waitForSelector('#thumbs', { state: 'visible' });
    const r = await p.evaluate(() => [...document.querySelectorAll('#thumbs img, #thumbs canvas')].map(i => { const b = i.getBoundingClientRect(); return b.width > 20 && b.left >= 0 && b.right <= innerWidth; }));
    return [r.length === 6 && r.every(Boolean), `${r.length} photos shown, ${r.filter(Boolean).length} whole within 320 px`, !p.errors.length];
  } },
  262: { says: '"Save" on "Is this your cube?"', test: async ({ page }) => {
    const p = await page(''); await p.setInputFiles('#files', await sixPhotos(p)); await p.waitForSelector('#check:not([hidden])', { timeout: 60000 }); await p.click('#save'); await p.getByRole('button', { name: 'OK', exact: true }).click(); await p.waitForTimeout(500);
    await p.goto((await p.evaluate(() => location.href.split('#')[0]))); await p.waitForLoadState('networkidle'); await p.waitForTimeout(1000); await p.click('#mine'); await p.waitForTimeout(500); const t = (await p.locator('body').innerText()).includes('Cube 1');
    return [t, `after Save and a new load "My cubes" ${t ? 'has' : 'lacks'} "Cube 1"`, !p.errors.length];
  } },
});
// The tests of the app and the shared ones, by the issue they are for; and what a few lines can see on the first screen and in a ready cube.
const APP = require('path').join(__dirname, '..'), LIVE_TOO = ['view.cjs', 'zoom.cjs', 'tutorial.cjs', '_settings.cjs', '_top.cjs', 'cubes.cjs'];
// One such script at a time, each once: beside each other they are too slow for their time limits.
let turn = Promise.resolve(); const done_ = new Map(), once = (key, f) => { if (!done_.has(key)) done_.set(key, turn = turn.then(f, f)); return done_.get(key); };
const run = (says, ...cmds) => ({ says, test: () => once(JSON.stringify(cmds), async () => { for (const [file, ...more] of cmds) { const live = args.includes('live') && LIVE_TOO.includes(require('path').basename(file)) ? ['live'] : [];
  const r = await new Promise(done => execFile(file.endsWith('.py') ? 'python3' : process.execPath, [file, ...more, ...live], { cwd: APP, timeout: 600000, maxBuffer: 1 << 26 }, (e, out, err) => done(e ? (out + err).split('\n').filter(l => /WRONG|Error/.test(l)).slice(0, 3).join(' | ') || `${file} failed` : '')));
  if (r) return [false, r]; } return [true, cmds.map(c => require('path').basename(c[0])).join(', ') + ': all ok']; }) });
const first = async page => { const p = await page(''); return [p, (await p.locator('body').innerText())]; };
Object.assign(TESTS, {
  280: run('the outlines stay from the first turn to the last', ['../shared/test/outlines.cjs', '2x2x3']),
  33: run('moves run fast', ['test/fast.cjs']),
  38: { says: 'a button to the start of the step, then to the previous step', test: async ({ page }) => { const p = await page(); await ready(p, 7); for (let i = 0; i < 14; i++) await next(p);
    const at = async () => (await state(p)).at, a = await at(); await p.click('#first'); await p.waitForTimeout(500); const b = await at(); await p.click('#first'); await p.waitForTimeout(500); const c = await at();
    return [a > b && b > c, `page ${a} -> ${b} -> ${c}`, !p.errors.length]; } },
  39: { says: 'all ways to start a cube in one row', test: async ({ page }) => { const [p] = await first(page), y = await p.evaluate(() => ['camera', 'scramble', 'choose', 'byHand'].map(i => document.getElementById(i).closest('button, label') || document.getElementById(i)).map(e => Math.round(e.getBoundingClientRect().y)));
    return [new Set(y).size === 1, `Camera, Scramble, Ready cube, By hand at y ${y}`, !p.errors.length]; } },
  42: run('delete a cube with a trash', ['../shared/test/cubes.cjs', '2x2x3']),
  57: run('photos that fit two cubes: which one', ['test/photo_page.cjs'], ['test/assemble.mjs']),
  65: run('a cube that cannot be solved is not started', ['test/hand.mjs'], ['test/hand.cjs']),
  69: { says: '"Back" one page, then "Go on"', test: async ({ page }) => { const p = await page(''); await p.setInputFiles('#files', await sixPhotos(p)); await p.waitForSelector('#check:not([hidden])', { timeout: 60000 });
    await p.click('#no'); await p.waitForSelector('#onward', { state: 'visible' }); await p.click('#onward'); await p.waitForTimeout(800); const on = await p.isVisible('#check'); return [on, `Back, then "Go on" leads to the check again: ${on}`, !p.errors.length]; } },
  82: run('">>" runs to the next sub-step', ['test/fast.cjs']),
  90: { says: 'a short text says that the app is safe', test: async ({ page }) => { const [p, t] = await first(page); return [/photos stay on your phone/.test(t), 'the line on the first screen', !p.errors.length]; } },
  94: run('voice off: the text rolls, the pace can be set', ['test/pace.cjs']),
  97: { says: 'the version number at the top', test: async ({ page }) => { const [p] = await first(page), t = (await p.textContent('#version')).trim(), y = (await p.locator('#version').boundingBox()).y; return [/^\d+\.\d+$/.test(t) && y < 50, `"${t}" at y ${Math.round(y)}`, !p.errors.length]; } },
  107: run('photos in very uneven light', ['test/assemble.mjs']),
  127: { says: 'the version takes no line of its own', test: async ({ page }) => { const [p] = await first(page), r = await p.evaluate(() => { const m = i => document.getElementById(i).getBoundingClientRect(), v = m('version'), b = m('menuBtn'); return v.top < b.bottom && v.bottom > b.top; }); return [r, `in the line of the menu button: ${r}`, !p.errors.length]; } },
  135: run('the menu at the top left', ['../shared/test/menu.cjs', '2x2x3']),
  230: run('one link "Tutorial", an introduction that can be skipped', ['test/tutorial.cjs']),
  258: run('hidden faces near the cube, the cube large', ['test/view.cjs']),
  259: run('the arrows first, then all moves on one page', ['test/script.mjs', '100']),
  260: { says: 'an axis and a ring when the whole cube turns', test: async () => { const a = await import('../src/arrows.js'), turns = ['y', "y'", 'y2', 'z2'], bad = turns.filter(m => !a.ring(m).some(x => x.axis)); return [!bad.length, bad.length ? `no axis for ${bad}` : turns.join(', ') + ' have an axis']; } },
  265: run('an arrow from the piece to its place', ['test/script.mjs', '100']),
  266: run('signs on the corners', ['test/signs.mjs']),
  267: run('lessons during a step, and back', ['test/tutorial.cjs'], ['test/lesson.mjs']),
  268: run('the best view for each step', ['test/view.cjs']),
  271: run('a smooth zoom', ['test/zoom.cjs']),
  272: run('the settings, with a switch for the signs', ['../shared/test/_settings.cjs', '2x2x3']),
  274: run('a click when a layer turns', ['test/click.cjs']),
  275: run('icons at the top', ['../shared/test/_top.cjs', '2x2x3']),
  276: run('the signs travel with their corner', ['test/signs.mjs']),
  286: run('Step 3 says how many corners are done', ['test/script.mjs', '100']),
});
TESTS[50] = { says: 'save a cube before it is started', test: a => TESTS[262].test(a) };
const { execFile } = require('child_process');
TESTS[166] = { says: 'the whole app', test: async ({ done }) => { const l = Object.keys(TESTS).filter(n => +n > 166), open = l.filter(n => !done[n]); return [!open.length, open.length ? `still open: ${open.map(n => '#' + n).join(', ')}` : 'all its stages are done']; } };
(async () => {
  const site = await open(args.includes('live') ? 'live' : ''), done = {}; let bad = 0;
  /** A new phone. quick: turns and pauses of 30 ms, to go through many pages (Next never skips a turn; how a turn looks is for turns.cjs). guide: another page of the guide (null: it can't be read). */
  const page = async (query = '', { look = devices['iPhone 13'], guide, quick } = {}) => { if (guide === undefined) return site.page(query, look, quick ? p => p.route('**/pace.js', async r => { const a = await r.fetch(); return r.fulfill({ response: a, body: (await a.text()).replace(/^( *(?:turn|wholeTurn|halfTurn|afterTurn|outline|arrow|firstWords|beforeMoves): )[\d.]+/gm, '$130') }); }) : undefined); return site.page(query, look, p => p.route(GUIDE, async r => { if (!guide) return r.abort(); const a = await r.fetch(); return r.fulfill({ response: a, body: guide(await a.text()) }); })); };
  const numbers = Object.keys(TESTS).filter(n => !only.length || only.includes(n)).sort((a, b) => (a === '166') - (b === '166') || a - b), run = async n => { let r; try { r = await TESTS[n].test({ page, site, done }); } catch (e) { r = [false, 'ERROR ' + e.message.split('\n')[0]]; bad++; } done[n] = r[0]; console.log(`${r[0] ? 'FIXED' : 'OPEN '} #${n} ${TESTS[n].says}: ${r[1]}`); };
  const wait = numbers.filter(n => n !== '166' && n !== '202'); await Promise.all(Array.from({ length: 6 }, async () => { while (wait.length) await run(wait.shift()); }));      /* six at a time: with forty phones at once a tap waited longer than its test (#229, #256, #303) */ if (numbers.includes('202')) await run('202');      /* #202 alone: beside all the others there is a picture only every second or so, too few to see a flash */ if (numbers.includes('166')) { if (only.length) console.log('#166 needs all the others'); else await run('166'); }
  if (args.includes('issues')) for (const i of JSON.parse(execFileSync('gh', ['api', 'repos/boaznahum/cubes-solutions/issues?state=open&labels=2x2x3-app&per_page=100'], { encoding: 'utf8' }))) {
    if (!TESTS[i.number]) { bad++; console.log(`WRONG #${i.number} has no test: ${i.title}`); } else if (live(i.labels.map(l => l.name), '2x2x3') && done[i.number] === false) { bad++; console.log(`WRONG #${i.number} is live and not done`); }
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
