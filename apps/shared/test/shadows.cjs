// The switch for the hidden faces beside the puzzle (#334, ../settings.js), in an app that has it: on at first; off: none is drawn on any page of a whole cube, also after a reload, and the puzzle is never smaller than before; on again: as at first. One line in the menu, both languages.
//   NODE_PATH=$(npm root -g) node apps/shared/test/shadows.cjs APP [OUTDIR for pictures]
const [app, out] = process.argv.slice(2), fs = require('fs'), path = require('path'), { devices } = require('playwright'), { open, ready, discs, next } = require('./_site.cjs')(app), polaris = app === 'polaris-cube', SWITCH = '#menu [data-set=shadows]', PAGES = 12, QUICK = { sentence: 60, letter: 0, shortest: 60, beforeMoves: 60, nextPage: 60, turn: 60, halfTurn: 60, afterTurn: 20, firstWords: 20, outline: 40, outlineNamed: 40, arrow: 40, roll: 30, flash: 60 };
if (!/shadows: true/.test(fs.readFileSync(path.join(__dirname, '../..', app, 'src/app.js'), 'utf8'))) { console.log(`ok: ${app} has no such switch yet`); process.exit(0); }
(async () => {
  let bad = 0; const ok = (yes, what) => { console.log(`${yes ? 'ok' : 'WRONG'}: ${what}`); if (!yes) bad++; }, site = await open(polaris ? '' : undefined); if (out) fs.mkdirSync(out, { recursive: true });
  /** Notes what the large picture shows: its hidden faces, and how large the puzzle is. */
  const spy = p => p.evaluate(async quick => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing: { prototype: D } } = await load('draw.js'); Object.assign((await load('pace.js')).PACE, quick); const show = D.show; D.show = function (...a) { const r = show.apply(this, a); if (this.el.id === 'cube') window.drawn = [this.small ? '' : this.sides ?? this.faces ?? 'all', this.s]; return r; }; dispatchEvent(new Event('resize')); }, QUICK);
  /** Until the page stands still: the same picture for half a second. */
  const still = async p => { let was = '', n = 0; for (let i = 0; i < 150 && n < 5; i++) { await p.waitForTimeout(100); const now = JSON.stringify(await p.evaluate(() => [window.drawn, document.getElementById('next').disabled])); n = now === was ? n + 1 : 0; was = now; } };
  /** The pages of ready cube 3, one after the other; to: only so far. */
  const walk = async (p, to = PAGES - 1) => { const l = []; if (await p.locator('#restart').isVisible()) await p.click('#restart'); await ready(p, 3); await still(p); for (let i = 0; ; i++) { l.push(await p.evaluate(() => window.drawn)); if (i >= to) return l; if (await p.evaluate(() => document.getElementById('skip').disabled)) return l; await next(p).catch(async e => { throw new Error(`page ${i}: ${e.message.split('\n')[0]} ${(await p.locator('#guide').innerText()).replace(/\s+/g, ' ').slice(0, 200)} next ${await p.locator('#next').isDisabled()} pause ${await p.getAttribute('#pause', 'aria-label')}`); }); await still(p); } };
  const turn = async (p, he) => {
    await p.click('#menuBtn'); if (!await p.locator(SWITCH).isVisible().catch(() => false)) await p.locator('#menu button, #menu summary').filter({ hasText: he ? 'הגדרות' : 'Settings' }).click();
    const f = await p.evaluate(s => { const b = document.querySelector(s), t = document.createRange(); t.selectNodeContents(b.querySelector('span')); return { lines: new Set([...t.getClientRects()].map(x => Math.round(x.top))).size, high: b.getBoundingClientRect().height, he: /[א-ת]/.test(b.textContent), wide: document.documentElement.scrollWidth > innerWidth, was: b.getAttribute('aria-checked') }; }, SWITCH);
    await p.click(SWITCH); await p.click('#menuBtn'); await p.waitForTimeout(1200); return f;
  };
  for (const he of [false, true]) {
    const l = he ? 'Hebrew' : 'English', look = { ...devices['iPhone 13'], viewport: { width: he ? 320 : 390, height: he ? 568 : 664 }, deviceScaleFactor: out ? 2 : 1 }, p = polaris ? await site.page(look, { at: '', before: q => discs(q, site.url) }) : await site.page('', look), shot = n => out && p.screenshot({ path: path.join(out, `${app}-${he ? 'he' : 'en'}-${n}.png`) });
    p.setDefaultTimeout(60000); if (he) { await p.locator('.crumb').getByText('עברית').click(); await p.waitForTimeout(300); }
    await spy(p); const before = await walk(p), at = before.findIndex(d => d[0]); ok(at >= 0, `${l}: hidden faces at first: ${before.map(d => d[0]).join()}`); if (at < 0) continue;
    await walk(p, at); await shot('on'); const f = await turn(p, he), now = await p.evaluate(() => window.drawn);
    ok(f.was === 'true' && f.lines === 1 && f.high >= 44 && f.he === he && !f.wide, `${l}: the switch: ${JSON.stringify(f)}`); ok(now[0] === '' && now[1] >= before[at][1] * .99, `${l}: off after a tap, ${Math.round(before[at][1])} -> ${Math.round(now[1])}`); await shot('off');
    const off = await walk(p); ok(off.every(d => d[0] === ''), `${l}: none on ${off.length} pages: ${off.map(d => d[0]).join()}`); ok(off.every((d, i) => d[1] >= before[i][1] * .99), `${l}: the puzzle is never smaller`);
    await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await spy(p); await p.waitForTimeout(700); ok((await walk(p)).every(d => d[0] === ''), `${l}: still off after a reload`);
    await walk(p, at); await turn(p, he); const again = await walk(p); ok(JSON.stringify(again.map(d => d[0])) === JSON.stringify(before.map(d => d[0])), `${l}: on again: ${again.map(d => d[0]).join()}`); ok(!p.errors.length, `${l}: no errors ${p.errors}`); await p.context().close();
  }
  // tapped while a page plays, at its own speed: the page plays to its end, and Next goes on
  const p = polaris ? await site.page(devices['iPhone 13'], { at: '', before: q => discs(q, site.url) }) : await site.page('', devices['iPhone 13']); p.setDefaultTimeout(60000); await ready(p, 3); await p.waitForTimeout(1500); await next(p);
  for (let i = 0; i < 3; i++) {
    await p.waitForTimeout(900); const plays = await p.evaluate(() => /^(Pause|עצירה)/.test(document.getElementById('pause').getAttribute('aria-label') || '')); await turn(p, false);
    const ends = await p.waitForFunction(() => /^Repeat/.test(document.getElementById('pause').getAttribute('aria-label') || '') || !document.getElementById('next').disabled, null, { timeout: 60000 }).then(() => true, () => false); await next(p).then(() => ok(ends && !p.errors.length, `tapped ${plays ? 'while the page plays' : 'on a page that stands still'}: it goes on ${p.errors}`), () => ok(false, 'tapped: Next does not work any more'));
  }
  await site.close(); console.log(`exit ${bad ? 1 : 0}`); process.exit(bad ? 1 : 0);
})();
