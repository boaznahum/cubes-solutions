// The group in the corner under the cube, in the real guiding of an app: the speed, also with the voice (#212), and "Auto", the play mode (#211): on, the guiding goes on without Next to the solved cube. Each state with its buttons, each button in Auto, what ends it and what only holds it, the break, small and sideways screens, Hebrew. The design: ../../PLAY-MODE.md
//   NODE_PATH=$(npm root -g) [ONLY='the end'] node apps/shared/test/_auto.cjs APP [OUTDIR or -] [address or live]      OUTDIR: for pictures. ONLY: the jobs with these words (a pattern). It takes about 6 minutes, so the qa.py of an app runs it in four parts.
const path = require('path'), fs = require('fs'), { devices } = require('playwright'), [app, dir, address] = process.argv.slice(2), out = dir && dir !== '-' ? dir : '';
// What is other in an app. keep: the name of its kept cube; cubes: the ready cubes for a short look, the way to the end, a second one; one: a move that takes the time PACE.turn; size: how wide the cube is on each width of the screen, as before Auto
const APPS = {
  '2x2': { keep: '2x2', cubes: [5, 6], one: m => !/[2xyz]/.test(m), size: { 320: 229, 360: 294, 390: 317, 667: 274, 844: 332, 1200: 450 } },
  'beginner-3x3': { keep: 'beginner-3x3', cubes: [5, 6], one: m => !/[2xyz]/.test(m), size: { 320: 223, 360: 294, 390: 317, 667: 274, 844: 332, 1200: 450 } },
  'bandaged-5x5-step2': { keep: 'bandaged-step2', cubes: [16, 18], ways: ['learn', 'quick'], one: m => !/[2xyz]/.test(m), size: { 320: 220, 360: 251, 390: 275, 667: 271, 844: 329, 1200: 408 } },
  skewb: { keep: 'skewb', cubes: [5, 6], one: m => !/[2xyz]/.test(m), size: { 320: 233, 360: 299, 390: 317, 667: 274, 844: 332, 1200: 450 } },
}, A = { ways: ['beginner', 'advanced'], ...APPS[app] }; if (!A.keep) { console.error(`APP is missing: ${Object.keys(APPS).join(', ')}`); process.exit(2); }
const { open, ready } = require(`../../${app}/test/site.cjs`);
(async () => {
  if (out) fs.mkdirSync(out, { recursive: true });
  const site = await open(address); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; }, phone = { ...devices['iPhone 13'], deviceScaleFactor: 1 };
  const wav = Buffer.concat([Buffer.from('524946460000000057415645666d74201000000001000100401f0000803e0000020010006461746100000000', 'hex'), Buffer.alloc(8000)]); wav.writeUInt32LE(wav.length - 8, 4); wav.writeUInt32LE(wav.length - 44, 40);      // each sentence takes half a second
  /** A page with a cube. voice: on or off. times: the app's times, changed for this page (a test needn't wait for every sentence). blind: nothing is drawn, so that a slow machine is no slow app. */
  const start = async ({ voice = false, times = {}, look = phone, way, he, cube = A.cubes[0], blind = false } = {}) => {
    const c = await site.page('', look), p = c; await p.route('**/voice/**/*.m4a', r => r.fulfill({ contentType: 'audio/wav', body: wav }));
    await p.evaluate(async ([times, blind, keep]) => {
      const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { PACE } = await load('pace.js'), { Drawing: { prototype: D } } = await load('draw.js'); Object.assign(PACE, times); if (blind) D.show = function (...a) { this.last = a; };
      window.turns = []; const play = D.play; D.play = async function (...a) { const is = await play.apply(this, a); if (is) window.turns.push(performance.now()); return is; };
      window.locks = 0; Object.defineProperty(navigator, 'wakeLock', { configurable: true, value: { request: async () => { window.locks++; return { released: false, release() { if (!this.released) { this.released = true; window.locks--; } return Promise.resolve(); } }; } } });
      window.pages = []; let was = -1; setInterval(() => { const k = JSON.parse(localStorage.getItem(keep) || 'null'); if (k && !document.getElementById('guide').hidden && k.at !== was) { was = k.at; window.pages.push([was, performance.now()]); } }, 10);
    }, [times, blind, A.keep]);
    if (he) { await p.click('.crumb #lang, .crumb .lang'); await p.waitForTimeout(200); } await ready(p, cube); if (way) await p.click(`[data-way=${way}]`); if (!voice) await p.click('#sound'); return p;
  };
  const SHORT = { sentence: 500, letter: 0, shortest: 500, beforeMoves: 300 }, QUICK = { sentence: 60, letter: 0, shortest: 60, beforeMoves: 60, nextPage: 60, turn: 60, halfTurn: 60, afterTurn: 20, firstWords: 20, outline: 40, outlineNamed: 40, arrow: 40, roll: 30, flash: 60 };
  const see = p => p.evaluate(keep => { const $ = id => document.getElementById(id); return { at: JSON.parse(localStorage.getItem(keep)).at, auto: $('auto').getAttribute('aria-pressed') === 'true', off: ['first', 'back', 'pause', 'next', 'fast', 'skip', 'auto'].filter(b => $(b).disabled).join(' '), pause: $('pause').getAttribute('aria-label') || $('pause').textContent.trim(), next: $('next').classList.contains('unasked') ? 'outline' : 'filled', blinks: $('next').classList.contains('calls'), fast: $('fast').className === 'on', text: $('subtitle').textContent, part: ($('part') || $('lines')).textContent, where: $('where').textContent, locks: window.locks }; }, A.keep);
  const speed = async (p, to) => { for (let k = 0; k < 3 && await p.getAttribute('#speed', 'data-now') !== to; k++) await p.click('#speed'); };
  const on = p => p.click('#auto'), at = async p => (await see(p)).at, page = (p, n, timeout = 40000) => p.waitForFunction(([n, keep]) => JSON.parse(localStorage.getItem(keep)).at >= n, [n, A.keep], { polling: 20, timeout }).then(() => true, () => false);
  const waits = p => p.waitForFunction(() => (document.getElementById('pause').getAttribute('aria-label') || document.getElementById('pause').textContent.trim()) === 'Repeat' && document.getElementById('next').classList.contains('calls')      /* not a page that goes on by itself: without the voice Next is on there too */, null, { polling: 20, timeout: 60000 });
  /** To the break of a page that waits without Auto and has a turn: the turn is over, the app rests. */
  const toBreak = async p => { for (let k = 0; k < 40; k++) { const n = await at(p), turned = await p.evaluate(() => window.turns.length); await page(p, n + 1); if (await p.evaluate(t => window.turns.length > t, turned)) break; } const from = await p.evaluate(() => window.turns.length); await p.waitForFunction(n => window.turns.length > n, from, { polling: 10, timeout: 60000 }); await p.waitForTimeout(120); };
  const jobs = [];
  const job = (name, f) => new RegExp(process.env.ONLY || '').test(name) && jobs.push(async () => { try { await f((is, what) => ok(is, `${name}: ${what}`)); } catch (e) { ok(false, `${name}: ${e.message.split('\n')[0]}`); } });

  // the states, and the buttons in each of them
  for (const voice of [true, false]) job(`the states, voice ${voice ? 'on' : 'off'}`, async ok => {
    const p = await start({ voice, times: { ...SHORT, sentence: 1000, autoBreak: 2500, autoTurn: 0 } }), is = async (name, want) => { const s = await see(p), wrong = Object.entries(want).filter(([k, v]) => s[k] !== v).map(([k, v]) => `${k} is "${s[k]}", not "${v}"`); ok(!wrong.length, `${name}${wrong.length ? ': ' + wrong.join(', ') : ''}`); if (out) await p.screenshot({ path: path.join(out, `state-${voice ? 'voice' : 'silent'}-${name.replace(/\W+/g, '-')}.png`) }); };
    await p.click('#next', { force: true }).catch(() => {}); await p.waitForTimeout(400);
    if (voice) { await waits(p); await p.click('#next'); await p.waitForTimeout(300); }
    await is('regular, it talks', { auto: false, off: voice ? 'next' : '', pause: 'Pause', next: 'filled', locks: 0 });
    await p.click('#pause'); await is('regular, on Pause', { auto: false, off: '', pause: 'Go on', next: 'filled' }); await p.click('#pause');
    await waits(p); await is('regular, it waits', { auto: false, off: '', pause: 'Repeat', next: 'filled', blinks: true }); const n = await at(p); await p.waitForTimeout(3200); ok(await at(p) === n, 'regular: it waits for Next, as before');
    await on(p); ok(await page(p, n + 1, 1000), 'turned on while the page waits: the next page at once'); await p.waitForTimeout(250); await is('Auto, it talks', { auto: true, off: '', pause: 'Pause', next: 'outline', blinks: false, locks: 1 });
    await p.click('#pause'); await p.waitForTimeout(100); await is('Auto, on Pause', { auto: true, off: '', pause: 'Go on', next: 'outline', blinks: false, locks: 0 }); const held = await at(p); await p.waitForTimeout(2500); ok(await at(p) === held, 'Pause holds it'); await p.click('#pause'); await p.waitForTimeout(100); ok((await see(p)).locks === 1, '"Go on": the screen stays on again');
    await toBreak(p); await is('Auto, the break', { auto: true, off: '', pause: 'Pause', next: 'outline', blinks: false, locks: 1 });
    const b = await at(p); await p.click('#pause'); await p.waitForTimeout(3200); ok(await at(p) === b && (await see(p)).pause === 'Go on', 'Pause holds the break too'); await p.click('#pause'); ok(await page(p, b + 1, 6000), 'and "Go on" goes on');
    ok(!p.errors.length, `no errors ${p.errors}`);
  });
  // on and off at other moments
  job('on and off', async ok => {
    const p = await start({ times: { ...SHORT, autoBreak: 5000, autoTurn: 0 } }); await p.click('#pause'); await on(p); await p.waitForTimeout(100); let s = await see(p); ok(s.auto && s.pause === 'Pause' && s.at === 0, 'turned on while it is paused: it goes on, the same page');
    await toBreak(p); const n = await at(p); await on(p); await p.waitForTimeout(400); s = await see(p); ok(!s.auto && s.at === n && s.pause === 'Repeat' && s.blinks && !s.locks, 'turned off in the break: it waits for Next, at once');
    await p.click('#next'); await p.waitForTimeout(200); await on(p); await p.waitForTimeout(200); await on(p); const m = await at(p); await waits(p); await p.waitForTimeout(1500); ok(await at(p) >= m && (await see(p)).pause === 'Repeat', 'turned off in the middle: the page plays to its end, then it waits');
    ok(!p.errors.length, `no errors ${p.errors}`);
  });
  // the break: 1.5 s and one more for each turn, at the reader's speed
  for (const [pace, rate, voice] of [['slow', .6, false], ['normal', 1, true], ['fast', 1.7, false], ['fast', 1.7, true]]) job(`the break, ${pace}, voice ${voice ? 'on' : 'off'}`, async ok => {
    const p = await start({ voice, blind: true, times: { sentence: 60, letter: 0, shortest: 60, beforeMoves: 60, outline: 60, outlineNamed: 60, firstWords: 20 } }); await speed(p, pace); await on(p); await toBreak(p); const n = await at(p); await p.waitForFunction(n => window.pages.some(([i]) => i > n), n, { polling: 20, timeout: 40000 });
    const { ms, turns } = await p.evaluate(n => { const k = window.pages.findIndex(([i]) => i === n), from = window.pages[k][1], to = window.pages[k + 1][1], l = window.turns.filter(t => t > from && t < to); return { ms: to - l[l.length - 1], turns: l.length }; }, n), want = Math.min(6000, 1500 + 1000 * turns) / rate;
    ok(ms > want * .9 && ms < want * 1.35 + 300, `page ${n}, ${turns} turn${turns > 1 ? 's' : ''}: ${(ms / 1000).toFixed(1)} s, ${(want / 1000).toFixed(1)} s are right`); ok((await see(p)).auto, 'the speed doesn\'t end Auto');
  });
  // the speed: one button, there with the voice and without it, each tap the next one; the voice, the turns and the pauses follow, also in the middle of a sentence
  for (const he of [false, true]) job(`the speed${he ? ', Hebrew' : ''}`, async ok => {
    const p = await start({ voice: true, he }), b = () => p.evaluate(() => { const e = document.getElementById('speed'), g = document.getElementById('pace'); return [e.dataset.now, e.textContent, e.getAttribute('aria-label'), e.checkVisibility(), !e.disabled, g.getAttribute('aria-label')].join('|'); });
    const want = now => { const w = he ? { slow: 'לאט', normal: 'רגיל', fast: 'מהר' }[now] : { slow: 'Slow', normal: 'Normal', fast: 'Fast' }[now]; return [now, w, `${he ? 'מהירות' : 'Speed'}: ${w}`, true, true, he ? 'ניגון' : 'Playing'].join('|'); };
    ok(await b() === want('normal'), `with the voice it is there: ${await b()}`); for (const now of ['fast', 'slow', 'normal']) { await p.click('#speed'); ok(await b() === want(now), `a tap: ${now}`); }
    await p.click('#sound'); ok(await b() === want('normal'), 'and without the voice'); await p.click('#speed'); await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(500); ok(await b() === want('fast'), 'kept for the next visit'); await p.click('#sound'); await p.waitForTimeout(200); ok(await b() === want('fast'), 'the same with the voice'); ok(!p.errors.length, `no errors ${p.errors}`);
  });
  for (const [now, spoken, rate] of [['slow', .75, .6], ['normal', 1, 1], ['fast', 1.25, 1.7]]) job(`the voice, ${now}`, async ok => {
    const p = await start({ voice: true, times: { autoBreak: 300, autoTurn: 0, outline: 200, beforeMoves: 100 } })      /* only what isn't measured here is shorter: in some apps the first turns come late */; await p.evaluate(async () => { const { Drawing: { prototype: D } } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), load = HTMLMediaElement.prototype.play, play = D.play; window.said = []; window.took = [];
      HTMLMediaElement.prototype.play = function () { window.media = this; const src = this.src; this.addEventListener('playing', () => window.said.push([src, this.playbackRate, this.preservesPitch]), { once: true }); return load.call(this); };
      D.play = async function (c, m, ...a) { const t = performance.now(), is = await play.call(this, c, m, ...a); if (is) window.took.push([m[0], performance.now() - t]); return is; }; });
    await speed(p, now); await on(p); const all = () => p.evaluate(async () => { const { PACE } = await import(new URL('src/pace.js', location.href.split(/[?#]/)[0]).href); return { said: window.said, took: window.took, turn: PACE.turn + PACE.afterTurn }; }), begun = performance.now(); let a = await all(); while (!(a.took.filter(([m]) => A.one(m)).length >= 2 && a.said.length >= 3) && performance.now() - begun < 90000) { await p.waitForTimeout(200); a = await all(); } const { said, turn } = a, took = a.took.filter(([m]) => A.one(m)).map(([, ms]) => ms), rates = [...new Set(said.slice(1).map(s => s[1]))], ms = Math.min(...took), right = turn / rate;
    ok(rates.join() === String(spoken) && said.every(s => s[2]), `every clip ${spoken} times as fast, the pitch stays: ${rates}`); ok(ms > right * .85 && ms < right * 1.2 + 150, `a turn takes ${Math.round(ms)} ms, ${Math.round(right)} are right`);
    await p.waitForFunction(() => window.media && !window.media.paused && !window.media.ended, null, { polling: 5, timeout: 60000 }); const mid = await p.evaluate(() => { const was = window.media.src; document.getElementById('speed').click(); return [was === window.media.src && !window.media.paused, window.media.playbackRate]; }); ok(mid[0] && mid[1] !== spoken, `changed in the middle of a sentence: the same clip goes on, ${mid[1]} times as fast`);
    await p.click('#pause'); await p.waitForTimeout(150); const k = await at(p); await p.click('#speed'); await p.waitForTimeout(1200); ok(await at(p) === k && (await see(p)).pause === 'Go on', 'changed on Pause: it stays on Pause'); await p.click('#pause'); await p.waitForTimeout(150); ok((await see(p)).pause === 'Pause', 'and "Go on" goes on'); await p.click('#next'); ok(await page(p, k + 1, 9000), 'Next works after a change');
    ok(!p.errors.length, `no errors ${p.errors}`);
  });
  // each button, and it stays on
  for (const voice of [true, false]) job(`the buttons in Auto, voice ${voice ? 'on' : 'off'}`, async ok => {
    const p = await start({ voice, times: { ...SHORT, autoBreak: 1500, autoTurn: 0 } }), still = async what => { const s = await see(p); ok(s.auto && s.pause === 'Pause', what); }; await on(p); await page(p, 3);
    let n = await at(p); await p.waitForTimeout(200); const before = await p.evaluate(() => window.turns.length); await p.click('#next'); ok(await page(p, n + 1, 8000), 'Next while it talks: the next page'); await still(`Next: Auto stays on, ${await p.evaluate(b => window.turns.length - b, before)} turns were shown`);
    n = await at(p); await p.click('#back'); await p.waitForTimeout(80); ok(await at(p) === n - 1, 'Back: one page back'); await still('Back: Auto stays on'); ok(await page(p, n + 1), 'and it plays on from there');
    await toBreak(p); n = await at(p); await p.click('#next'); ok(await page(p, n + 1, 700), 'Next in the break: the next page at once'); await still('and Auto stays on');
    await toBreak(p); n = await at(p); await p.click('#fast'); await p.waitForTimeout(300); ok(await at(p) > n, '>> in the break: it goes on'); await still('>>: Auto stays on'); await p.waitForFunction(() => document.getElementById('fast').className !== 'on', null, { timeout: 40000 }); n = await at(p); ok(await page(p, n + 1), 'after >> it plays on, at the normal speed'); await still('and Auto is on');
    await p.click('#fast'); await p.waitForTimeout(100); await p.waitForFunction(() => document.getElementById('fast').className !== 'on', null, { timeout: 40000 }); await still('>> while it talks: Auto stays on');
    const step = s => +/\d+/.exec(s.where)[0], where = step(await see(p)); await p.click('#skip'); await p.waitForTimeout(150); let s = await see(p); n = s.at; ok(step(s) > where && /must look like this now/.test(s.part) && !s.text, `to the next step: "${s.part}"`); await p.waitForTimeout(2000); s = await see(p); ok(s.at === n && !s.text, 'it stays quiet for a look at the cube'); await p.waitForTimeout(2200); s = await see(p); ok(s.auto && (s.text || s.at > n), 'after 3 seconds it plays on');
    await p.click('#first'); await p.waitForTimeout(150); await still('to the start of the step: Auto stays on');
    for (const id of ['lang2', 'lang2', 'sound', 'sound']) { await p.click('#' + id); await p.waitForTimeout(200); ok((await see(p)).auto, `${id === 'sound' ? 'the voice' : 'the language'}: Auto stays on`); }
    await p.click(`[data-way=${A.ways[1]}]`); await p.waitForTimeout(200); ok((await see(p)).auto, 'Advanced: Auto stays on'); n = await at(p); ok(await page(p, n + 1), 'and it plays on');
    // the menu and the locked phone only hold it
    n = await at(p); await p.click('#menuBtn'); await p.waitForTimeout(300); ok((await see(p)).locks === 0, 'the menu holds it'); await p.keyboard.press('Escape'); await p.waitForTimeout(400); await still('the menu is closed: it goes on by itself');
    const hide = is => p.evaluate(is => { Object.defineProperty(document, 'hidden', { configurable: true, value: is }); Object.defineProperty(document, 'visibilityState', { configurable: true, value: is ? 'hidden' : 'visible' }); document.dispatchEvent(new Event('visibilitychange')); }, is);
    await hide(true); await p.waitForTimeout(100); n = await at(p); await p.waitForTimeout(2500); s = await see(p); ok(s.at === n && s.pause === 'Go on' && s.auto && !s.locks, 'the phone is locked: it is on Pause'); await hide(false); await p.waitForTimeout(1500); s = await see(p); ok(s.pause === 'Go on' && s.at === n, 'the phone is open again: it waits for "Go on"'); await p.click('#pause'); ok(await page(p, n + 1), '"Go on": it plays on');
    ok(!p.errors.length, `no errors ${p.errors}`);
  });
  job('the phone is locked, without Auto', async ok => { const p = await start(); await p.waitForTimeout(300); await p.evaluate(() => { Object.defineProperty(document, 'hidden', { configurable: true, value: true }); document.dispatchEvent(new Event('visibilitychange')); }); await p.waitForTimeout(200); ok((await see(p)).pause === 'Pause', 'nothing changes, as before'); });
  // what ends it
  job('what ends it', async ok => {
    const p = await start({ times: QUICK }); const begun = async () => { if (!(await see(p)).auto) await on(p); await p.waitForTimeout(500); if (!(await see(p)).auto) throw new Error('Auto does not start'); }, ended = async what => { await p.waitForTimeout(300); const s = await see(p); ok(!s.auto && !s.locks, what); };
    await begun(); await p.click('#lostBtn'); await ended('"I\'m lost"'); await p.click('#lostYes'); await ended('and after it'); await begun(); await p.click('#again'); await ended('"Start again"'); await begun(); await p.click('#restart'); await ended('"New cube"'); await ready(p, A.cubes[1]); await ended('and with that cube');
    await begun(); const n = await at(p); await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(1500); ok(await p.getAttribute('#auto', 'aria-pressed') === 'false' && await at(p) <= n + 1, 'a reload');
    ok(!p.errors.length, `no errors ${p.errors}`);
  });
  // from the first page to the solved cube with one tap: every page comes, one after the other
  for (const [way, voice, cube] of [[A.ways[0], false, A.cubes[0]], [A.ways[1], false, A.cubes[1]], [A.ways[1], true, A.cubes[0]]]) job(`to the end, ${way}, voice ${voice ? 'on' : 'off'}`, async ok => {
    if (voice) wav.writeUInt32LE(wav.length - 44, 40);
    const p = await start({ way, voice, cube, blind: true, times: { ...QUICK, autoBreak: 60, autoTurn: 10 } }); await on(p); const end = await p.waitForFunction(() => document.getElementById('auto').disabled && document.getElementById('title').textContent === 'Solved!' ? 'end' : performance.now() - window.pages[window.pages.length - 1][1] > 30000 && 'stuck', null, { polling: 50, timeout: 280000 }).then(h => h.jsonValue(), () => '').then(is => is === 'end') /* only a page that stays for 30 s is a fault */, s = await see(p), l = await p.evaluate(() => window.pages.map(([i]) => i));
    ok(end, `the solved cube, page ${s.at}`); const gaps = l.filter((n, k) => k && n !== l[k - 1] + 1 && n !== l[k - 1]); ok(!gaps.length, `every page came${gaps.length ? ', but not before ' + gaps.join(', ') : ''}`); ok(!s.auto && !s.locks && /next/.test(s.off), 'there Auto is off, and grey like Next'); if (out) await p.screenshot({ path: path.join(out, `end-${way}.png`) });
    await p.click('#back'); await p.waitForTimeout(200); ok(!/auto/.test((await see(p)).off), 'Back from there: it can be turned on again'); ok(!p.errors.length, `no errors ${p.errors}`);
  });
  // room for the switch
  for (const [width, height, he] of [[320, 568, false], [320, 568, true], [360, 640, true], [390, 664, false], [667, 331, false], [667, 331, true], [844, 390, false], [1200, 800, false]]) job(`${width} x ${height}${he ? ', Hebrew' : ''}`, async ok => {
    const p = await start({ he, look: { ...phone, viewport: { width, height }, deviceScaleFactor: out ? 2 : 1 } }); await p.click('#next'); await p.waitForTimeout(1500); await on(p); await p.waitForTimeout(700); if (out) await p.screenshot({ path: path.join(out, `room-${width}${he ? '-he' : ''}.png`) });
    const r = await p.evaluate(() => { const box = q => { const r = document.querySelector(q).getBoundingClientRect(); return { l: r.left, t: r.top, r: r.right, b: r.bottom }; }, a = box('#pace'), e = document.getElementById('auto'), f = document.getElementById('speed'), cv = document.querySelector('#guide #cube'), v = cv.getBoundingClientRect(), k = cv.width / v.width, c = document.createElement('canvas'); c.width = cv.width; c.height = cv.height; const g = c.getContext('2d'); g.drawImage(cv, 0, 0);
      const x0 = Math.max(0, (a.l - v.left) * k), x1 = Math.min(c.width, (a.r - v.left) * k), y0 = Math.max(0, (a.t - v.top) * k), y1 = Math.min(c.height, (a.b - v.top) * k); let under = 0; if (x1 > x0 && y1 > y0) { const d = g.getImageData(x0, y0, x1 - x0, y1 - y0).data; for (let i = 3; i < d.length; i += 4) if (d[i] > 20) under++; }
      const hits = ['#bar', '#rolled', '#title'].filter(q => { const o = box(q); return o.r > a.l + 1 && o.l < a.r - 1 && o.b > a.t + 1 && o.t < a.b - 1; }), top = document.elementFromPoint((a.l + a.r) / 2, (a.t + a.b) / 2);
      return { under, hits, inside: a.l >= 0 && a.r <= innerWidth && a.t >= 0 && a.b <= innerHeight, size: [a.r - a.l, a.b - a.t], cut: [e, f].some(b => b.scrollWidth > b.clientWidth || b.scrollHeight > b.clientHeight), word: e.textContent, each: [e, f].every(b => b.getBoundingClientRect().height >= 44), cube: Math.round(v.width), tap: !!top?.closest('#pace'), wide: document.documentElement.scrollWidth > innerWidth }; });
    ok(!r.under && !r.hits.length && r.inside && r.tap && !r.wide && !r.cut && r.each && r.cube === A.size[width] && r.word === (he ? 'אוטומטי' : 'Auto'), `the group covers nothing, is on the screen, and the cube is as large as before, ${r.cube}${r.under || r.hits.length || !r.inside || !r.tap || r.wide || r.cut ? ': ' + JSON.stringify(r) : ''}`);
  });
  await Promise.all([1, 2, 3, 4].map(async () => { for (let j; (j = jobs.shift());) await j(); }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
