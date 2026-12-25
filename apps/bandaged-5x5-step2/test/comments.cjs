// Boaz's comments on the app are GitHub issues with the label "bandaged app": is each one fixed?   NODE_PATH=$(npm root -g) node test/comments.cjs [live] [issues] [ONLY NUMBERS ...]
// One test for each issue, by its number, in TESTS. It looks at what the app does, not at how it is built. It says FIXED or OPEN; that an issue is open is not an error.
// ROOT=DIR: another copy of the repository, to see that a test says FIXED when the change is made.   (from the beginner 3x3 app)
// issues: also compares with GitHub (gh api): an issue that has no test yet, or whose title was changed; one that is closed or "live: please check" and isn't fixed (exit 1
// for each of these); one that is fixed and has no label yet; and what Boaz wrote last, to be read. Only his issues count: the repository is public.
const { execFileSync } = require('child_process'), { devices } = require('playwright'), { open, ready, next, kept, facesOf, photosOf, scrambled, toTheEnd, done, shown, readAll, taken, root } = require('./site.cjs');
const args = process.argv.slice(2), github = args.includes('issues'), only = args.filter(a => /^\d+$/.test(a)), address = args.find(a => a !== 'issues' && !only.includes(a));
const REPO = 'repos/boaznahum/cubes-solutions', BOAZ = 'boaznahum', TOPIC = 'bandaged app', LIVE = 'live: please check', api = q => JSON.parse(execFileSync('gh', ['api', `${REPO}/${q}`], { encoding: 'utf8', maxBuffer: 1e8 }));
const count = (a, b) => Object.keys(a).filter(k => a[k] !== b[k]).length, sorted = l => [...l].sort().join();
/** Two squares of the cube change colours, as stickers do. */
const swapped = (c, pairs) => Object.fromEntries(pairs.flatMap(([a, b]) => [[a, c[b]], [b, c[a]]]));
/** The button for the voice, the highest one: {top, size, name}; click: tap it. */
const speaker = (p, click) => p.evaluate(click => { const l = [...document.querySelectorAll('#guide button, #guide a, header button, .crumb button')].map(e => ({ e, r: e.getBoundingClientRect(), name: `${e.getAttribute('aria-label') || ''} ${e.title || ''} ${e.textContent}`.trim() })).filter(x => /voice|sound|mute/i.test(x.name) && x.r.width > 0).sort((a, b) => a.r.top - b.r.top)[0]; if (!l) return null; if (click) l.e.click(); return { top: Math.round(l.r.top + scrollY), size: Math.round(Math.min(l.r.width, l.r.height)), name: l.name }; }, click);

/** From a ready cube to the page's end: is this step's goal reached? */
const stage = (goal, says) => ({ says, test: async ({ page }) => {
  const p = await page(); await ready(p, 0); const e = await toTheEnd(p), is = done(e.colours)[goal]; return [is && !p.errors.length, `a ready cube ends ${is ? 'with' : 'WITHOUT'} ${goal} done, after ${e.steps} steps, at "${e.title}" ${p.errors.join(' ')}`];
} });
const TESTS = {
  12: { says: 'a button that opens the camera', test: async ({ page }) => {      // Android opens the camera only for a button of its own (capture); the gallery must stay, and a computer has only "Add photos"
    const buttons = q => q.evaluate(() => [...document.querySelectorAll('#photos input[type=file]')].map(e => { const l = e.closest('label') || document.querySelector(`label[for="${e.id}"]`) || document.body, r = l.getBoundingClientRect(); return { camera: e.hasAttribute('capture'), seen: r.width > 40 && r.height > 30 && l !== document.body, text: l.innerText.trim() }; }));
    const p = await page('', devices['Pixel 7']), look = await buttons(p), camera = look.find(x => x.camera), gallery = look.find(x => !x.camera); if (!camera || !camera.seen) return [false, `no button for the camera (${look.map(x => `"${x.text}": the gallery`).join(', ')})`];
    const desk = (await buttons(await page('', { viewport: { width: 1200, height: 800 } }))).filter(x => x.seen), shots = await photosOf(p, (await facesOf(p, 3)).faces), told = [];
    for (const [k, s] of shots.entries()) { await p.setInputFiles('#photos input[type=file][capture]', s); await readAll(p, k + 1); told.push(await p.textContent('#problem')); }
    const on = await p.locator('#check').isVisible(), counts = told.slice(0, 5).every((t, k) => t.includes(5 - k));
    return [!!gallery && gallery.seen && on && counts && desk.length === 1 && !desk[0].camera && !p.errors.length, `"${camera.text}" opens the camera, six photos one by one ${on ? 'give the cube' : "don't give the cube"}, the page counts what is missing: ${counts}${gallery ? '' : ', but the gallery is gone'}; on a computer: ${desk.map(x => x.text).join(', ')}`];
  } },
  13: { says: 'voice off as an icon at the top', test: async ({ page, started }) => {      // big enough, silent at once, the step goes on; on says the step again; the choice holds for another cube and the next visit
    const p = await page('', undefined, 6); await ready(p, 3); await p.waitForTimeout(700); const b = await speaker(p); if (!b || b.top > 110) return [false, b ? `the button "${b.name}" is ${b.top} px from the top, below the cube` : 'no button for the voice'];
    const state = () => p.evaluate(() => ({ quiet: !window.media || window.media.paused, n: window.played.length, text: document.getElementById('subtitle').textContent })), at = async () => (await kept(p)).at, step = await at(), one = await state();
    await speaker(p, true); await p.waitForTimeout(150); const off = await state(), name = (await speaker(p)).name; await p.waitForFunction(t => document.getElementById('subtitle').textContent !== t, off.text, { timeout: 12000 }).catch(() => {}); const later = await state(), goes = later.text !== off.text && later.n === one.n;
    await speaker(p, true); await p.waitForTimeout(700); const on = await state(), back = (await speaker(p)).name; const same = await at() === step; await speaker(p, true);
    await p.click('#restart'); await ready(p, 4); await p.waitForTimeout(400); const other = (await speaker(p)).name === name; await p.goto('about:blank'); await p.goto(p.start); await started(p); await ready(p, 5); await p.waitForTimeout(400); const visit = (await speaker(p)).name === name && (await state()).n === 0;
    const all = { 'at least 32 px': b.size >= 32, 'it speaks before': !one.quiet, 'silent at once': off.quiet, 'its name changes': name !== b.name && back === b.name, 'the step goes on with the text': goes, 'on: said again': !on.quiet && on.n > one.n, 'the step stays': same, 'holds for another cube': other, 'holds for the next visit': visit, 'no error': !p.errors.length };
    return [Object.values(all).every(Boolean), `${b.top} px from the top, ${b.size} px big; ${Object.entries(all).map(([k, v]) => `${k}: ${v ? 'yes' : 'NO'}`).join(', ')} ${p.errors.join(' ')}`];
  } },
  14: { says: 'arrows that show what a turn is for', test: async ({ page }) => {      // Advanced: before the first turn something is drawn that is neither the cube nor an outline, and its colour is gone while the layer turns
    const kinds = { 'the whole cube': /^[y]/, Dw: /^Dw/, 'the moves of a case': null }, told = [];
    for (const [name, first] of Object.entries(kinds)) {
      const p = await page(); const [cube, at] = await p.evaluate(async src => {
        const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { ready } = await load('bank.js'), { script } = await load('guide.js'), { readPage } = await load('page.js'), { cases } = readPage(await (await fetch('../../guides/bandaged-5x5/index.html')).text()), bank = await (await fetch('cubes.json')).json();
        let best = [0, 999]; bank.forEach((c, n) => { const at = script(ready(c), cases, 'quick', 'bank').findIndex(s => (src ? !s.sequence && s.turn.length && new RegExp(src).test(s.turn[0]) : s.sequence)); if (at > 0 && at < best[1]) best = [n, at]; }); return best;
      }, first && first.source);
      if (at === 999) { told.push([name, false, 'no ready cube has it']); continue; }
      await ready(p, cube); await p.click('[data-way=quick]');
      await p.evaluate(() => { window.turning = false; const g = document.getElementById('cube').getContext('2d'), alpha = Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype, 'globalAlpha'); Object.defineProperty(g, 'globalAlpha', { get() { return alpha.get.call(g); }, set(v) { if (v === .3) window.turning = true; alpha.set.call(g, v); } }); });      // draw.js: .3 only while a layer turns
      while ((await kept(p)).at < at) { await p.evaluate(() => { window.turning = false; }); await next(p); }
      const r = await p.evaluate(async ([n, at]) => {
        const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { ready } = await load('bank.js'), { script } = await load('guide.js'), { readPage } = await load('page.js'), { Drawing } = await load('draw.js'), { cases } = readPage(await (await fetch('../../guides/bandaged-5x5/index.html')).text()), s = script(ready((await (await fetch('cubes.json')).json())[n]), cases, 'quick', 'bank')[at];
        const el = document.getElementById('cube'), c = document.createElement('canvas'); c.style.cssText = `position:fixed;left:-9999px;top:0;width:${el.clientWidth}px`; document.body.append(c); new Drawing(c).show(s.cube, s.tile ? [{ place: s.tile, colour: 'orange' }] : []);
        const data = e => e.getContext('2d').getImageData(0, 0, e.width, e.height).data, plain = data(c), hue = (d, i) => `${d[i] >> 3},${d[i + 1] >> 3},${d[i + 2] >> 3}`; let more = 0, ink = null;
        for (let k = 0; k < 400 && !window.turning; k++) { const d = data(el), n = {}; let m = 0; if (window.turning) break; for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 200 && Math.abs(d[i] - plain[i]) + Math.abs(d[i + 1] - plain[i + 1]) + Math.abs(d[i + 2] - plain[i + 2]) > 90) { m++; const h = hue(d, i); n[h] = (n[h] || 0) + 1; } if (m > more) { more = m; ink = Object.entries(n).sort((a, b) => b[1] - a[1])[0]; } await new Promise(r => setTimeout(r, 40)); }
        let left = 0; const turned = window.turning; await new Promise(r => setTimeout(r, 250)); for (let k = 0; k < 8 && ink; k++) { const d = data(el); let m = 0; for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 200 && hue(d, i) === ink[0]) m++; left = Math.max(left, m); await new Promise(r => setTimeout(r, 40)); }
        return { more, ink, left, turned, turn: s.turn.join(' ') };
      }, [cube, at]);
      const is = r.turned && r.more > 400 && r.left < r.ink[1] * .1 && !p.errors.length; told.push([name, is, `${r.turn}: ${r.more > 400 ? `an arrow, ${r.left < r.ink[1] * .1 ? 'gone when the turn begins' : 'STILL THERE while it turns'}` : 'nothing'}${r.turned ? '' : ' (no turn seen)'}`]);
    }
    return [told.every(t => t[1]), told.map(([n, , t]) => `${n} (${t})`).join('; ')];
  } },
  15: { says: 'stickers in wrong places: detect and announce', test: async ({ page }) => {      // moved stickers are announced; a good cube opens as always. (How often, on many cubes: test/stickers.mjs)
    const some = { two: [['F32', 'R55']], four: [['F32', 'R55'], ['B31', 'L53']], six: [['F32', 'R55'], ['B31', 'L53'], ['D11', 'R33']] }, told = [];
    const good = await page(), { colours, faces } = await facesOf(good, 3), g = await shown(good, await photosOf(good, faces)); if (!g.start || /sticker/i.test(g.says)) return [false, `a good cube doesn't open: ${g.screen}: ${g.says}`];
    const edge = Object.keys(colours).filter(id => /[FRBL](3[15]|5[1-5]|4[15])/.test(id)), pairs = []; for (const a of edge) { const b = edge.find(b => b[0] !== a[0] && colours[a] !== colours[b] && !pairs.flat().includes(b)); if (b && !pairs.flat().includes(a) && pairs.length < 3) pairs.push([a, b]); }
    for (const [k, name] of ['two', 'four', 'six'].entries()) { const p = await page(), s = await shown(p, await photosOf(p, (await facesOf(p, 3, swapped(colours, pairs.slice(0, k + 1)))).faces)); told.push([name, /sticker/i.test(s.text), s.says, s.start]); }
    return [told.every(t => t[1]), told.map(([n, is, t, start]) => `${n} moved: ${is ? 'announced' : 'not announced'}: "${t.slice(0, 120)}"${start ? ', with "Yes, start"' : ''}`).join('; ')];
  } },
  16: { says: 'tap a square to put its colour right', test: async ({ page }) => {      // "Is this your cube?": tap a square that was read wrong, choose its colour; a long tile keeps its two squares together
    const NAMES = { B: 'blue', R: 'red', G: 'green', O: 'orange', Y: 'yellow', W: 'white' }, told = [];
    for (const [name, long] of [['a small square', false], ['a long tile', true]]) {
      const p = await page(), { colours, faces, tiles } = await facesOf(p, 3), tile = tiles.find(t => /^[FR]/.test(t)), ids = long ? tile.split(' ') : [Object.keys(colours).find(id => /^[FR]4[24]/.test(id) && !tiles.join().includes(id))], other = Object.keys(NAMES).find(c => c !== colours[ids[0]] && !'YW'.includes(c));
      const s = await shown(p, await photosOf(p, (await facesOf(p, 3, Object.fromEntries(ids.map(id => [id, other])))).faces)); if (s.screen !== 'check') { told.push([name, false, `no "Is this your cube?": ${s.says}`]); continue; }
      const [x, y] = await p.evaluate(async id => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing } = await load('draw.js'), { PLACE, SPIN } = await load('cube.js'), e = document.getElementById('checkCube'), d = new Drawing(e); e.scrollIntoView({ block: 'center' }); d.size(); const r = e.getBoundingClientRect(), [x, y] = d.at(PLACE[id].map((v, i) => v + SPIN[id][i] * .5)); return [r.left + x * r.width / e.width, r.top + y * r.height / e.height]; }, ids[0]);
      const seen = () => p.locator('button:visible, [role=button]:visible, [role=radio]:visible').count(), was = await seen(); await p.touchscreen.tap(x, y); await p.waitForTimeout(400);
      const pick = p.getByRole('button', { name: new RegExp(NAMES[colours[ids[0]]], 'i') }).or(p.getByRole('radio', { name: new RegExp(NAMES[colours[ids[0]]], 'i') })).first(); if (await seen() < was + 5 || !(await pick.isVisible().catch(() => false))) { told.push([name, false, 'a tap brings no colours to choose from']); continue; }
      await pick.click(); await p.waitForTimeout(300); const now = await taken(p), off = count(colours, now.colours); told.push([name, !off && !p.errors.length, off ? `${off} squares are still wrong` : 'right after one tap and one colour']);
    }
    return [told.every(t => t[1]), told.map(([n, , t]) => `${n}: ${t}`).join('; ')];
  } },
  17: { says: 'Hebrew, voice and subtitles', test: async ({ page, started }) => {      // for everyone, without a special address: a button on the first screen and while solving, the same step in the other language, with a recorded voice; the phone remembers it
    const p = await page('', undefined, 1), button = () => p.getByRole('button', { name: /^(עברית|English)$/ }).locator('visible=true').first(), hebrew = () => p.evaluate(() => /[א-ת]/.test(document.getElementById('subtitle').textContent)); if (!(await button().isVisible().catch(() => false))) return [false, 'no language button'];
    await p.goto('about:blank'); await p.goto(p.start); await started(p); const remembered = await button().isVisible().catch(() => false);
    await ready(p, 3); for (let k = 0; k < 4; k++) await next(p); if (!(await button().isVisible().catch(() => false))) return [false, 'no language button while solving'];
    if (await hebrew()) { await button().click(); await p.waitForTimeout(500); } const step = (await kept(p)).at; await button().click(); await p.waitForTimeout(600); const there = await hebrew(), rtl = await p.evaluate(() => getComputedStyle(document.getElementById('subtitle')).direction) === 'rtl', same = (await kept(p)).at === step;
    const before = await p.evaluate(() => window.played.length); await p.click('#pause'); await p.waitForTimeout(900); const voice = await p.evaluate(() => window.played.length) > before || await p.evaluate(() => window.played.some(s => /\/he\//.test(s))); await button().click(); await p.waitForTimeout(500); const back = !(await hebrew()) && (await kept(p)).at === step;
    const all = { 'the subtitles are Hebrew': there, 'right to left': rtl, 'the same step': same, 'a recorded voice': voice, 'and back': back, 'the button on the next visit': remembered, 'no error': !p.errors.length }; return [Object.values(all).every(Boolean), Object.entries(all).map(([k, v]) => `${k}: ${v ? 'yes' : 'NO'}`).join(', ') + ' ' + p.errors.join(' ')];
  } },
  18: { says: 'one QA command for everything', test: async () => {      // it is on main, so that every session has it. (Has every issue a test? "NO TEST" below says it)
    const there = f => { try { execFileSync('git', ['-C', root, 'cat-file', '-e', `origin/main:apps/bandaged-5x5-step2/test/${f}`], { stdio: 'ignore' }); return true; } catch { return false; } }, no = ['qa.py', 'comments.cjs'].filter(f => !there(f)); return [!no.length, no.length ? `not on main yet: ${no.join(', ')}` : 'test/qa.py is on main'];
  } },
  19: { says: 'photos in very uneven light', test: async ({ page }) => {      // each photo in another strong light, three mixes, two cubes: every square is read right. (His real photos: test/light.mjs, by qa.py --photos)
    const L = [[1, 1, 1], [1.05, .95, .75], [1.1, .85, .5], [1.15, .75, .33], [.8, .95, 1.2], [.85, 1.1, .85], [.4, .4, .4], [.45, .34, .2], [1.5, 1.5, 1.5]], told = [];
    await Promise.all([3, 6].map(async n => { for (const mix of [1, 2, 3]) { const p = await page(), { colours, faces } = await facesOf(p, n), s = await shown(p, await photosOf(p, faces, faces.map((_, i) => L[(i * mix + mix + (i > 2)) % L.length]))); const off = s.start ? count(colours, (await taken(p)).colours) : 0; told.push([off || !s.start, s.start ? `${off} wrong${off && !s.says ? ' AND NOTHING SAID' : ''}` : 'asks for new photos']); await p.context().close(); } }));
    return [told.every(([no]) => !no), `squares in ${told.length} sets of made-up photos: ${told.map(t => t[1]).join(', ')}`];
  } },
  20: { says: 'My cubes, with names', test: async ({ page, started }) => {      // the first time ever it says that it is empty; then every cube from photos is in it, with a name, also on the next visit, and opens again
    const p = await page(), button = () => p.getByRole('button', { name: /my cubes/i }).locator('visible=true').first(), text = async () => (await p.locator('main').innerText()).replace(/\s+/g, ' '); if (!(await button().isVisible().catch(() => false))) return [false, 'no button "My cubes"'];
    await button().click(); await p.waitForTimeout(400); const empty = /no cubes?|empty|nothing|yet/i.test(await text()), cubes = [];
    for (const n of [3, 5]) { await p.goto('about:blank'); await p.goto(p.start); await started(p); const { colours, faces } = await facesOf(p, n); await shown(p, await photosOf(p, faces)); await taken(p); cubes.push(colours); }
    await p.goto('about:blank'); await p.goto(p.start); await started(p); await button().click(); await p.waitForTimeout(400); const rows = p.locator('section:visible button:has(canvas):visible, section:visible li:visible:has(canvas)'), n = await rows.count(), names = await rows.allInnerTexts();
    let opens = false; if (n) { await rows.first().click(); await p.waitForTimeout(700); if (await p.locator('#guide').isVisible()) { const k = (await kept(p)).colours; opens = cubes.some(c => !count(c, k)); } }
    const all = { 'says that it is empty': empty, 'both cubes are there on the next visit': n === 2, 'each has a name': n > 0 && names.every(t => /[a-z]{2}/i.test(t)) && new Set(names).size === n, 'opens the right cube': opens, 'no error': !p.errors.length }; return [Object.values(all).every(Boolean), Object.entries(all).map(([k, v]) => `${k}: ${v ? 'yes' : 'NO'}`).join(', ')];
  } },
  22: { says: 'all steps of the guide', test: async (a) => TESTS[26].test(a) },      // from a full scramble to a solved cube: the same as its last stage
  23: stage('steps 3 and 4', 'stage A, steps 3 and 4 (long tiles home, yellow centres)'),      // all of these look only at the cube at the end; the solution of each step has its own stress test (STEPS in qa.py)
  24: stage('step 5', 'stage B, step 5 (finish the 3x3)'),
  25: stage('step 6', 'stage C, step 6 (the small pieces)'),
  26: { says: 'stage D, step 1 and a full scramble', test: async ({ page }) => {      // six photos of a scrambled cube: it is read right, and solved to the end
    const p = await page(), { colours, faces } = await scrambled(p), s = await shown(p, await photosOf(p, faces)); if (!s.start) return [false, `a scrambled cube: ${s.says}`];
    const off = count(colours, (await taken(p)).colours) && 1, e = await toTheEnd(p), is = done(e.colours)['step 6']; return [is && !p.errors.length, `a scrambled cube is ${is ? 'solved' : 'NOT solved'}, the end: "${e.title}"${off ? ' (held another way than it was scrambled)' : ''}`];
  } },
  27: { says: 'a wrong centre square is not noticed', test: async ({ page }) => {      // one square in the middle of a face has another colour: the page must say something, and a good cube opens without a word
    const good = await page(), { colours, tiles, faces } = await facesOf(good, 3), g = await shown(good, await photosOf(good, faces)); if (!g.start || g.says) return [false, `a good cube doesn't open as always: ${g.says}`];
    const id = Object.keys(colours).find(k => /^[FRBL]4[234]/.test(k) && !tiles.join().includes(k)), p = await page(), s = await shown(p, await photosOf(p, (await facesOf(p, 3, { [id]: colours[id] === 'G' ? 'R' : 'G' })).faces)); return [!!s.says && !p.errors.length, s.says ? `the page says: "${s.says.slice(0, 120)}"` : 'no word, and "Yes, start"'];
  } },
  28: { says: 'the line at the top is cut in step 4', test: async ({ page }) => {      // the ready cube with all seven cases, on a phone, from its first to its last screen
    const p = await page(), n = await p.evaluate(async () => (await (await fetch('cubes.json')).json()).findIndex(c => /all seven/.test(c.name))), cut = new Set(); await ready(p, n); await p.click('[data-way=quick]'); let k = 0;
    while (++k < 160) { const [t, is] = await p.evaluate(() => { const w = document.getElementById('where'); return [w.textContent, w.scrollWidth > w.clientWidth + 1]; }); if (is) cut.add(t); if (await p.textContent('#title') === 'Step 5 is done') break; await next(p); }
    return [!cut.size && k < 90 && !p.errors.length, cut.size ? `cut on an iPhone 13: ${[...cut].join(' | ')}` : `whole on all ${k} screens`];
  } },
  30: { says: 'a button straight to the next step', test: async ({ page }) => {      // both ways, while the page speaks: the start of the next step of the guide (not the next case), and in the last one the end
    const told = [];
    for (const way of ['learn', 'quick']) {
      const p = await page('', devices['iPhone 13'], 3); await ready(p, 5); await p.click(`[data-way=${way}]`); await next(p); await next(p);
      const step = () => p.evaluate(() => { const w = document.getElementById('where').cloneNode(true); w.querySelectorAll('button').forEach(b => b.remove()); const m = /Step (\d)([abc]?)/.exec(w.textContent); return m ? +m[1] + (+m[1] === 6 ? { a: .1, b: .2, c: .3 }[m[2]] || .1 : 0) : 2; }), at = async () => (await kept(p)).at;      // in step 2 the line tells the colour or the case
      const tap = () => p.evaluate(() => { const b = [...document.querySelectorAll('#guide button')].find(e => e.id !== 'next' && !/previous|start|back/i.test(e.getAttribute('aria-label') || '') && !e.dataset.way && !e.closest('#lines') && e.getBoundingClientRect().width > 0 && !e.disabled && /next step|skip|\bstep \d/i.test(`${e.getAttribute('aria-label') || ''} ${e.title || ''} ${e.textContent}`)); if (b) b.click(); return !!b; });
      const been = [await step()]; let end = false;
      for (let k = 0; k < 8 && !end && await tap(); k++) {
        await p.waitForTimeout(250); const now = await step(), was = await at(), from = been[been.length - 1];
        if (now <= from) { const e = await toTheEnd(p, null); if (await at() !== was || !done(e.colours)['step 6']) return [false, `${way}: from step ${from} it goes to step ${now}, and that is not the end`]; end = true; break; }
        been.push(now); await p.click('#back'); await p.waitForTimeout(250); const before = await step(); await next(p); if (before >= now || await at() !== was) return [false, `${way}: it goes to the middle of step ${now}, not to its start`];
      }
      if (been.length < 2) return [false, 'no button to the next step']; if (!end || p.errors.length) return [false, `${way}: steps ${been.join(', ')}, then not the end ${p.errors.join(' ')}`]; told.push(`${way}: steps ${been.join(', ')}, the end`);
    }
    // Boaz, 2026-12-25: at the top it is hidden; in the bar, close to Next
    for (const width of [390, 360, 320]) {
      const p = await page('', { ...devices['iPhone 13'], viewport: { width, height: 664 } }); await ready(p, 5); await next(p);
      const l = await p.evaluate(() => { const n = document.getElementById('next').getBoundingClientRect(); return [...document.querySelectorAll('#guide button')].filter(e => e.id !== 'next' && !/previous|start|back/i.test(e.getAttribute('aria-label') || '') && !e.dataset.way && !e.closest('#lines') && e.getBoundingClientRect().width > 0 && /next step|skip|\bstep \d/i.test(`${e.getAttribute('aria-label') || ''} ${e.title || ''} ${e.textContent}`)).map(e => { const r = e.getBoundingClientRect(); return { away: Math.round(Math.hypot(Math.max(0, r.left - n.right, n.left - r.right), Math.max(0, r.top - n.bottom, n.top - r.bottom))), size: Math.round(Math.min(r.width, r.height)), seen: r.left >= 0 && r.right <= innerWidth && r.bottom <= innerHeight }; }); });
      if (l.length !== 1 || l[0].away > 24 || l[0].size < 40 || !l[0].seen) return [false, `it works, but on a screen ${width} wide: ${l.map(b => `${b.away} px from Next, ${b.size} px big${b.seen ? '' : ', not whole on the screen'}`).join(' and ') || 'no button'}`];
    }
    return [true, told.join('; ') + '; close to Next'];
  } },
  31: { says: 'a link to the app at the top of the guide', test: async ({ page }) => {      // on a phone, before the contents, as in the 3x3 guide; and it opens the app
    const p = await page(), app = p.start.split(/[?#]/)[0]; await p.goto(new URL('../../guides/bandaged-5x5/', app).href);
    const l = await p.evaluate(app => { const top = document.getElementById('contents').getBoundingClientRect().top, all = [...document.querySelectorAll('a')].filter(a => a.href.split(/[?#]/)[0] === app && a.getBoundingClientRect().width > 0), y = a => a.getBoundingClientRect().top; return { all: all.map(a => a.textContent), first: all.findIndex(a => y(a) < top) }; }, app);
    if (l.first < 0) return [false, `no link before the contents; further down: ${l.all.map(t => `"${t}"`).join(', ') || 'none'}`];
    await p.evaluate(([app, k]) => [...document.querySelectorAll('a')].filter(a => a.href.split(/[?#]/)[0] === app && a.getBoundingClientRect().width > 0)[k].removeAttribute('target'), [app, l.first]);
    await p.getByText(l.all[l.first], { exact: true }).first().click(); await p.waitForSelector('#choose', { timeout: 15000 }); return [true, `"${l.all[l.first]}" opens the app`];
  } },
  32: { says: 'the cube jumps when the moves come', test: async ({ page }) => {      // through a solve with steps 2 to 5, step by step: the cube keeps its size and place (2 pixels don't count)
    const p = await page(), at = {}; await ready(p, 6); let k = 0;
    while (++k < 330) { const [t, h, title] = await p.evaluate(() => { const r = document.getElementById('cube').getBoundingClientRect(); return [Math.round(r.top + scrollY), Math.round(r.height), document.getElementById('title').textContent]; }); at[`${t} high ${h}`] = at[`${t} high ${h}`] || [t, h, title]; if (title === 'Step 5 is done') break; await next(p); }
    const l = Object.values(at), wide = i => Math.max(...l.map(x => x[i])) - Math.min(...l.map(x => x[i])); return [k > 9 && k < 330 && wide(0) < 3 && wide(1) < 3 && !p.errors.length, `on ${k} screens the cube moves by ${wide(0)} pixels and changes its size by ${wide(1)}; lowest at "${l.sort((a, b) => b[0] - a[0])[0][2]}"`];
  } },
  35: { says: 'fast play sequences', test: async ({ page }) => {      // while a sequence is played, ">>" stands where Next is: a tap plays the rest of it three times as fast, without a word, to its end, also over the steps of one turn each
    const told = [], fast = /fast|forward|>>|»|⏩/i;
    for (const way of ['learn', 'quick']) {
      const p = await page('', devices['iPhone 13'], 1), at = async () => (await kept(p)).at; await ready(p, 5); await p.click(`[data-way=${way}]`);
      const spot = await p.evaluate(() => { const r = document.getElementById('next').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
      const there = () => p.evaluate(([x, y]) => { const b = document.elementFromPoint(x, y)?.closest('button'); return b ? { name: `${b.getAttribute('aria-label') || ''} ${b.title} ${b.textContent}`.trim(), on: !b.disabled } : { name: 'nothing', on: false }; }, spot);
      await p.waitForTimeout(300); const words = await there(); if (words.on && fast.test(words.name)) return [false, `${way}: ">>" is there where nothing is turned`];
      const row = () => p.evaluate(() => (document.getElementById('title').className === 'big' ? document.querySelectorAll('#title span').length : 0)); let n = 0; for (let k = 0; k < 60 && (n = await row()) < 3; k++) await next(p);
      const from = await at(); await p.waitForTimeout(500); const b = await there();      /* it works after a third of a second: who taps Next twice doesn't want it */ if (!b.on || !fast.test(b.name)) return [false, `${way}: while ${n} moves are played, "${b.name}" is there${b.on ? '' : ', off'}`];
      const said = await p.evaluate(() => window.played.length), t0 = Date.now(); await p.mouse.click(...spot); await p.waitForTimeout(100); const quiet = await p.evaluate(() => !window.media || window.media.paused);
      let e = null; while (Date.now() - t0 < 20000 && !((e = await there()).on && !fast.test(e.name))) await p.waitForTimeout(50); const ms = Date.now() - t0, end = way === 'learn' ? from + n - 1 : from, now = await at();
      if (now !== end || !e.on) return [false, `${way}: a tap ends ${Math.abs(now - end)} steps ${now < end ? 'before' : 'after'} the end of the sequence, there is "${e.name}"`];
      if (ms > 450 * n + 600) return [false, `${way}: ${n} moves still take ${ms} ms`]; if (!quiet || await p.evaluate(() => window.played.length) !== said) return [false, `${way}: the voice still speaks`];
      await next(p); await p.waitForTimeout(300); if (await p.evaluate(() => window.played.length) === said) return [false, `${way}: after it the voice stays silent`]; if (p.errors.length) return [false, p.errors.join(' ')]; told.push(`${way}: ${n} moves in ${ms} ms`);
    }
    return [true, told.join('; ') + ', silent, then Next is back'];
  } },
  37: { says: 'a button to the start of the step, then to the previous step', test: async ({ page }) => {      // the mirror of the one to the next step: at the other end of the bar; one press: the start of this step; again within 2 seconds, or at the start: the step before
    const told = [], FIRST = '#bar button:not(#back):not(#pause):not(#next):not(#skip):not(#fast)';
    for (const width of [390, 360, 320]) {
      const p = await page('', { ...devices['iPhone 13'], viewport: { width, height: 664 } }); await ready(p, 5); await next(p);
      const l = await p.evaluate(sel => [...document.querySelectorAll(`${sel}, #back, #pause, #next, #skip`)].map(e => { const r = e.getBoundingClientRect(); return { id: e.matches(sel) ? 'first' : e.id, name: `${e.getAttribute('aria-label') || ''} ${e.title || ''} ${e.textContent}`.trim(), x: r.left, size: Math.round(Math.min(r.width, r.height)), seen: r.left >= 0 && r.right <= innerWidth && r.bottom <= innerHeight, cut: e.scrollWidth > e.clientWidth + 1 }; }).sort((a, b) => a.x - b.x), FIRST);
      const f = l.find(b => b.id === 'first'), order = l.map(b => b.id).join(' '); if (!f) return [false, 'no such button']; if (order !== 'first back pause next skip') return [false, `on a screen ${width} wide the row is: ${order}`];
      if (!/start|previous|beginning/i.test(f.name)) return [false, `its name for a screen reader is "${f.name}"`]; const small = l.filter(b => b.size < 40 || !b.seen || b.cut || !b.name); if (small.length) return [false, `on a screen ${width} wide: ${small.map(b => `${b.id} is ${b.size} px${b.cut ? ', its word is cut' : ''}`).join(', ')}`];
    }
    for (const way of ['learn', 'quick']) {
      const p = await page('', devices['iPhone 13'], 3), at = async () => (await kept(p)).at, tap = () => p.evaluate(sel => { const b = document.querySelector(sel); if (b.disabled || b.getBoundingClientRect().width === 0) return false; b.click(); return true; }, FIRST), says = () => p.evaluate(() => /must look like this now/.test(document.getElementById('lines').textContent));
      await ready(p, 5); await p.click(`[data-way=${way}]`); const starts = [await at()]; if (await tap() && await at() !== 0) return [false, `${way}: at the very start it goes to screen ${await at()}`];
      for (let k = 0; k < 3; k++) { await p.click('#skip'); await p.waitForTimeout(150); starts.push(await at()); }
      await next(p); await next(p); await next(p); const mid = await at(), last = starts[3];
      if (!await tap()) return [false, `${way}: it is off in the middle of a step`]; await p.waitForTimeout(150); if (await at() !== last) return [false, `${way}: from screen ${mid}, in the last step from ${last} on, it goes to ${await at()}`]; if (!await says()) return [false, `${way}: it doesn't say "Your cube must look like this now."`];
      for (const to of [2, 1, 0]) { await tap(); await p.waitForTimeout(150); if (await at() !== starts[to]) return [false, `${way}: pressed again it goes to screen ${await at()}, not to ${starts[to]}, the start of the step before`]; }
      await p.click('#skip'); await p.waitForTimeout(150); await next(p); await next(p); await tap(); await p.waitForTimeout(150); if (await at() !== starts[1]) return [false, `${way}: in step 3 it goes to screen ${await at()}, not to ${starts[1]}`];
      await next(p); await next(p); await p.waitForTimeout(2600); await tap(); await p.waitForTimeout(150); if (await at() !== starts[1]) return [false, `${way}: much later one press goes to screen ${await at()}, not to the start of the step, ${starts[1]}`];
      await p.click('#skip'); await p.waitForTimeout(150); await next(p); await next(p); const other = way === 'learn' ? 'quick' : 'learn', step = () => p.evaluate(() => (/Step (\d)/.exec(document.getElementById('where').textContent) || [])[1] || '2'); await p.click(`[data-way=${other}]`); await p.waitForTimeout(2300);      // the other way in the middle of a step: its start, not an older part (the 3x3 app had that)
      const was = await step(), from = await at(); await tap(); await p.waitForTimeout(150); if (await step() !== was && !(from === await at())) return [false, `${way}, then ${other}: from step ${was} it goes to step ${await step()}`]; await p.click('#back'); await p.waitForTimeout(150); if (await step() === was) return [false, `${way}, then ${other}: not the start of step ${was}`]; await p.click(`[data-way=${way}]`);
      const e = await toTheEnd(p, null); if (!done(e.colours)['step 6'] || p.errors.length) return [false, `${way}: after it the end is wrong ${p.errors.join(' ')}`]; told.push(`${way}: ${mid} to ${last}, then ${starts.slice(0, 3).reverse().join(', ')}`);
    }
    return [true, told.join('; ')];
  } },
  41: { says: 'all ways to start a cube in one row', test: async ({ page }) => {      // take a photo, add photos, choose a cube: one row, one look, on the screen without scrolling, also with photos there; and each still works (after the beginner 3x3 app's test 40)
    const wrong = [], look = (p, desk) => p.evaluate(desk => {
      const l = Object.entries({ ...(desk ? {} : { 'Take a photo': '#shot' }), 'Add photos': '#files', 'Choose a cube': '#choose' }).map(([name, q]) => { let e = document.querySelector(q); if (e && e.matches('input')) e = e.closest('label') || document.querySelector(`label[for="${e.id}"]`); return { name, e, r: e && e.getBoundingClientRect() }; });
      const none = l.filter(x => !x.e || !x.r.width).map(x => x.name); if (none.length) return { bad: `${none.join(', ')}: not there` }; const far = f => { const v = l.map(f); return Math.max(...v) - Math.min(...v); }, style = e => { const c = getComputedStyle(e); return [c.backgroundColor, c.color, c.borderRadius, c.fontSize].join(); };
      const cut = l.filter(x => { const t = document.createRange(); t.selectNodeContents(x.e); return x.e.scrollWidth > x.e.clientWidth + 1 || x.e.scrollHeight > x.e.clientHeight + 1 || [...t.getClientRects()].some(b => b.width > 2 && (b.left < x.r.left - 1 || b.right > x.r.right + 1)); }).map(x => x.name), mine = document.getElementById('mine').getBoundingClientRect(), named = x => (x.e.getAttribute('aria-label') || x.e.querySelector('[aria-label]')?.getAttribute('aria-label') || x.e.title || x.e.textContent).trim();
      const bad = [far(x => x.r.top) > 4 && 'not in one row', far(x => x.r.height) > 3 && 'not equally high', far(x => x.r.width) > 12 && 'not equally wide', new Set(l.map(x => style(x.e))).size > 1 && 'not the same look', l.some(x => x.r.height < 44) && 'too low for a finger', cut.length && `cut: ${cut.join(', ')}`, l.some(x => x.r.bottom + scrollY > innerHeight || x.r.left < 0 || x.r.right > innerWidth) && 'not on the screen without scrolling',
        l.some(x => !named(x)) && 'a button has no name', mine.width && mine.top < l[0].r.bottom - 2 && '"My cubes" is not below the row', desk && l[0].r.width < 100 && 'the row is not filled'].filter(Boolean).join(', '); return { bad, top: Math.round(l[0].r.top + scrollY) }; }, desk);
    await Promise.all([[390, 664], [360, 640], [320, 568], [1200, 800]].flatMap(([w, h]) => [false, true].map(async he => {
      const desk = w > 1000, p = await page('', desk ? { viewport: { width: w, height: h } } : { ...devices['iPhone 13'], viewport: { width: w, height: h } }); if (he) { await p.click('.crumb .lang'); await p.waitForTimeout(300); } const r = await look(p, desk), where = `${w} px${he ? ', Hebrew' : ''}`; if (r.bad) { wrong.push(`${where}: ${r.bad}`); return; }
      if (w === 390 && !he) { await p.setInputFiles('#files', (await photosOf(p, (await facesOf(p, 5)).faces)).slice(0, 5)); await readAll(p, 5); const now = await look(p); if (now.bad || Math.abs(now.top - r.top) > 8) wrong.push(`with five photos: ${now.bad || 'the row has moved'}`); }
      const e = p.errors.filter(x => !/voice\/he\//.test(x)); if (e.length) wrong.push(e[0]);      // no Hebrew voice yet: that is issue 17
    })));
    if (wrong.length) return [false, wrong.sort().slice(0, 3).join('; ')];
    const p = await page('', devices['iPhone 13']); await p.click('#choose'); await p.waitForSelector('#list button'); await p.click('#bankBack'); const opens = async id => !!(await Promise.all([p.waitForEvent('filechooser', { timeout: 5000 }).catch(() => null), p.locator(`label:has(#${id})`).click()]))[0], all = await opens('shot') && await opens('files');
    return [all && !p.errors.length, `one row, one look, on three phones and a computer, in both languages, also with five photos; ${all ? 'each opens its page' : 'a button does not work'}`];
  } },
  44: { says: 'delete a cube in "My cubes" with a trash icon', test: async ({ page, started }) => {      // a trash in the row of every cube, with a name or without; after one question this one is gone and no other, also after a reload; the last one gone: the empty list (after the beginner 3x3 app's test 43)
    const list = async p => { if (await p.locator('#restart').isVisible()) await p.click('#restart'); await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); await p.waitForTimeout(150); }, names = p => p.locator('#mineList .pick b').allTextContents(), none = p => p.locator('#mineNone').isVisible();
    const two = async p => { await ready(p, 5); await list(p); await p.locator('#mineList .link').first().click(); await p.fill('.naming input', 'Mine'); await p.click('.naming .go'); await p.click('#mineBack'); await ready(p, 1); await list(p); };
    const look = p => p.evaluate(() => [...document.querySelectorAll('#mineList > *')].map(row => {
      const say = b => `${b.getAttribute('aria-label') || ''} ${b.title} ${b.textContent}`, b = [...row.querySelectorAll('button')].find(b => !b.matches('.pick') && /delete|remove|למחוק|מחיקה|מחק|להסיר/i.test(say(b))), name = row.querySelector('.pick b').textContent; if (!b) return `"${name}": no trash in its row`;
      const r = b.getBoundingClientRect(), c = row.querySelector('.pick').getBoundingClientRect(), mid = (r.top + r.bottom) / 2, small = Math.min(r.width, r.height); return !b.querySelector('svg') && !b.textContent.includes('🗑') ? `"${name}": no icon` : small < 43.5 ? `"${name}": the trash is only ${Math.round(small)} px` : mid < c.top || mid > c.bottom ? `"${name}": not in the same row` : r.left < 0 || r.right > innerWidth ? `"${name}": not on the screen` : ''; }).filter(Boolean));
    const p = await page('', devices['iPhone 13']); await two(p); if ((await names(p)).length !== 2) return [false, `two cubes, and the list shows ${await names(p)}`]; const wrong = await look(p); if (wrong.length) return [false, wrong.join('; ')];
    await Promise.all([false, true].map(async he => { const q = await page('', { ...devices['iPhone 13'], viewport: { width: 320, height: 568 } }); await two(q); if (he) { await q.click('#mineBack'); await q.click('.crumb .lang'); await q.waitForTimeout(300); await list(q); } wrong.push(...(await look(q)).map(t => `320 px${he ? ', Hebrew' : ''}: ${t}`)); })); if (wrong.length) return [false, wrong.join('; ')];
    const away = async name => { await p.locator('#mineList > *').filter({ hasText: name }).first().evaluate(r => [...r.querySelectorAll('button')].find(b => !b.matches('.pick') && /delete|remove/i.test(`${b.getAttribute('aria-label') || ''} ${b.title} ${b.textContent}`)).click()); await p.waitForTimeout(200);
      const asked = await p.evaluate(() => { const b = [...document.querySelectorAll('#library button, dialog button')].find(b => b.getBoundingClientRect().width && /^(yes|delete it|delete$|remove it)/i.test(b.textContent.trim())); if (b) b.click(); return !!b; }); await p.waitForTimeout(250); return asked; };
    const again = async () => { await p.reload(); await started(p); await p.waitForTimeout(400); await list(p); return names(p); };
    if (!await away('Mine')) return [false, 'it deletes at the first tap, without a question']; let now = await names(p); if (now.length !== 1 || /Mine/.test(now[0])) return [false, `"Mine" deleted, and the list shows: ${now.join(', ') || 'nothing'}`]; now = await again(); if (now.length !== 1 || /Mine/.test(now[0])) return [false, `"Mine" deleted, and after a reload the list shows: ${now.join(', ') || 'nothing'}`];
    await away(now[0]); now = await names(p); if (now.length || !(await none(p))) return [false, `both deleted, and the list shows: ${now.join(', ') || 'no words about the empty list'}`];
    now = await again(); return [!now.length && await none(p) && !p.errors.length, now.length ? `after a reload ${now.join(', ')} is back` : `a trash in the row of each cube, with a name or without, it asks once; then the empty list says so, also after a reload ${p.errors.join(' ')}`];
  } },
  47: { says: 'the buttons can be gone right after an update', test: async ({ page }) => {      // a new page with the old app.css: the address of app.css must change with its content, and each drawn symbol is right without any style
    const p = await page('', devices['iPhone 13']), { href, now } = await p.evaluate(async () => { const e = document.querySelector('link[href^="app.css"]'), b = await (await fetch(e.href, { cache: 'no-cache' })).arrayBuffer(); return { href: e.getAttribute('href'), now: [...new Uint8Array(await crypto.subtle.digest('SHA-1', b))].map(x => x.toString(16).padStart(2, '0')).join('') }; });
    const v = /app\.css\?v=([0-9a-f]{6,40})$/.exec(href); if (!v) return [false, `the page asks for "${href}": an old one can come`]; if (!now.startsWith(v[1])) return [false, `the number in ${href} is old: now it is ${now.slice(0, 8)}`];
    await p.route(/app\.css/, r => r.fulfill({ contentType: 'text/css', body: 'body { color: rgb(1, 2, 3); }  button, label { color: inherit; }' })); await p.goto('about:blank'); await p.goto(p.start); await p.waitForTimeout(700); const bad = await p.evaluate(() => { document.querySelectorAll('section, button').forEach(e => { e.hidden = false; }); return [...document.querySelectorAll('button svg, label svg')].filter(e => { const r = e.getBoundingClientRect(), c = getComputedStyle(e); return r.width < 14 || r.width > 60 || r.height > 60 || ![c.fill, c.stroke].includes('rgb(1, 2, 3)'); }).map(e => e.closest('button, label').id || 'a button'); });
    return [!bad.length, bad.length ? `without the style these symbols are too big or have no colour: ${bad.join(', ')}` : `${href}, and each symbol is right without the style`];
  } },
  48: { says: 'another ready cube deletes the last cube', test: async ({ page, started }) => {      // three ready cubes without a name, also one from a link: all are in My cubes, each goes on where it was; the same one again is no second row
    const p = await page('', devices['iPhone 13']), list = async () => { await p.click('#restart'); await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); await p.waitForTimeout(150); return p.locator('#mineList .pick').count(); }, was = [];
    const begin = async (n, steps) => { await ready(p, n); await p.click('[data-way=learn]'); for (let k = 0; k < steps; k++) await next(p); const k = await kept(p); was.push([JSON.stringify(k.colours), k.at]); return p.url(); };
    await begin(5, 4); let n = await list(); if (n !== 1) return [false, `one ready cube, and the list shows ${n}`]; await p.click('#mineBack'); const link = await begin(1, 6); n = await list(); if (n !== 2) return [false, `two ready cubes one after the other, and the list shows ${n}`];
    await p.evaluate(() => { localStorage.clear(); }); was.length = 0; await p.goto('about:blank'); await p.goto(p.start); await started(p); await begin(5, 4); await p.goto('about:blank'); await p.goto(link); await p.waitForSelector('#guide:not([hidden])'); n = await list(); if (n !== 2) return [false, `a ready cube, then a link with another one, and the list shows ${n}`];
    await p.click('#mineBack'); await begin(8, 2); n = await list(); if (n !== 3) return [false, `three ready cubes, and the list shows ${n}`]; await p.locator('#mineList .pick').nth(2).click(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(150); const k = await kept(p); if (JSON.stringify(k.colours) !== was[0][0] || k.at !== was[0][1]) return [false, `the first cube goes on at screen ${k.at}, not at ${was[0][1]}`];
    await list(); await p.click('#mineBack'); await ready(p, 5); n = await list(); return [n === 3 && !p.errors.length, n === 3 ? 'three ready cubes without a name, one from a link: all there, each where it was, none twice' : `the same cube again, and the list shows ${n}`];
  } },
  52: { says: 'save a cube before it is started', test: async ({ page, started }) => {      // on "Is this your cube?": Save, a name, OK or Cancel, back on the same page, a tick; in My cubes without ever starting; then start: one row, not two
    const p = await page('', devices['iPhone 13'], 1), { colours, faces } = await facesOf(p, 3), shots = await photosOf(p, faces); await shown(p, shots); if (!(await p.locator('#check').isVisible())) return [false, 'the photos lead to another page'];
    const row = p => p.evaluate(() => { const at = document.getElementById('yes').getBoundingClientRect(), l = [...document.querySelectorAll('#check button')].filter(b => b.getBoundingClientRect().width && !b.closest('#palette')), save = l.find(b => /save|שמירה|לשמור|נשמר|שמור/i.test(`${b.getAttribute('aria-label') || ''} ${b.textContent}`)); return { save: !!save, ticked: !!save && (/[✅✓✔]/.test(save.textContent) || /saved|נשמר/i.test(`${save.getAttribute('aria-label') || ''} ${save.textContent}`)), names: l.map(b => (b.getAttribute('aria-label') || b.textContent).trim()),
      bad: l.map(b => { const r = b.getBoundingClientRect(), t = document.createRange(); t.selectNodeContents(b); return Math.abs(r.top - at.top) > 3 ? 'not in one row' : r.height < 43.5 ? 'too low for a finger' : r.left < 0 || r.right > innerWidth || b.scrollWidth > b.clientWidth + 1 || [...t.getClientRects()].some(x => x.width > 2 && (x.left < r.left - 1 || x.right > r.right + 1)) ? `"${b.textContent.trim()}" is cut` : ''; }).filter(Boolean) }; });
    const first = await row(p); if (!first.save) return [false, `no "Save" on "Is this your cube?", only: ${first.names.join(', ')}`]; if (first.names.some(t => /^no\b/i.test(t))) return [false, 'the button back still says "No"']; if (first.bad.length) return [false, first.bad.join(', ')]; if (first.ticked) return [false, 'it has a tick before anything is saved'];
    const save = () => p.evaluate(() => [...document.querySelectorAll('#check button')].find(b => /save/i.test(`${b.getAttribute('aria-label') || ''} ${b.textContent}`)).click()), field = p.locator('input[maxlength]:visible, input[type=text]:visible').first(), press = async re => { await p.evaluate(re => { const f = [...document.querySelectorAll('input')].find(e => e.type === 'text' && e.getBoundingClientRect().width), b = [...(f.closest('form') || f.closest('section')).querySelectorAll('button')].find(b => new RegExp(re, 'i').test(b.textContent.trim())); b.click(); }, re); await p.waitForTimeout(200); }, there = () => p.locator('#yes').isVisible();
    const name = async (text, how) => { await save(); await p.waitForTimeout(200); if (!(await field.isVisible())) return 'Save opens no field for the name'; const had = await field.inputValue(); await field.fill(text); await press(how); return (await there()) ? { had } : `after ${/ok/.test(how) ? 'OK' : 'Cancel'} it is not on "Is this your cube?" any more`; }, OK = '^(ok|save)', NO = '^cancel';
    let r = await name('Nothing', NO); if (typeof r === 'string') return [false, r]; if ((await row(p)).ticked) return [false, 'Cancel gives a tick, but nothing was saved'];
    r = await name('Mine', OK); if (typeof r === 'string') return [false, r]; if (!(await row(p)).ticked) return [false, 'saved, and there is no tick'];
    r = await name('Blue one', OK); if (r.had !== 'Mine') return [false, `pressed again the field shows "${r.had}", not the name "Mine"`]; r = await name('Other', NO); if (typeof r === 'string') return [false, r]; if (!(await row(p)).ticked) return [false, 'Cancel takes the tick away'];
    const list = async () => { await p.goto('about:blank'); await p.goto(p.start); await started(p); await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); await p.waitForTimeout(200); return p.locator('#mineList .pick b').allTextContents(); };
    let l = await list(); if (l.join() !== 'Blue one') return [false, `closed without starting, and "My cubes" shows: ${l.join(', ') || 'nothing'}`]; await p.locator('#mineList .pick').first().click(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(200); if (count((await kept(p)).colours, colours)) return [false, 'the saved cube opens as another cube'];
    await p.goto('about:blank'); await p.goto(p.start); await started(p); await shown(p, shots); if (!(await row(p)).ticked) return [false, 'the same cube photographed again is saved already, and has no tick']; await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); l = await list(); if (l.join() !== 'Blue one') return [false, `saved, then started, and "My cubes" shows: ${l.join(', ')}`];
    const bad = []; await Promise.all([[320, false], [320, true], [390, true]].map(async ([width, he]) => { const q = await page('', { ...devices['iPhone 13'], viewport: { width, height: 568 } }, 1); if (he) { await q.click('.crumb .lang'); await q.waitForTimeout(300); } await shown(q, shots); const x = await row(q); if (!x.save || x.bad.length) bad.push(`${width} px${he ? ', Hebrew' : ''}: ${x.save ? x.bad.join(', ') : 'no Save'}`); })); if (bad.length) return [false, bad.join('; ')];
    return [!p.errors.length, `Save, a name, back on the page with a tick; again: the name changes; Cancel changes nothing; in "My cubes" without starting, one row after it ${p.errors.join(' ')}`];
  } },
  53: { says: 'right photos, but the yellow face is put on turned, and step 6 stops', test: async ({ page }) => {      // the first ready cube, the photo of its yellow face taken four ways round: always the same cube
    const spin = k => (k % 5) * 5 + 4 - Math.floor(k / 5), out = await Promise.all([0, 1, 2, 3].map(async n => {
      const p = await page('', devices['iPhone 13'], 1), { colours, faces } = await facesOf(p, 0); for (let i = 0; i < n; i++) { const o = []; [...faces[0].letters].forEach((x, k) => { o[spin(k)] = x; }); faces[0] = { ...faces[0], letters: o.join('') }; }
      await shown(p, await photosOf(p, faces)); if (!(await p.locator('#yes').isVisible())) return { n, off: 0, errors: ['the page does not go on to "Is this your cube?", but only one cube fits'] }; await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); const off = count((await kept(p)).colours, colours); return { n, off, errors: p.errors }; }));
    const bad = out.filter(x => x.off || x.errors.length); if (bad.length) return [false, bad.map(x => `the photo turned ${x.n * 90} degrees: ${x.off} squares are not as on the cube ${x.errors.join(' ')}`).join('; ')];
    // the whole edge of the yellow face is yellow (steps 3 and 4): the photos fit four cubes. The page asks "Which one is your cube?", the right one is there once, and a tap leads on with it (Boaz, 2026-12-25)
    const wrong = [], asks = await Promise.all([1, 2].map(async n => {
      const p = await page('', devices['iPhone 13'], 1), at = await p.evaluate(async () => (await (await fetch('cubes.json')).json()).findIndex(c => c.name === 'Step 4: all seven cases')), { colours, faces } = await facesOf(p, at); for (let i = 0; i < n; i++) { const o = []; [...faces[0].letters].forEach((x, k) => { o[spin(k)] = x; }); faces[0] = { ...faces[0], letters: o.join('') }; }
      await shown(p, await photosOf(p, faces)); const which = p.locator('#which:not([hidden]) button:has(canvas)'), many = await which.count(); if (!many) { wrong.push(`all four ways fit, the photo turned ${n * 90} degrees, and the page doesn't ask which cube it is`); return 0; }
      if (await p.evaluate(() => [...document.querySelectorAll('#which button')].some(b => b.getBoundingClientRect().width && (b.getBoundingClientRect().right > innerWidth + 1 || b.getBoundingClientRect().height < 40)))) wrong.push('a cube to choose is cut or too small');
      const seen = new Set(); let right = 0;
      for (let k = 0; k < many; k++) { await which.nth(k).click(); await p.waitForSelector('#check:not([hidden])'); await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); const c = (await kept(p)).colours; seen.add(JSON.stringify(Object.entries(c).sort())); right += !count(c, colours); if (k < many - 1) { await p.goto('about:blank'); await p.goto(p.start); await p.waitForFunction(() => !document.getElementById('photos').hidden); await shown(p, await photosOf(p, faces)); } }
      if (right !== 1) wrong.push(`the photo turned ${n * 90} degrees: the right cube is there ${right} times among ${many}`); if (seen.size !== 4 || many !== 4) wrong.push(`${many} pictures, ${seen.size} different cubes, and four fit`); if (p.errors.length) wrong.push(p.errors.join(' ')); return many; }));
    return [!wrong.length, wrong.length ? [...new Set(wrong)].join('; ') : `four ways round, always the right cube; where all four fit, the page asks, and the right one is one of ${asks[0]}`];
  } },
  49: { says: '"Advanced" in the middle of step 5 or 6 shows another cube', test: ({ page }) => ways(page, (cube, had) => had.includes(cube), 'a cube that the reader never had', [[19, 2], [19, 3], [19, 5]], /corner places/) },
  56: { says: '"Advanced" or "Step by step" in the middle of a case goes back to an older cube', test: ({ page }) => ways(page, (cube, had) => cube === had.at(-1), 'not the cube in the hand') },
  59: { says: 'when the photos fit more than one cube, ask for the yellow and blue layout', test: s => TESTS[53].test(s) },      // four at the most here, so all of them at once: the second half of 53
};
/** The other way, tapped again and again on the way through two ready cubes (steps 5 and 6): is the cube on the page then right? */
async function ways(page, right, what, cubes = [[19, 3], [20, 4]], from = null) {      // from: the first tap is there; the white cross before it has other turns in the two ways
  const got = await Promise.all(cubes.map(async ([n, every]) => {
    const p = await page('', devices['iPhone 13'], 1); await ready(p, n); const cube = async () => (await kept(p)).look.slice(-150), had = [await cube()], bad = []; let taps = 0, way = 'quick'; for (let k = 0; from && k < 200 && !from.test(await p.textContent('#where')); k++) { await next(p); had.push(await cube()); }
    for (let k = 1; k < (from ? 30 : 90) && !/is done/.test(await p.textContent('#title')); k++) {
      await next(p); const c = await cube(); if (c !== had.at(-1)) had.push(c); if (k % every) continue;
      const at = await p.textContent('#where'), title = await p.textContent('#title'); await p.click(`[data-way=${way}]`); await p.waitForTimeout(50); way = way === 'quick' ? 'learn' : 'quick'; taps++; const now = await cube(); let ok = right(now, had); if (!ok && await p.locator('#back').isEnabled()) { await p.click('#back'); await p.waitForTimeout(50); ok = right(await cube(), had); await next(p); }      // the first screen may turn a layer already: then the cube before it
      if (!ok) bad.push(`${at.trim()}, after "${title.trim()}"`); if (had.includes(now)) had.length = had.lastIndexOf(now) + 1; else had.push(now);
    }
    return { taps, bad, errors: p.errors }; }));
  const taps = got.reduce((s, g) => s + g.taps, 0), bad = got.flatMap(g => g.bad), errors = got.flatMap(g => g.errors); return [!bad.length && !errors.length && taps > 10, `${taps} changes of the way, after ${bad.length} of them ${what}${bad.length ? `, the first: ${bad[0]}` : ''} ${errors.join(' ')}`];
}

(async () => {
  const site = await open(address), result = {}, mine = Object.entries(TESTS).filter(([n]) => !only.length || only.includes(n)); let bad = 0; const page = async (...a) => { const p = await site.page(...a); p.start = site.url; return p; };
  const todo = [...mine]; await Promise.all([0, 1, 2, 3].map(async () => { for (let x; (x = todo.shift());) { const [n, t] = x; try { result[n] = await t.test({ page, started: site.started }); } catch (e) { bad++; result[n] = [false, 'THE TEST ITSELF FAILED: ' + e.message.split('\n')[0]]; } } }));
  await site.close(); console.log(site.url);
  for (const [n, [is, what]] of Object.entries(result)) console.log(`${is ? 'FIXED' : 'OPEN '}  ${n}. ${TESTS[n].says}: ${what}`);
  if (github) {
    const all = api(`issues?state=all&creator=${BOAZ}&per_page=100`).filter(i => !i.pull_request), has = (i, l) => i.labels.some(x => x.name === l), wrong = t => { bad++; console.log(t); };
    for (const { number: n, title, state, labels, comments, ...i } of all.filter(i => has(i, TOPIC) || i.title.startsWith(TOPIC + ':'))) {
      const t = TESTS[n], done = state === 'closed' || labels.some(l => l.name === LIVE), said = comments ? api(`issues/${n}/comments?per_page=100`).filter(c => c.user.login === BOAZ).pop() : null;
      if (!labels.some(l => l.name === TOPIC) || !title.startsWith(TOPIC + ':')) console.log(`NO TOPIC  #${n} ${title}: the title starts with "${TOPIC}:", and the label has the same name`);
      if (said && state === 'open' && !/Generated by \[Claude Code\]/.test(said.body)) console.log(`READ  #${n}: Boaz wrote last: ${said.body.replace(/\s+/g, ' ').slice(0, 200)}`);
      if (!t) { if (i.state_reason !== 'not_planned') wrong(`NO TEST  #${n} ${title}`); continue; } if (!result[n]) continue;
      if (title !== `${TOPIC}: ${t.says}`) wrong(`CHANGED  #${n} ${title}: does its test still fit?`);
      if (done && !result[n][0] && i.state_reason !== 'not_planned') wrong(`NOT TRUE  #${n} is ${state === 'closed' ? 'closed' : `"${LIVE}"`}, and it isn't fixed`);
      if (!done && result[n][0]) console.log(`TO MARK  #${n}: fixed; give it the label "${LIVE}"${address ? '' : ' when it is on the site'}`);
    }
    for (const n of Object.keys(TESTS)) if (!all.some(i => i.number === +n)) wrong(`GONE  #${n} is not on GitHub`);
  }
  process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
