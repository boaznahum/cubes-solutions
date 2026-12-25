// Boaz's comments on the app are GitHub issues with the label "bandaged app": is each one fixed?   NODE_PATH=$(npm root -g) node test/comments.cjs [live] [issues] [ONLY NUMBERS ...]
// One test for each issue, by its number, in TESTS. It looks at what the app does, not at how it is built. It says FIXED or OPEN; that an issue is open is not an error.
// ROOT=DIR: another copy of the repository, to see that a test says FIXED when the change is made.   (from the beginner 3x3 app)
// issues: also compares with GitHub (gh api): an issue that has no test yet, or whose title was changed; one that is closed or "live: please check" and isn't fixed (exit 1
// for each of these); one that is fixed and has no label yet; and what Boaz wrote last, to be read. Only his issues count: the repository is public.
const { execFileSync } = require('child_process'), { devices } = require('playwright'), { open, ready, next, kept, facesOf, photosOf, shown, readAll, taken, root } = require('./site.cjs');
const args = process.argv.slice(2), github = args.includes('issues'), only = args.filter(a => /^\d+$/.test(a)), address = args.find(a => a !== 'issues' && !only.includes(a));
const REPO = 'repos/boaznahum/cubes-solutions', BOAZ = 'boaznahum', TOPIC = 'bandaged app', LIVE = 'live: please check', api = q => JSON.parse(execFileSync('gh', ['api', `${REPO}/${q}`], { encoding: 'utf8', maxBuffer: 1e8 }));
const count = (a, b) => Object.keys(a).filter(k => a[k] !== b[k]).length, sorted = l => [...l].sort().join();
/** Two squares of the cube change colours, as stickers do. */
const swapped = (c, pairs) => Object.fromEntries(pairs.flatMap(([a, b]) => [[a, c[b]], [b, c[a]]]));
/** The button for the voice, the highest one: {top, size, name}; click: tap it. */
const speaker = (p, click) => p.evaluate(click => { const l = [...document.querySelectorAll('#guide button, #guide a, header button, .crumb button')].map(e => ({ e, r: e.getBoundingClientRect(), name: `${e.getAttribute('aria-label') || ''} ${e.title || ''} ${e.textContent}`.trim() })).filter(x => /voice|sound|mute/i.test(x.name) && x.r.width > 0).sort((a, b) => a.r.top - b.r.top)[0]; if (!l) return null; if (click) l.e.click(); return { top: Math.round(l.r.top + scrollY), size: Math.round(Math.min(l.r.width, l.r.height)), name: l.name }; }, click);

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
  17: { says: 'Hebrew, voice and subtitles', test: async ({ page, started }) => {      // opened once with ?he: a button on the first screen and while solving, the same step in the other language, with a recorded voice; the phone remembers it
    const p = await page('?he', undefined, 1), button = () => p.getByRole('button', { name: /^(עברית|English)$/ }).locator('visible=true').first(), hebrew = () => p.evaluate(() => /[א-ת]/.test(document.getElementById('subtitle').textContent)); if (!(await button().isVisible().catch(() => false))) return [false, 'no language button, also with ?he'];
    await p.goto('about:blank'); await p.goto(p.start); await started(p); const remembered = await button().isVisible().catch(() => false);
    await ready(p, 3); for (let k = 0; k < 4; k++) await next(p); if (!(await button().isVisible().catch(() => false))) return [false, 'no language button while solving'];
    if (await hebrew()) { await button().click(); await p.waitForTimeout(500); } const step = (await kept(p)).at; await button().click(); await p.waitForTimeout(600); const there = await hebrew(), rtl = await p.evaluate(() => getComputedStyle(document.getElementById('subtitle')).direction) === 'rtl', same = (await kept(p)).at === step;
    const before = await p.evaluate(() => window.played.length); await p.click('#pause'); await p.waitForTimeout(900); const voice = await p.evaluate(() => window.played.length) > before || await p.evaluate(() => window.played.some(s => /\/he\//.test(s))); await button().click(); await p.waitForTimeout(500); const back = !(await hebrew()) && (await kept(p)).at === step;
    const all = { 'the subtitles are Hebrew': there, 'right to left': rtl, 'the same step': same, 'a recorded voice': voice, 'and back': back, 'the phone remembers ?he': remembered, 'no error': !p.errors.length }; return [Object.values(all).every(Boolean), Object.entries(all).map(([k, v]) => `${k}: ${v ? 'yes' : 'NO'}`).join(', ') + ' ' + p.errors.join(' ')];
  } },
  18: { says: 'one QA command for everything', test: async () => {      // it is on main, so that every session has it. (Has every issue a test? "NO TEST" below says it)
    const there = f => { try { execFileSync('git', ['-C', root, 'cat-file', '-e', `origin/main:apps/bandaged-5x5-step2/test/${f}`], { stdio: 'ignore' }); return true; } catch { return false; } }, no = ['qa.py', 'comments.cjs'].filter(f => !there(f)); return [!no.length, no.length ? `not on main yet: ${no.join(', ')}` : 'test/qa.py is on main'];
  } },
  19: { says: 'photos in very uneven light', test: async ({ page }) => {      // each photo in another strong light, three mixes, two cubes: every square is read right. (His real photos: test/light.mjs, by qa.py --photos)
    const L = [[1, 1, 1], [1.05, .95, .75], [1.1, .85, .5], [1.15, .75, .33], [.8, .95, 1.2], [.85, 1.1, .85], [.4, .4, .4], [.45, .34, .2], [1.5, 1.5, 1.5]], told = [];
    await Promise.all([3, 6].map(async n => { for (const mix of [1, 2, 3]) { const p = await page(), { colours, faces } = await facesOf(p, n), s = await shown(p, await photosOf(p, faces, faces.map((_, i) => L[(i * mix + mix + (i > 2)) % L.length]))); told.push(s.start ? count(colours, (await taken(p)).colours) : 99); await p.context().close(); } }));
    return [told.every(x => !x), `squares read wrong in ${told.length} sets of made-up photos: ${told.map(x => (x === 99 ? 'asks for new photos' : x)).join(', ')}`];
  } },
  20: { says: 'My cubes, with names', test: async ({ page }) => {      // Boaz hasn't said yes to it yet
    const p = await page(), b = p.getByRole('button', { name: /my cubes/i }).first(); if (!(await b.isVisible().catch(() => false))) return [false, 'no button "My cubes" (nobody builds it until Boaz says yes)'];
    await b.click(); await p.waitForTimeout(400); const empty = /no cubes?|empty|nothing|yet/i.test(await p.locator('main').innerText()); return [empty && !p.errors.length, empty ? 'opens, and says that there are no cubes yet' : 'opens, and nothing tells that there are no cubes yet'];
  } },
};

(async () => {
  const site = await open(address), result = {}, mine = Object.entries(TESTS).filter(([n]) => !only.length || only.includes(n)); let bad = 0; const page = async (...a) => { const p = await site.page(...a); p.start = site.url; return p; };
  await Promise.all([0, 1, 2].map(async lane => { for (const [n, t] of mine.filter((_, i) => i % 3 === lane)) try { result[n] = await t.test({ page, started: site.started }); } catch (e) { bad++; result[n] = [false, 'THE TEST ITSELF FAILED: ' + e.message.split('\n')[0]]; } }));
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
