// Is each issue of the Polaris app done? From outside, as a reader on a phone.   NODE_PATH=$(npm root -g) node test/comments.cjs [live] [issues] [NUMBER ...: only these]
// One test for each issue, by its number. It says FIXED or OPEN; that an issue is open is not an error.
// issues: also compares with GitHub: an open issue of the app without a test here, or live (../../shared/test/_live.cjs) and not done (exit 1 for each).
const { live } = require('../../shared/test/_live.cjs'), { execFile, execFileSync } = require('child_process'), path = require('path'), { open, rest, state } = require('./site.cjs'), args = process.argv.slice(2), only = args.filter(a => /^\d+$/.test(a));
/** An issue that has a script of its own: done when that ends without an error. */
const own = (says, script, ...a) => ({ says, test: () => new Promise(r => execFile('node', [path.join(__dirname, script), ...a], { timeout: 600000 }, (e, out, err) => r([!e, e ? (out + err).split('\n').filter(l => l && !l.startsWith('ok')).slice(0, 3).join('; ').slice(0, 400) || String(e) : (out.trim().split('\n').at(-1) || 'ok').slice(0, 200)]))) });
const PHOTOS = ['blue', 'green', 'orange', 'red', 'white', 'yellow'].map(c => path.join(__dirname, `../../../tools/polaris-cube/photos/mixed1-${c}-star-straight.jpg`));      // one mixed cube
const TESTS = {
  154: { says: 'the whole app', test: async ({ page }) => {
    // Its parts one after the other (PLAN.md). The flag "Under construction" went away with 1.0 was back from 1.10 on and is gone since 1.24, each time on Boaz's word: from the title and from the two lists of apps.
    const p = await page(), first = await state(p); await p.click('#all'); await rest(p); await p.click('#turnBack'); await rest(p); const s = await state(p), cube = !first.open && s.open && s.moves === "URF'" && !p.errors.length;
    const parts = { 'the live cube': cube, 'Step 1': await p.locator('#guide').count() > 0, 'Step 2': await p.evaluate(async () => { const { SAY } = await import('./src/say.js'); return !!SAY.over.stars; }), 'Step 3': await p.evaluate(async () => { const { SAY } = await import('./src/say.js'); return !!SAY.end?.solved; }), 'the voice': await p.locator('#sound').count() > 0, 'photos': await p.locator('#files').count() > 0, 'no flag "Under construction"': !/Under construction/.test(await p.textContent('#name')) && await p.evaluate(async () => { for (const [f, to] of [['../index.html', 'polaris-cube/'], ['../../guides/index.html', '../apps/polaris-cube/']]) { const li = new DOMParser().parseFromString(await (await fetch(f)).text(), 'text/html').querySelector(`#apps a[href="${to}"]`); if (!li || li.querySelector('.flag')) return false; } return true; }) };
    const l = Object.keys(parts).filter(k => !parts[k]); return [!l.length, l.length ? `there: ${Object.keys(parts).filter(k => parts[k]).join(', ') || 'nothing'}; not yet: ${l.join(', ')}` : 'all its parts are there', cube];
  } },
  188: { says: 'enter the cube by hand', test: async ({ page }) => { const p = await page(undefined, { at: '' }); await p.click('#byHand'); const n = await p.locator('.face button').count(); await p.click('[data-key=colourR]'); await p.click('.face button >> nth=0'); const is = n === 13 && await p.locator('.face .has').count() === 1; return [is, `a side has ${n} fields, and a tap colours one`, !p.errors.length]; } },
  196: { says: 'every picture comes back after the background', test: async ({ page }) => {      // the other screens: page.cjs. Here also the two pictures of "Is this your cube?"
    const cube = await page(undefined, { at: '' }), at = await cube.evaluate(async () => { const { FIELDS, read } = await import('./src/hand.js'), { ready } = await import('./src/bank.js'), c = read(ready((await (await fetch('cubes.json')).json())[4])); return '#check=' + FIELDS.map(id => c[id]).join('') + '0'; });
    const said = []; let good = true;
    for (const [what, hash, least] of [['the live cube', '#turn', 3], ['"Is this your cube?"', at, 2]]) {
      const p = await page(undefined, { at: hash }), points = () => p.evaluate(() => [...document.querySelectorAll('canvas')].filter(c => c.clientWidth).map(c => { const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) n += d[i] > 128; return n; }));
      await p.waitForTimeout(1500); const was = await points(), none = await p.evaluate(() => { let left = 0; for (const c of document.querySelectorAll('canvas')) { const g = c.getContext('2d'); if (!c.width || !g) continue; g.clearRect(0, 0, c.width, c.height); left += g.getImageData(0, 0, c.width, c.height).data.some(v => v); } return left; });
      await p.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await p.waitForTimeout(2500); const now = await points(), ok = was.length >= least && was.every(n => n > 500) && !none && now.join() === was.join() && !p.errors.length; good &&= ok; said.push(`${what}: ${was.length} pictures, ${ok ? 'all back' : `${was} -> ${now}`}`);
    }
    return [good, said.join('; '), good];
  } },
  201: { says: '"By hand" doesn\'t say "squares"', test: async ({ page }) => {      // the fields are stars, corners and leaves. It waits for `words` in ../../shared/byhand.js
    const said = [], errors = [];
    for (const [lang, word] of [['English', /squares?/i], ['Hebrew', /משבצ/]]) { const p = await page(undefined, { at: '' }); errors.push(p.errors); if (lang === 'Hebrew') await p.click('#lang'); await p.click('#byHand'); let text = await p.textContent('#hand'); await p.click('[data-key=colourR]'); await p.click('.face button >> nth=0'); text += await p.textContent('#hand'); if (text.length < 40) throw new Error('no text on the page'); if (word.test(text)) said.push(lang); }
    return [!said.length, said.length ? `it still says it: ${said.join(', ')}` : 'in neither language', !errors.flat().length];
  } },
  202: { says: 'the outline that a sentence names flashes, and no sentence ends in a colour', test: async ({ page }) => {
    // The ready cube "The last few leaves": the leaf's place in cyan, the leaf in pink. How strong the outlines are on the way; every kind of sentence, Pause, Next, Hebrew, reduced motion: flash.cjs. Longer sentences, because a computer without a graphics card draws slowly
    const p = await page(undefined, { at: '' }); await p.evaluate(async () => { const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), P = Drawing.prototype, { mix } = P, sub = document.getElementById('subtitle'); window.log = []; if (mix) P.mix = function (a, b, f) { log.push([sub.textContent, f]); return mix.call(this, a, b, f); }; Object.assign(app.PACE, { sentence: 7000, longest: 12000 }); });
    await p.click('#choose'); await p.click('#list [data-cube=p10]'); for (let k = 0; k < 2; k++) await p.click('#skip'); const seen = () => p.evaluate(() => ['pink', 'cyan'].map(w => { const a = log.filter(l => l[0].includes('highlighted in ' + w)).map(l => l[1]); let n = 0; for (let j = 2; j < a.length; j++) if (a[j - 1] < a[j - 2] && a[j - 1] <= a[j] && a[j - 1] < .5) n++; return n; })); let r = [0, 0];
    for (const end = Date.now() + 150000; Date.now() < end && !(r[0] && r[1]);) { await p.waitForTimeout(400); r = await seen(); await p.evaluate(() => { const s = app.steps[app.at]; if (!app.busy || !s.acts.some(a => /highlighted in/.test(a.say || a))) document.getElementById('next').click(); }); }
    const ends = await p.evaluate(async () => (await (await fetch('src/say.js')).text()).match(/: (the )?(orange|pink|cyan)( outlines?)?\./g)?.length || 0); return [r[0] > 0 && r[1] > 0 && !ends, `pink flashed ${r[0]} times, cyan ${r[1]}; sentences that end in a colour: ${ends}`, !p.errors.length];
  } },
  203: { says: '"By hand" takes a side that is held any way round', test: async ({ page }) => {
    const p = await page(undefined, { at: '' }), hash = await p.evaluate(async () => { const { FIELDS, SIDES, read } = await import('./src/hand.js'), { ready } = await import('./src/bank.js'), c = read(ready((await (await fetch('cubes.json')).json())[4]));
      const l = SIDES[4].cells.map(([id, x, y, w, h, s]) => { const v = [...s.matchAll(/([\d.]+)% ([\d.]+)%/g)].map(m => [x + m[1] / 100 * w, y + m[2] / 100 * h]); return [id, ...[0, 1].map(k => v.reduce((a, q) => a + q[k], 0) / v.length - .5)]; }), was = { ...c }; for (const [id, x, y] of l) c[l.map(([to, a, b]) => [Math.hypot(a + y, b - x), to]).sort((a, b) => a[0] - b[0])[0][1]] = was[id]; return 'hand=' + FIELDS.map(id => c[id]).join('') + '5'; });      // side 5 a quarter turn round
    await p.evaluate(h => { location.hash = h; }, hash); await p.reload(); await p.waitForFunction(() => globalThis.app && !document.getElementById('hand').hidden, null, { timeout: 60000 }); const why = await p.locator('.byhand .say.bad').allInnerTexts(), wrong = await p.locator('.face .wrong').count(); if (!why.length) await p.click('[data-do=on]');
    const is = !why.length && !wrong && await p.locator('#check').isVisible(); return [is, is ? 'a right cube with side 5 turned: "Is this your cube?"' : `a right cube is refused: ${why}`, !p.errors.length];
  } },
  204: { says: '"My cubes": Back is at the top', test: async ({ page }) => {      // an empty list and one of 25 cubes, on two phones, the small one in Hebrew
    const said = []; let good = true, clean = true;
    for (const [width, height, he] of [[390, 664, false], [320, 568, true]]) for (const many of [0, 25]) {
      const p = await page({ viewport: { width, height }, hasTouch: true }, { at: '' }); if (he) await p.click('#lang');
      if (many) { await p.click('#scramble'); await p.click('#mixGo'); await p.waitForFunction(() => !document.getElementById('guide').hidden, null, { timeout: 60000 }); await p.evaluate(n => { const k = JSON.parse(localStorage.getItem('polaris-guided')), l = Array.from({ length: n }, (_, i) => ({ ...k, id: 'n' + i, name: 'Cube ' + i, time: i })); localStorage.setItem('polaris-guided-mine', JSON.stringify({ time: 1, list: l })); }, many); await p.click('#restart'); }
      await p.click('#mine'); const r = await p.evaluate(() => { const b = document.getElementById('mineBack').getBoundingClientRect(), h = document.querySelector('#library h2').getBoundingClientRect(); return { top: b.bottom <= h.top + 1 && b.top >= 0, big: b.height >= 44, in: b.left >= 0 && b.right <= innerWidth && document.documentElement.scrollWidth <= innerWidth, rows: document.querySelectorAll('#mineList .own').length, text: document.getElementById('mineBack').textContent, last: document.querySelector('#library').lastElementChild.id }; });
      await p.click('#mineBack'); const back = await p.locator('#begin').isVisible() && !await p.locator('#mineBack').isVisible(), ok = r.top && r.big && r.in && back && r.rows >= many && (many > 0 || !r.rows) && r.last === 'mineList' && (he ? /[א-ת]/ : /Back/).test(r.text); good &&= ok; clean &&= !p.errors.length; said.push(`${width}, ${r.rows} cubes: ${ok ? 'at the top, and it goes back' : JSON.stringify({ ...r, back })}`);
    }
    return [good, said.join('; '), clean];
  } },
  208: { says: 'the first screen: every button is whole without scrolling, also on a phone on its side', test: async ({ page }) => {      // with the voice on, as a new reader has it
    const said = []; let good = true, clean = true;
    for (const [width, height] of [[390, 664], [375, 547], [320, 568], [844, 390], [740, 360], [667, 375], [568, 320]]) for (const he of [false, true]) {
      const p = await page({ viewport: { width, height }, hasTouch: true }, { at: '', voice: true }); if (he) await p.click('#lang');
      const r = await p.evaluate(() => { const all = [...document.querySelectorAll('#begin button')].filter(b => b.clientWidth), box = b => b.getBoundingClientRect(); return { many: all.length, mine: all.some(b => b.id === 'mine'), end: Math.round(Math.max(...all.map(b => box(b).bottom))), wide: document.documentElement.scrollWidth > innerWidth,
        out: all.filter(b => box(b).top < 0 || box(b).bottom > innerHeight || box(b).left < 0 || box(b).right > innerWidth || box(b).height < 44).map(b => b.id), cut: all.filter(b => { const t = document.createRange(); t.selectNodeContents(b); const i = t.getBoundingClientRect(); return i.left < box(b).left || i.right > box(b).right; }).map(b => b.id),
        over: all.filter((b, i) => all.some((c, j) => j > i && box(b).left < box(c).right - 1 && box(c).left < box(b).right - 1 && box(b).top < box(c).bottom - 1 && box(c).top < box(b).bottom - 1)).map(b => b.id) }; });
      const ok = r.many === 6 && r.mine && !r.wide && !r.out.length && !r.cut.length && !r.over.length; good &&= ok; clean &&= !p.errors.length; said.push(`${width}x${height}${he ? ' Hebrew' : ''}: ${ok ? `the last one ends at ${r.end}` : JSON.stringify(r)}`); await p.context().close();
    }
    return [good, said.join('; '), clean];
  } },
  209: { says: 'photos: a number and a trash icon on each one', test: async ({ page }) => {
    const p = await page(undefined, { at: '' }); await p.setInputFiles('#files', PHOTOS.slice(0, 3)); await p.waitForFunction(() => document.querySelectorAll('#thumbs > div').length === 3 && !document.querySelector('#reading.busy'), null, { timeout: 60000 });
    const numbers = () => p.locator('#thumbs b').allTextContents(), was = (await numbers()).join(), trash = p.locator('#thumbs .link'), big = await trash.evaluateAll(l => l.every(b => b.getBoundingClientRect().width >= 40 && b.getBoundingClientRect().height >= 40)), many = await trash.count(); await trash.nth(1).click(); const left = (await numbers()).join();
    return [was === '1,2,3' && many === 3 && big && left === '1,3', `the numbers ${was}, ${many} trash icons; one tap on the second: ${left}`, !p.errors.length];
  } },
  217: { says: 'the moves and their names, before Step 1', test: async ({ page }) => {      // one introduction: which side is the front, the four corners, then every move, played; and each move on a page of its own; is it true what they show: lesson.mjs
    const p = await page(undefined, { at: '' }); await p.click('#tutorialLink'); await p.click('#puzzle'); await p.waitForSelector('#guide:not([hidden])'); const r = await p.evaluate(() => ({ ids: app.steps.map(s => s.id), played: [...new Set(app.steps.flatMap(s => s.turn).filter(m => ['turn', 'twist'].includes(m.kind)).map(m => m.what))].length })), place = ['front', 'corners', 'R', 'r', 'read'].map(x => r.ids.indexOf(x)), order = place.every((n, k) => n >= 0 && (!k || n > place[k - 1]));
    await p.click('#lessonBack'); await p.waitForSelector('#tutorial:not([hidden])'); const links = await p.locator('#oneMove a').evaluateAll(l => l.map(a => new URLSearchParams(a.hash.slice(1)).get('step'))); await p.click('#oneMove a >> nth=1'); await p.waitForSelector('#guide:not([hidden])'); const one = await p.evaluate(() => ({ ids: app.steps.map(s => s.id), alone: app.steps.filter(s => s.sequence && s.id !== 'read').every(s => s.turn.length === 1 && s.arrows) })), missing = links.filter(x => !one.ids.includes(x));
    return [order && r.played === 12 && links.length > 10 && !missing.length && one.alone, `${r.ids.length} pages, ${order ? 'in order' : `not in order: ${place}`}, ${r.played} moves played; ${links.length} moves alone${missing.length ? `, missing: ${missing}` : ''}${one.alone ? '' : ', a page has more than its own move'}`, !p.errors.length];
  } },
  218: { says: 'the arrows of the moves are better', test: async ({ page }) => {      // what can be measured: turning the whole puzzle has the solid axis and ring too, no flat arrow; how they look: axis_look.cjs
    const p = await page(), solid = await p.evaluate(async () => { const { arrows } = await import('./src/arrows.js'), { act } = await import('./src/way.js'), { camera } = await import('./src/render.js'), { VIEW } = await import('./src/draw.js'); return [{ turn: 'URF' }, { hold: 'UR' }].map(m => arrows(act(m), camera(VIEW.yaw, VIEW.pitch).slice(6)).some(a => a.axis)); });
    return [solid.every(Boolean), `an axis: a turn ${solid[0] ? 'yes' : 'no'}, the whole puzzle ${solid[1] ? 'yes' : 'no'}`, solid[0] && !p.errors.length];
  } },
  219: { says: 'a link opens a ready cube at a step', test: async ({ page }) => {      // all ids and all kinds of links: link.mjs, link_open.cjs
    const p = await page(undefined, { at: '#ready=p07&step=2.1' }); await p.waitForSelector('#guide:not([hidden])'); const r = await p.evaluate(() => [app.steps[app.at].stage, app.steps[app.at].title]); return [r.join() === 'stars,The first star', `#ready=p07&step=2.1 opens "${r[1]}" in ${r[0]}`, !p.errors.length];
  } },
  221: { says: 'Step 2 says and shows what the moves will do before they turn', test: async ({ page }) => {      // every run of three ready cubes: the star in pink, its home in cyan, the arrows, and only then the ten moves on one page; do the arrows and the cube agree: script.mjs
    const runs = [], errors = []; let drawn = true;
    for (const id of ['p05', 'p08', 'p13']) {
      const p = await page(undefined, { at: `#ready=${id}&step=2.1` }); await p.waitForSelector('#guide:not([hidden])'); errors.push(...p.errors);
      runs.push(...await p.evaluate(id => app.steps.map((s, i, l) => [s, l[i - 2], l[i - 1]]).filter(([s]) => s.stage === 'stars' && s.sequence).map(([s, a, b]) => { const flies = (x, n) => x.acts.some(y => y.flies?.length === n), two = x => new Set(x.marks.filter(m => m.colour).map(m => m.colour)).size === 2, none = x => x.marks.filter(m => m.badge).length === 6; return [id, a.round === s.round && b.round === s.round && b.title === 'What the star moves do' && flies(b, 3) && (two(a) && two(b) || none(a)) && s.sequence.length === 10]; }), id));
      if (id === 'p05') { await p.evaluate(() => { Object.assign(app.PACE, { sentence: 50, longest: 80, flash: 0, wholeTurn: 50 }); document.getElementById('next').click(); }); await p.waitForFunction(() => !app.busy && app.steps[app.at].title === 'What the star moves do', null, { timeout: 60000 }).catch(() => {}); await p.waitForTimeout(500);
        drawn = await p.evaluate(() => { const c = app.drawing.el, d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data, n = [0, 0, 0]; for (let i = 0; i < d.length; i += 4) { const [r, g, b] = [d[i], d[i + 1], d[i + 2]]; if (r > 230 && g < 80 && b > 170) n[0]++; if (r < 40 && g > 180 && b > 225) n[1]++; if (r > 90 && r < 150 && g < 80 && b > 170) n[2]++; } return n; }); }
    }
    const wrong = runs.filter(r => !r[1]).map(r => r[0]), seen = drawn.every(n => n > 60); return [runs.length > 4 && !wrong.length && seen, `${runs.length} runs, each shown before it turns${wrong.length ? `, not in ${wrong}` : ''}; on the picture pink, cyan, arrows: ${drawn} points`, !errors.length];
  } },
  223: own('after another app the page begins where the reader was', 'reload.cjs'),
  224: own('it pauses when the reader leaves', 'away.cjs'),
  225: { says: 'a fourth speed, between normal and fast', test: async ({ page }) => { const p = await page(undefined, { at: '' }); await p.click('#choose'); await p.click('#list button:nth-child(1)'); await p.waitForSelector('#guide:not([hidden])'); const l = []; for (let k = 0; k < 4; k++) { l.push(await p.getAttribute('#speed', 'data-now')); await p.click('#speed'); } const s = l.join(), all = ['slow', 'normal', 'quick', 'fast'], i = all.indexOf(l[0]); return [s === [...all.slice(i), ...all.slice(0, i)].join(), `the button: ${s}`, !p.errors.length]; } },
  226: { says: 'a help that says how to use the app', test: async ({ page }) => {      // the common part, in all sizes: shared/test/help.cjs; here: it opens, and its own lines have the names that stand on the buttons, in both languages
    const p = await page(undefined, { at: '' }), r = []; for (const he of [false, true]) { if (he) await p.click('#lang'); await p.click('#helpBtn'); await p.waitForSelector('#menu .h'); r.push(await p.evaluate(() => { const names = [...document.querySelectorAll('#menu .h b')].map(b => b.textContent.trim()), own = [document.querySelector('#movesBtn span'), ...document.querySelectorAll('#tips button')].map(b => b.textContent.trim()); return [document.querySelector('#menu h2').textContent, own.filter(n => !names.includes(n)), own.length]; })); await p.keyboard.press('Escape'); await p.waitForSelector('#menu', { state: 'detached' }); }
    return [r.every(([t, missing, n]) => t && !missing.length && n === 3), r.map(([t, missing]) => `"${t}"${missing.length ? ', not in it: ' + missing : ''}`).join(' and '), !p.errors.length];
  } },
  227: own('the new Step 3, one move for every leaf', 'leaves.mjs'),
  229: { says: '"Home" in place of "New cube"', test: async ({ page }) => { const p = await page(undefined, { at: '' }); await p.click('#choose'); await p.click('#list button:nth-child(1)'); await p.waitForSelector('#guide:not([hidden])'); const word = (await p.textContent('#restart')).trim(); await p.click('#restart'); return [word === 'Home' && await p.isVisible('#begin'), `the button "${word}"`, !p.errors.length]; } },
  230: { says: 'the first screen shows one link "Tutorial"', test: async ({ page }) => { const p = await page(undefined, { at: '' }), n = await p.locator('#begin a[href*="learn="], #begin a[href*="ready="], #begin [data-lesson]').count(), one = await p.locator('#begin #tutorialLink').count(); await p.click('#tutorialLink'); const l = await p.locator('#tutorial button, #tutorial a').count(); return [!n && one === 1 && l > 25, `${one} link and ${n} examples on the first screen, ${l} on the page Tutorial`, !p.errors.length]; } },
  231: own('"Back" at the top, beside "Home"', 'back.cjs'),
  232: own('what a step has finished stays', 'steps_kept.mjs'),
  233: own('the list "Moves" leads back to the step', 'moves_close.cjs', '390x664'),
  234: { says: 'a shorter introduction that can be skipped', test: async ({ page }) => { const p = await page(undefined, { at: '' }); await p.click('#choose'); await p.click('#list button:nth-child(1)'); await p.waitForSelector('#skipIntro:not([hidden])'); const n = await p.evaluate(() => app.steps.filter(s => s.stage === 'intro').length); await p.click('#skipIntro'); await p.waitForFunction(() => app.steps[app.at].stage === 'start'); return [n <= 16, `${n} pages; "Skip intro" goes to the cube`, !p.errors.length]; } },
  236: { says: 'a scrambled cube read from photos', test: async ({ page }) => {      // more: photo_page.cjs, photos.mjs
    const p = await page(undefined, { at: '' }); await p.setInputFiles('#files', PHOTOS); await p.waitForSelector('#check:not([hidden])', { timeout: 60000 }); const read = /check=([A-Z]{78})/.exec(p.url())?.[1] || ''; await p.click('#checkYes'); await p.waitForSelector('#guide:not([hidden])'); const ends = await p.evaluate(() => app.steps.at(-1).end && app.steps.length);
    return [read.length === 78 && !!ends, `six photos, "Is this your cube?", and ${ends} pages to the solved cube`, !p.errors.length];
  } },
};
Object.assign(TESTS, require('../../shared/test/_common.cjs')('polaris-cube'));
// The older issues of all apps, and those from the Polaris for all apps (PLAN.md, lines 4 and 5).
const LIVE = args.includes('live') ? ['live'] : [], HE = /[א-ת]/;
/** A page of the guiding of a ready cube; pages are turned with app.go(i). */
const guided = async (page, id = 'p08', look, at = '', opts = {}) => { const p = await page(look, { at: `#ready=${id}${at}`, ...opts }); await p.waitForSelector('#guide:not([hidden])'); return p; };
const photos = async (page, files = PHOTOS, look, opts = {}) => { const p = await page(look, { at: '', ...opts }); await p.setInputFiles('#files', files); await p.waitForSelector('#check:not([hidden]), #which:not([hidden])', { timeout: 90000 }); return p; };
/** Six photos that fit more than one cube (few_turns.mjs draws them, once). */
let two = null; const fewTurns = () => { if (!two) { two = require('fs').mkdtempSync(path.join(require('os').tmpdir(), 'polaris-few-')); execFileSync('node', [path.join(__dirname, 'few_turns.mjs'), two, '2'], { cwd: path.join(__dirname, '..'), stdio: 'ignore' }); } return [1, 2, 3, 4, 5, 6].map(n => path.join(two, n + '.png')); };
const where = p => p.evaluate(() => ({ at: app.at, turned: app.turned, stage: app.steps[app.at].stage, round: app.steps[app.at].round, busy: app.busy }));
/** For every ready cube, in both ways: the pages of Steps 2 and 3 with a row of moves whose moves are not all on the page, and those with no arrows from the pieces to their places before them. */
const rows = p => p.evaluate(async () => { const load = f => import(new URL(f, location.href.split(/[?#]/)[0]).href), { script } = await load('src/script.js'), { ready } = await load('src/bank.js'), l = await (await fetch('cubes.json')).json(); let many = 0; const cut = [], bare = [];
  for (const c of l) for (const way of ['beginner', 'advanced']) { const steps = script(ready(c), way, {}); steps.forEach((s, i) => { if (!s.sequence || !['stars', 'leaves'].includes(s.stage) || s.turn.length < 2) return; many++; if (s.turn.length !== s.sequence.length) cut.push(`${c.id} ${way} ${i}`); const first = s.acts.findIndex(a => a.move), before = [...steps.slice(0, i).filter(x => x.round === s.round).flatMap(x => x.acts), ...s.acts.slice(0, first + 1)]; if (!before.some(a => a.flies)) bare.push(`${c.id} ${way} ${i}`); }); }
  return { many, cut, bare }; });
Object.assign(TESTS, {
  33: { says: 'the moves can be run fast (since #82: ">>")', test: async ({ page }) => {
    const p = await guided(page); const i = await p.evaluate(() => { Object.assign(app.PACE, { sentence: 5000, longest: 8000 }); const i = app.steps.findIndex(s => s.sequence && s.turn.length > 5); app.go(i); return i; });
    await p.waitForTimeout(600); const grey = await p.isDisabled('#fast'); await p.click('#fast'); let most = 0; for (let k = 0; k < 200; k++) { const r = await p.evaluate(() => [app.drawing.rate, app.at]); most = Math.max(most, r[0]); if (r[1] > i) break; await p.waitForTimeout(50); }
    const fast = await p.evaluate(() => app.PACE.fast), at = (await where(p)).at; return [!grey && fast >= 3 && most === fast && at > i, `">>" on a row of moves: ${most} times as fast, on to page ${at} from ${i}`, !p.errors.length];
  } },
  38: { says: 'a button to the start of the step, then to the previous step', test: async ({ page }) => {
    const p = await guided(page, 'p08', { viewport: { width: 320, height: 568 }, hasTouch: true }), first = stage => p.evaluate(s => app.steps.findIndex(x => x.stage === s), stage), stars = await first('stars'), corners = await first('corners');
    const zero = await (async () => { await p.evaluate(() => app.go(0)); return p.isDisabled('#first'); })();
    await p.evaluate(i => app.go(i + 3), stars); await p.click('#first'); const a = await where(p); await p.click('#first'); const b = await where(p);
    const small = await p.evaluate(() => ['first', 'back', 'pause', 'next', 'fast', 'skip'].filter(id => { const r = document.getElementById(id).getBoundingClientRect(); return r.width < 40 || r.height < 40 || r.right > innerWidth || r.left < 0; }));
    const ok = zero && a.at === stars && !a.turned && b.at === corners && !small.length; return [ok, `first tap: page ${a.at} (Step 2 begins at ${stars}); again: page ${b.at} (Step 1 at ${corners}); off on the first page: ${zero}; too small at 320: ${small.join() || 'none'}`, !p.errors.length];
  } },
  39: { says: 'all ways to start a cube in one row', test: async ({ page }) => {      // on a computer there is no camera: a phone
    const said = []; let good = true, clean = true;
    for (const [width, height, he] of [[390, 664, false], [320, 568, true]]) { const p = await page({ viewport: { width, height }, hasTouch: true, isMobile: true }, { at: '' }); if (he) await p.click('#lang'); await p.setInputFiles('#files', PHOTOS.slice(0, 1)); await p.waitForFunction(() => document.querySelectorAll('#thumbs > div').length && !document.querySelector('#reading.busy'), null, { timeout: 60000 });
      const r = await p.evaluate(() => { const l = [...document.querySelectorAll('#ways > *')].map(e => e.getBoundingClientRect()); return { n: l.filter(b => b.width).length, one: new Set(l.map(b => Math.round(b.top))).size === 1, high: l.every(b => b.height >= 44), in: l.every(b => b.left >= 0 && b.right <= innerWidth && b.top >= 0 && b.bottom <= innerHeight), mine: document.getElementById('mine').getBoundingClientRect().top >= Math.max(...l.map(b => b.bottom)) }; });
      const ok = r.n === 5 && r.one && r.high && r.in && r.mine; good &&= ok; clean &&= !p.errors.length; said.push(`${width}: ${ok ? 'five in one row, "My cubes" below' : JSON.stringify(r)}`); }
    return [good, said.join('; '), clean];
  } },
  42: own('"My cubes": a trash icon on each row', '../../shared/test/cubes.cjs', 'polaris-cube', ...LIVE),
  50: { says: 'save a cube before it is started', test: async ({ page, url }) => {
    const p = await photos(page), tick = () => p.evaluate(() => !document.querySelector('#save svg').hasAttribute('hidden'));
    await p.click('#save'); await p.click('.naming button[type=button]'); const cancelled = !(await tick());
    await p.click('#save'); await p.fill('.naming input', 'Kept one'); await p.click('.naming button[type=submit]'); const ticked = await tick() && await p.isVisible('#checkYes');
    const mine = async () => { await p.goto('about:blank'); await p.goto(url); await p.waitForFunction(() => globalThis.app); await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); return p.locator('#mineList .own').allInnerTexts(); };
    const never = await mine(), kept = never.length === 1 && never[0].includes('Kept one'); await p.click('#mineList .pick'); await p.waitForSelector('#guide:not([hidden])'); const started = await mine(), once = started.length === 1 && started[0].includes('Kept one');
    return [cancelled && ticked && kept && once, `Cancel saves nothing: ${cancelled}; ✅ after OK: ${ticked}; in "My cubes" without a start, after the page was closed: ${kept}; started: one row: ${once}`, !p.errors.length];
  } },
  57: { says: 'photos that fit more than one cube: the reader chooses', test: async ({ page }) => {
    const p = await photos(page, fewTurns()), asked = await p.isVisible('#which'), n = await p.locator('#cubes button').count(), none = await p.isVisible('#noneBtn, #which [data-none], #which .row button:not(#whichBack)');
    if (asked) await p.click('#cubes button >> nth=1'); const chosen = await p.isVisible('#check');
    return [asked && n > 1 && n <= 4 && chosen && none, `"Which one is yours?": ${asked}, ${n} cubes, "None of these": ${none}, a tap on one: "Is this your cube?" ${chosen}`, !p.errors.length];
  } },
  65: { says: 'before the start: can the cube be solved?', test: async ({ page }) => {
    const p = await page(undefined, { at: '' }); await p.evaluate(() => { window.sand = []; const e = document.getElementById('reading'); new MutationObserver(() => { if (e.classList.contains('sand')) sand.push(e.textContent); }).observe(e, { attributes: true }); }); await p.setInputFiles('#files', PHOTOS); await p.waitForSelector('#check:not([hidden])', { timeout: 60000 }); const clock = await p.evaluate(() => sand[0] || '');
    const bad = await p.evaluate(async () => { const { FIELDS, read } = await import(new URL('src/hand.js', location.href.split(/[?#]/)[0]).href), { ready } = await import(new URL('src/bank.js', location.href.split(/[?#]/)[0]).href), c = read(ready((await (await fetch('cubes.json')).json())[4])), ids = FIELDS.filter(id => id.startsWith('star')), a = ids[0], b = ids.find(id => c[id] !== c[a]); [c[a], c[b]] = [c[b], c[a]]; return FIELDS.map(id => c[id]).join(''); });
    const q = await page(undefined, { at: `#check=${bad}0` }); await q.waitForTimeout(500); const refused = !await q.isVisible('#checkYes'), why = (await q.locator('.byhand .say.bad').allInnerTexts()).join(' ');
    return [/Analyzing/.test(clock) && refused && !!why, `photos: "${clock}"; two stars swapped: ${refused ? 'no "Yes, start"' : '"Yes, start" is there'}, "${why.slice(0, 80)}"`, !p.errors.length && !q.errors.length];
  } },
  69: { says: '"Back" goes one page back, "Go on" forward again', test: async ({ page }) => {
    const p = await photos(page); await p.click('#checkBack'); const six = await p.isVisible('#begin') && await p.isVisible('#onward'); await p.click('#onward'); const at = await p.isVisible('#check');
    const q = await photos(page, fewTurns()); await q.click('#cubes button >> nth=0'); await q.click('#checkBack'); const back = await q.isVisible('#which'); await q.click('#whichBack'); const photosAgain = await q.isVisible('#begin') && await q.isVisible('#onward'); await q.click('#onward'); const asked = await q.isVisible('#which');
    return [six && at && back && photosAgain && asked, `"Back" to the photos with "Go on": ${six}; "Go on" goes on: ${at}; with the question: back to it ${back}, then the photos ${photosAgain}, "Go on" asks again ${asked}`, !p.errors.length && !q.errors.length];
  } },
  82: { says: '">>" runs to the next sub-step', test: async ({ page }) => {
    const p = await guided(page); await p.evaluate(() => { Object.assign(app.PACE, { sentence: 6000, longest: 9000 }); app.go(app.steps.findIndex(s => s.stage === 'corners')); });
    const run = async () => { const from = await where(p); await p.click('#fast'); await p.waitForFunction(r => app.steps[app.at].round !== r && !document.getElementById('fast').classList.contains('on'), from.round, { timeout: 90000 }); const to = await where(p); return [from.at, to.at, await p.evaluate(i => app.steps[i - 1].round !== app.steps[i].round, to.at)]; };
    await p.waitForTimeout(500); const talking = await run();
    await p.waitForFunction(() => !app.busy, null, { timeout: 90000 }); const waiting = await run();
    await p.waitForTimeout(500); await p.click('#fast'); await p.click('#pause'); await p.waitForTimeout(2000); const held = await where(p); await p.waitForTimeout(3000); const still = (await where(p)).at === held.at && (await where(p)).turned === held.turned;
    const two = await p.evaluate(() => { const a = document.getElementById('next').getBoundingClientRect(), b = document.getElementById('fast').getBoundingClientRect(); return a.width > 0 && b.width > 0 && Math.abs(a.x - b.x) > 30; });
    return [talking[1] > talking[0] && talking[2] && waiting[1] > waiting[0] && waiting[2] && still && two, `while it talks: from page ${talking[0]} to ${talking[1]}, where a sub-step begins: ${talking[2]}; while it waits: page ${waiting[0]} to ${waiting[1]}, a sub-step: ${waiting[2]}; Pause stops it: ${still}; Next and ">>" are two buttons: ${two}`, !p.errors.length];
  } },
  90: { says: 'a short text says that the app is safe', test: async ({ page }) => {
    const said = []; let good = true, clean = true;
    for (const he of [false, true]) { const p = await page({ viewport: { width: 320, height: 568 }, hasTouch: true }, { at: '' }); if (he) await p.click('#lang'); const r = await p.evaluate(() => { const e = document.getElementById('safe'); return { text: e.innerText, link: e.querySelector('a')?.href || '', below: e.getBoundingClientRect().top >= document.getElementById('ways').getBoundingClientRect().bottom }; });
      const ok = (he ? HE : /Free, nothing to install, no sign-up.*stay on your phone/).test(r.text) && /github\.com\/boaznahum\/cubes-solutions\/.*apps\/polaris-cube/.test(r.link) && r.below; good &&= ok; clean &&= !p.errors.length; said.push(`${he ? 'Hebrew' : 'English'}: ${ok ? 'there, below the ways, with the link to the code' : JSON.stringify(r)}`); }
    return [good, said.join('; '), clean];
  } },
  94: { says: 'voice off: the text rolls, the pace can be set', test: async ({ page }) => {
    const p = await guided(page); await p.evaluate(() => { Object.assign(app.PACE, { sentence: 900, letter: 0, shortest: 900, longest: 900 }); app.go(app.steps.findIndex(s => s.stage === 'stars' && s.acts.length > 2)); });
    await p.waitForFunction(() => document.querySelectorAll('#rolled .old').length, null, { timeout: 30000 }).catch(() => {}); await p.waitForTimeout(700); const r = await p.evaluate(() => ({ old: document.querySelectorAll('#rolled .old').length, top: document.getElementById('rolled').scrollTop, busy: app.busy, next: !document.getElementById('next').disabled, speed: !!document.getElementById('speed')?.clientWidth }));
    return [r.old > 0 && r.top > 0 && r.next && r.speed, `${r.old} older sentences pushed up (scrolled ${r.top} px), Next on while it rolls: ${r.next}, the speed button: ${r.speed}`, !p.errors.length];
  } },
  97: { says: 'the version number at the top, on every screen', test: async ({ page }) => {
    const p = await page(undefined, { at: '' }), want = await p.evaluate(async () => (await import(new URL('src/version.js', location.href.split(/[?#]/)[0]).href)).VERSION), wrong = [];
    const look = async where => { const r = await p.evaluate(() => { const e = document.getElementById('version'), b = e.getBoundingClientRect(); return [e.textContent, b.width > 0 && b.top < 60, parseFloat(getComputedStyle(e).fontSize)]; }); if (r[0] !== want || !r[1] || r[2] > 13) wrong.push(`${where}: ${r}`); };
    await look('first'); await p.click('#tutorialLink'); await look('Tutorial'); await p.click('#mineBack'); await p.click('#mine'); await look('My cubes'); await p.click('#mineBack'); await p.click('#choose'); await p.waitForSelector('#list button'); await look('ready cubes'); await p.click('#list button'); await p.waitForSelector('#guide:not([hidden])'); await look('guiding'); await p.click('#restart'); await p.click('#lang'); await look('Hebrew');
    return [!wrong.length, wrong.length ? wrong.join('; ') : `"${want}" on six screens`, !p.errors.length];
  } },
  107: own('photos in very uneven light', 'photos.mjs', '3', 'real, uneven'),
  127: { says: 'the version number takes no line of its own', test: async ({ page }) => {
    const said = []; let good = true, clean = true;
    for (const [width, he] of [[390, false], [320, false], [390, true], [320, true]]) { const p = await page({ viewport: { width, height: 664 }, hasTouch: true }, { at: '' }); if (he) await p.click('#lang');
      const r = await p.evaluate(() => { const v = document.getElementById('version'), m = document.getElementById('menuBtn').getBoundingClientRect(), row = document.querySelector('.crumb'), b = v.getBoundingClientRect(), h = () => [row.offsetHeight, document.getElementById('ways').getBoundingClientRect().top]; const was = h(); v.style.display = 'none'; const no = h(); v.style.display = ''; return { same: b.top < m.bottom && b.bottom > m.top, row: was[0], moved: was[1] - no[1] }; });
      const ok = r.same && r.row <= 52 && !r.moved; good &&= ok; clean &&= !p.errors.length; said.push(`${width}${he ? ' Hebrew' : ''}: ${ok ? 'in the first line' : JSON.stringify(r)}`); }
    return [good, said.join('; '), clean];
  } },
  135: { says: 'a menu at the top left: the guide, release notes, about', test: async ({ page }) => {
    const said = []; let good = true, clean = true;
    for (const he of [false, true]) { const p = await page({ viewport: { width: 320, height: 568 }, hasTouch: true }, { at: '' }); if (he) await p.click('#lang'); const b = await p.locator('#menuBtn').boundingBox(), side = he ? b.x > 160 : b.x < 60;
      await p.click('#menuBtn'); const links = await p.locator('#menu a.m-row').evaluateAll(l => l.map(a => a.getAttribute('href'))); await p.click('#menu [data-part=notes]'); const notes = await p.locator('#menu li').count(), now = await p.locator('#menu .now').innerText(); await p.click('#menu [data-part=about]'); const about = await p.locator('#menu .made').count(); await p.goBack(); const shut = !await p.locator('#menu').count();
      const ok = side && b.y < 40 && links[0]?.includes('guides/polaris-cube') && links[1] === '../' && notes > 5 && /\d\.\d/.test(now) && about === 1 && shut; good &&= ok; clean &&= !p.errors.length; said.push(`${he ? 'Hebrew' : 'English'}: ${ok ? `guide, all apps, ${notes} versions, about; Back closes it` : JSON.stringify({ side, links, notes, now, about, shut })}`); }
    return [good, said.join('; '), clean];
  } },
  256: { says: 'the ready cubes: Back at the top, and it stays', test: async ({ page }) => {
    const said = []; let good = true, clean = true;
    for (const [width, height, he] of [[390, 664, false], [320, 568, true]]) { const p = await page({ viewport: { width, height }, hasTouch: true }, { at: '' }); if (he) await p.click('#lang'); await p.click('#choose'); await p.waitForSelector('#list button'); await p.evaluate(() => scrollTo(0, document.documentElement.scrollHeight)); await p.waitForTimeout(200);
      const r = await p.evaluate(() => { const b = document.getElementById('bankBack').getBoundingClientRect(); return { moved: scrollY, seen: document.elementFromPoint(b.x + b.width / 2, b.y + b.height / 2)?.id === 'bankBack', top: b.top >= 0 && b.bottom < innerHeight / 3, high: b.height >= 44 }; }); await p.click('#bankBack'); const back = await p.isVisible('#begin');
      const ok = r.moved > 50 && r.seen && r.top && r.high && back; good &&= ok; clean &&= !p.errors.length; said.push(`${width}: ${ok ? 'at the top also at the end of the list' : JSON.stringify({ ...r, back })}`); }
    return [good, said.join('; '), clean];
  } },
  257: { says: '"Moves": every move with its letter, and back to the step', test: async ({ page }) => {
    const p = await guided(page, 'p08', undefined, '&step=2.2'); const was = await where(p); await p.click('#movesBtn'); const letters = await p.locator('#chart figcaption').allTextContents(); await p.click('#movesDone'); const a = await where(p), gone = !await p.isVisible('#chart figcaption') || (await p.evaluate(() => app.steps[app.at].chart)); await p.click('#movesBtn'); await p.goBack(); const b = await where(p);
    const all = ['R', 'L', 'B', 'F', 'r', 'f'].every(l => letters.includes(l)); return [all && a.at === was.at && b.at === was.at && !!gone, `the list: ${letters.join(' ')}; "Back to your step": page ${a.at}, the phone's Back: page ${b.at}, from ${was.at}`, !p.errors.length];
  } },
  258: { says: 'the hidden faces near the cube, the cube as large as the buttons allow', test: async ({ page }) => {
    const p = await guided(page, 'p01', { viewport: { width: 390, height: 664 } }); const said = [];
    for (const [stage, k] of [['corners', 1], ['stars', 1], ['leaves', 2]]) { await p.evaluate(([s, k]) => app.go(app.steps.findIndex(x => x.stage === s && !x.intro) + k), [stage, k]); await p.waitForTimeout(2500);
      said.push(await p.evaluate(() => { const c = app.drawing.el, d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data, box = c.getBoundingClientRect(), s = c.width / box.width; let x0 = c.width, x1 = 0, y0 = c.height, y1 = 0; for (let y = 0; y < c.height; y += 2) for (let x = 0; x < c.width; x += 2) if (d[(y * c.width + x) * 4 + 3] > 128) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
        let under = 0; for (const id of ['pace', 'movesBtn']) { const e = document.getElementById(id), r = e.getBoundingClientRect(); if (e.hidden || !r.width) continue; for (let y = Math.max(0, Math.round((r.top - box.top) * s)); y < Math.min(c.height, (r.bottom - box.top) * s); y += 2) for (let x = Math.max(0, Math.round((r.left - box.left) * s)); x < Math.min(c.width, (r.right - box.left) * s); x += 2) if (d[(y * c.width + x) * 4 + 3] > 128) under++; }
        return { fills: +Math.max((x1 - x0) / c.width, (y1 - y0) / c.height).toFixed(2), under }; })); }
    return [said.every(r => r.fills >= .85 && r.under < 30), `Steps 1, 2, 3: the drawing fills ${said.map(r => r.fills).join(', ')} of its room; points under a button: ${said.map(r => r.under).join(', ')}`, !p.errors.length];
  } },
  259: { says: 'arrows first, then all the moves on one page', test: async ({ page }) => { const p = await page(undefined, { at: '' }), r = await rows(p); return [r.many > 50 && !r.cut.length && !r.bare.length, `${r.many} rows of moves: not whole on one page ${r.cut.length}, without arrows before them ${r.bare.length} (${r.bare.slice(0, 3)})`, !p.errors.length]; } },
  260: { says: 'clearer arrows: an axis and ring for the whole puzzle, thicker in the small pictures', test: async ({ page }) => {
    const p = await page(undefined, { at: '' }), r = await p.evaluate(async () => { const load = f => import(new URL(f, location.href.split(/[?#]/)[0]).href), { arrows, bodies, SMALL } = await load('src/arrows.js'), { act } = await load('src/way.js'), { camera } = await load('src/render.js'), { VIEW } = await load('src/draw.js'), eye = camera(VIEW.yaw, VIEW.pitch).slice(6); return { hold: arrows(act({ hold: 'UR' }), eye).some(a => a.axis), thick: SMALL > 1 && bodies(act({ turn: 'URF' }), eye, SMALL)[0].bold === SMALL }; });
    await p.click('#tutorialLink'); await p.click('#puzzle'); await p.waitForSelector('#guide:not([hidden])'); return [r.hold && r.thick, `the whole puzzle has an axis: ${r.hold}; the small pictures have thicker arrows: ${r.thick}`, !p.errors.length];
  } },
  261: { says: 'the six photos on one page', test: async ({ page }) => {
    const p = await photos(page); await p.click('#checkBack'); const r = await p.evaluate(() => ({ n: document.querySelectorAll('#thumbs > div canvas').length, here: !document.getElementById('begin').hidden, camera: !!document.getElementById('shot'), gallery: document.getElementById('files').multiple })); await p.click('#thumbs > div > button'); const dots = await p.isVisible('#corners #big');
    return [r.n === 6 && r.here && r.camera && r.gallery && dots, `${r.n} photos on the first page, camera ${r.camera}, gallery ${r.gallery}, a tap on one: its four dots ${dots}`, !p.errors.length];
  } },
  262: { says: '"Save" on "Is this your cube?"', test: async ({ page }) => {
    const p = await photos(page), row = await p.evaluate(() => { const [a, b] = ['save', 'checkYes'].map(id => document.getElementById(id).getBoundingClientRect()); return a.width > 0 && Math.abs(a.top - b.top) < 4 && a.height >= 44; }); await p.click('#save'); await p.click('.naming button[type=submit]'); const tick = await p.evaluate(() => !document.querySelector('#save svg').hasAttribute('hidden'));
    return [row && tick, `beside "Yes, start": ${row}; saved, ✅: ${tick}`, !p.errors.length];
  } },
  263: { says: 'on a phone held sideways all fits', test: async ({ page }) => {      // the first screen also: 208
    const bad = []; let clean = true;
    for (const [width, height] of [[844, 390], [667, 375], [568, 320]]) for (const he of [false, true]) { const p = await page({ viewport: { width, height }, hasTouch: true }, { at: '' }); if (he) await p.click('#lang');
      const look = async what => { const r = await p.evaluate(() => { const l = [...document.querySelectorAll('main button, #ways > *')].filter(e => e.offsetParent && !e.closest('#thumbs') && e.id !== 'tutorialLink' || e.matches('#thumbs .link')); return l.filter(e => { const b = e.getBoundingClientRect(); return b.width && (b.bottom > innerHeight + 1 || b.right > innerWidth + 1 || b.left < -1 || b.top < -4); }).map(e => e.id || e.textContent.trim().slice(0, 12) || e.closest('#thumbs') && 'a trash'); }); if (r.length) bad.push(`${width}x${height}${he ? ' he' : ''} ${what}: ${[...new Set(r)]}`); };
      await look('first'); await p.setInputFiles('#files', PHOTOS); await p.waitForSelector('#check:not([hidden])', { timeout: 60000 }); await p.evaluate(() => scrollTo(0, 0)); await look('check'); await p.click('#checkBack'); await p.evaluate(() => scrollTo(0, 0)); await look('photos'); clean &&= !p.errors.length; await p.context().close(); }
    return [!bad.length, bad.length ? bad.slice(0, 4).join('; ') : 'the first screen, the six photos and "Is this your cube?" on three sizes, both languages', clean];
  } },
  265: { says: 'an arrow from the piece to its place, before the moves (Steps 2 and 3)', test: async ({ page }) => {      // on the screen in Step 2: 221
    const p = await page(undefined, { at: '' }), r = await rows(p); return [r.many > 50 && !r.bare.length, `${r.many} rows of moves, without such arrows before them: ${r.bare.length} (${r.bare.slice(0, 3)})`, !p.errors.length];
  } },
  266: { says: 'small signs on the pieces: done, wrong, safe', test: async ({ page }) => {
    const p = await guided(page, 'p08', undefined, '&step=2.1'), kinds = await p.evaluate(() => [...new Set(app.steps.flatMap(s => [s.marks, ...s.acts.map(a => a.marks || [])].flat()).map(m => m.badge).filter(Boolean))].sort()), i = await p.evaluate(() => app.steps.findIndex(s => s.stage === 'stars' && s.marks.filter(m => m.badge).length > 3));
    const points = async () => { await p.evaluate(i => app.go(i), i); await p.waitForTimeout(6000); return p.evaluate(() => { const c = app.drawing.el, d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; return d.join(); }); };
    await p.evaluate(() => { app.drawing.signed = true; }); const on = await points(); await p.evaluate(() => { app.drawing.signed = false; }); const off = await points(), drawn = on !== off;
    return [kinds.join() === 'no,safe,yes' && drawn, `kinds of signs: ${kinds}; seen on the picture: ${drawn}`, !p.errors.length];
  } },
  267: { says: 'help lessons during a step, which return to it', test: async ({ page }) => {
    const p = await guided(page, 'p08', undefined, '&step=2.2'), n = await p.locator('#tips button').count(), said = []; let good = n === 2;
    for (let k = 0; k < n; k++) { const was = await where(p); await p.click(`#tips button >> nth=${k}`); const inside = await p.isVisible('#lessonBack'), title = await p.innerText('#lesson'); await p.click('#lessonBack'); await p.waitForTimeout(300); const now = await where(p), ok = inside && now.at === was.at && await p.isVisible('#tips'); good &&= ok; said.push(`"${title}" and back to page ${now.at}: ${ok}`); }
    return [good, said.join('; '), !p.errors.length];
  } },
  268: { says: 'the best view of the cube for each step', test: async ({ page }) => {
    const p = await guided(page, 'p01'), views = {}; for (const s of ['corners', 'stars', 'leaves']) { await p.evaluate(s => app.go(app.steps.findIndex(x => x.stage === s && !x.intro)), s); await p.waitForTimeout(300); views[s] = await p.evaluate(() => JSON.stringify(app.drawing.view)); }
    return [views.leaves !== views.stars, `the view in Steps 1, 2, 3: ${views.corners}, ${views.stars}, ${views.leaves} (that no piece in question is hidden: script.mjs)`, !p.errors.length];
  } },
  272: own('a settings icon, with a switch for the signs', '../../shared/test/_settings.cjs', ...LIVE),
  284: own('Step 1: the 8 corners flash cyan when it says "like a 2x2"', 'like_2x2.cjs', ...LIVE),
  271: { says: 'a smooth zoom when the hidden faces appear or go', test: () => { process.env.ONLY = 'zoom'; return own('', 'new_26.cjs', ...LIVE).test().finally(() => delete process.env.ONLY); } },
  274: { says: 'a click when a layer turns', test: () => { process.env.ONLY = 'click'; return own('', 'new_26.cjs', ...LIVE).test().finally(() => delete process.env.ONLY); } },
  275: { says: 'icons at the top, with a gear', test: () => { process.env.ONLY = 'icons'; return own('', 'new_26.cjs', ...LIVE).test().finally(() => delete process.env.ONLY); } },
  276: { says: 'the lock and the tick travel with their piece', test: () => { process.env.ONLY = 'locks'; return own('', 'new_26.cjs', ...LIVE).test().finally(() => delete process.env.ONLY); } },
  312: own('the last sentence is whole after the phone is turned', '../../shared/test/_rolled.cjs', 'polaris-cube', ...LIVE),
  279: { says: 'play with the cube: not built in the Polaris before Boaz says so', test: async () => [false, 'no test yet'] },
  316: { says: 'no "home gate": the place of Step 3 keeps its recorded name, "the source"', test: async () => { const fs = require('fs'), dir = path.join(__dirname, '../src'), found = [...fs.readdirSync(dir).map(f => path.join(dir, f)), path.join(__dirname, '../index.html')].filter(f => fs.statSync(f).isFile() && /home gate|שער הבית/i.test(fs.readFileSync(f, 'utf8'))); return [!found.length, found.length ? `"home gate" in ${found.map(f => path.basename(f))}` : 'nowhere in the app']; } },
});
(async () => {
  const site = await open(args.includes('live') ? 'live' : ''), done = {}; let bad = 0;
  for (const n of Object.keys(TESTS).filter(n => !only.length || only.includes(n))) {
    let r; try { r = await TESTS[n].test(site); if (r[2] === false) bad++; } catch (e) { r = [false, 'ERROR ' + e.message.split('\n')[0]]; bad++; }      // r[2]: what is on the site already works
    done[n] = r[0]; console.log(`${r[0] ? 'FIXED' : 'OPEN '} #${n} ${TESTS[n].says}: ${r[1]}`);
  }
  if (args.includes('issues')) for (const i of JSON.parse(execFileSync('gh', ['api', 'repos/boaznahum/cubes-solutions/issues?state=open&labels=polaris-app&per_page=100'], { encoding: 'utf8' }))) {
    if (!TESTS[i.number]) { bad++; console.log(`WRONG #${i.number} has no test: ${i.title}`); } else if (live(i.labels.map(l => l.name), 'polaris') && done[i.number] === false) { bad++; console.log(`WRONG #${i.number} is live and not done`); }
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
