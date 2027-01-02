// The voice is off: the text rolls, and the pace can be set (Boaz, issue 96; with the voice: ../../shared/test/_auto.cjs, #212).   NODE_PATH=$(npm root -g) PLAIN=1 node test/pace.cjs [live]      (after the 3x3 app's test)
const fs = require('fs'), path = require('path'), { open: site, kept } = require('./site.cjs');
const KEEP = 'bandaged-step2', NONE = "The pale squares don't matter now. They just turn along.";      // the sentence that has no clip here
(async () => {
  const { PACE, timeFor } = await import('../src/pace.js'), s = await site(process.argv[2]); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  const all = [];
  /** A new phone at a ready cube of step 5, the voice on or off; window.said: [when, sentence]. */
  const open = async (on, pace) => {
    const p = await s.page('', { viewport: { width: 390, height: 664 }, hasTouch: true, isMobile: true }, 1.5); all.push(p);
    await p.route(/voice\/index\.json/, async r => { const a = await r.fetch(), l = await a.json(); delete l[NONE]; r.fulfill({ json: l }); });
    await p.evaluate(([k, on, pace]) => { localStorage.setItem(k + '-sound', on ? 'on' : 'off'); if (pace) localStorage.setItem(k + '-pace', pace); }, [KEEP, on, pace]); await p.reload(); await p.waitForFunction(() => document.getElementById('choose')?.onclick);
    await p.evaluate(() => { window.said = []; const s = document.getElementById('subtitle'); new MutationObserver(() => window.said.push([performance.now(), s.textContent])).observe(s, { childList: true, characterData: true, subtree: true }); });
    const nr = await p.evaluate(async () => (await (await fetch('cubes.json')).json()).findIndex(c => /^Step 5/.test(c.name))); await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(nr).click(); await p.waitForSelector('#guide:not([hidden])'); return p;
  };
  /** On to the opening of step 5: six sentences on one screen. */
  const opening = async p => { for (let k = 0; k < 8 && !/back to/.test(await p.textContent('#title')); k++) { await p.evaluate(() => { const n = document.getElementById('next'); if (n.disabled) document.getElementById('pause').click(); window.said = []; n.click(); }); await p.waitForTimeout(150); } return p; };
  const said = (p, k) => p.waitForFunction(x => window.said.length >= x, k, { timeout: 30000 }).then(() => p.evaluate(() => window.said)), at = async p => (await kept(p)).at, near = (a, b) => Math.abs(a - b) < 300;
  const state = p => p.evaluate(() => { const b = document.getElementById('rolled'), s = document.getElementById('subtitle').getBoundingClientRect(), r = b.getBoundingClientRect(); return { old: [...b.querySelectorAll('.old')].map(e => e.textContent), text: document.getElementById('subtitle').textContent, low: Math.round(r.bottom - s.bottom), next: !document.getElementById('next').disabled, choice: document.getElementById('speed').checkVisibility(), pressed: document.getElementById('speed').dataset.now }; });
  await Promise.all([
    async () => {                                                      // how long each sentence waits, at three speeds
      await Promise.all(['slow', 'normal', 'quick', 'fast'].map(async pace => {
        const p = await opening(await open(false, pace)), l = (await said(p, 5)).filter(x => x[1]), k = l.findIndex(x => /R becomes|each turn/.test(x[1])), i = k > 0 ? k - 1 : 2, want = timeFor(l[i][1]) / PACE.reader[pace], took = l[i + 1][0] - l[i][0], st = await state(p);
        ok(near(took, want) && st.pressed === pace, `${pace}, kept from the last visit: "${l[i][1]}" waited ${Math.round(took)} ms, the settings say ${Math.round(want)}`);
      }));
    },
    async () => {                                                      // it rolls, and the reader scrolls back
      const p = await opening(await open(false)); await said(p, 3); await p.waitForTimeout(700); const a = await state(p);
      ok(a.old.length >= 2 && Math.abs(a.low) <= 1 && a.text && a.choice, `the newest at the bottom (${a.low} px), ${a.old.length} older ones above it: ${a.text}`);
      const c = await p.context().newCDPSession(p), box = await p.locator('#rolled').boundingBox(), touch = (type, y) => c.send('Input.dispatchTouchEvent', { type, touchPoints: type === 'touchEnd' ? [] : [{ x: box.x + 90, y }] });
      const had = (await said(p, 1)).length; await touch('touchStart', box.y + 10); for (let k = 1; k <= 6; k++) await touch('touchMove', box.y + 10 + k * 9); await p.waitForTimeout(7500); const b = await state(p);
      ok((await said(p, 1)).length - had <= 1 && b.low < -5, `a finger on the text: it waits, scrolled back by ${-b.low} px`);
      const now = (await said(p, 1)).length; await touch('touchEnd'); await said(p, now + 1); await p.waitForTimeout(700); const d = await state(p); ok(Math.abs(d.low) <= 1, 'let go: it goes on, the newest at the bottom');
    },
    async () => {                                                      // Next at any moment; back: a new text; the cube stays where it is
      const p = await open(false); await said(p, 1); const place = () => p.evaluate(() => { const r = document.getElementById('cube').getBoundingClientRect(); return [r.x, r.y, r.width, scrollY].map(Math.round).join(); }), a = await state(p), from = await at(p), spot = await place(), moved = new Set(); await p.click('#next'); await p.waitForTimeout(150); ok(a.next && await at(p) === from + 1, 'Next works while the text rolls');
      for (let k = 0; k < 25; k++) { const was = await at(p); await p.click('#next'); await p.waitForTimeout(k % 3 * 160); const t = await place(); if (t !== spot) moved.add(t); for (let n = 0; n < 150 && await at(p) < was + 1; n++) await p.waitForTimeout(100); /* turns that were not seen yet come first (#158): eight of them take 9 s */ if (await at(p) < was + 1) { ok(false, 'Next did nothing at page ' + was); break; } }
      ok(!moved.size, `the cube stays in its place ${spot} ${[...moved]}`);
      const i = await at(p); await p.click('#back'); await p.waitForTimeout(150); ok(await at(p) === i - 1 && !(await state(p)).old.length, 'Back: the text begins anew');
      await p.click('#fast'); await p.waitForFunction(() => !document.querySelector('#fast.on'), null, { timeout: 30000 }); ok(await at(p) >= i, '">>" works too');
    },
    async () => {                                                      // the voice off and on in the middle
      const p = await open(true); await said(p, 1); await p.waitForTimeout(500); const a = await state(p); await p.click('#sound'); await p.waitForTimeout(200); const b = await state(p); ok(!a.next && a.choice && b.next && b.choice && b.text === a.text, `turned off in the middle: the same sentence, now Next is on; the speed is there before and after (#212): ${b.text}`);
      const n = (await said(p, 1)).length, l = await said(p, n + 1); await p.waitForTimeout(200); await p.click('#sound'); await p.waitForTimeout(150); const c = await state(p), plays = await p.evaluate(() => window.said.length); ok(c.text === l.at(-1)[1] && !c.next && c.choice && plays === l.length, 'turned on in the middle: the same sentence, not the page from its start');
      const q = await opening(await open(true)), g = await q.waitForFunction(none => { const k = window.said.findIndex(x => x[1] === none); return k >= 0 && window.said[k + 1] && window.said.slice(k, k + 2); }, NONE, { timeout: 30000 }).then(h => h.jsonValue()); ok(near(g[1][0] - g[0][0], timeFor(NONE)), `a sentence without a clip waits as without the voice: ${Math.round(g[1][0] - g[0][0])} ms, ${timeFor(NONE)}`);
    },
    async () => {                                                      // the choice and the language: kept, and in Hebrew
      const p = await open(false); await p.click('#speed'); await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(300); ok((await state(p)).pressed === 'quick', 'the choice is kept after a reload');
      await p.click('#lang2'); await p.waitForTimeout(400); const w = await p.evaluate(() => document.getElementById('pace').innerText.replace(/\s+/g, ' ')); ok(w === 'אוטומטי זריז', `Hebrew: ${w}`);
    },
  ].map(f => f().catch(e => ok(false, 'stopped: ' + e.message.split('\n')[0]))));
  // no other file has a time of its own (400: a moment that is not worth the words "The voice is loading"; 1000 in speed(): ">>" shows all but the turns at once)
  for (const f of ['app.js', 'voice.js', 'draw.js']) for (const [, name, t] of fs.readFileSync(path.join(__dirname, f === 'voice.js' ? '../../shared' : '../src', f), 'utf8').matchAll(/\b(clock|later|wait|setTimeout)\((?:r, )?(\d{3,})\)/g)) if (!(f === 'voice.js' && t === '400')) ok(false, `${f}: a time in the code: ${name}(${t})`);
  for (const p of all) if (p.errors.some(e => !/voice\/he\/index/.test(e))) ok(false, 'errors: ' + p.errors.join('; '));
  await s.close(); console.log(bad ? `${bad} WRONG` : 'all right'); process.exit(bad ? 1 : 0);
})();
