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
