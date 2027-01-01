// The "?" beside the menu and "How to use the app" (#226, ../help.js): on three screens and in both languages the first line has room for it, with "I'm lost" and the version number too (seven widths), and doesn't jump; the help stays on the screen, no line is empty or wider than it, every button that the app has is there;
// Back, the cross, a tap beside it and Escape close it, and nothing else; the guiding waits behind it and goes on after it, but not when the reader had pressed Pause; the menu still opens as before.
//   NODE_PATH=$(npm root -g) node apps/shared/test/help.cjs APP [OUTDIR for pictures]
const [app, out] = process.argv.slice(2), { devices } = require('playwright'), fs = require('fs'), path = require('path'), { open, ready, discs } = require(`../../${app}/test/site.cjs`), bad = [], polaris = app === 'polaris-cube', errors = [];
const ok = (yes, what) => { if (!yes) bad.push(what); }, look = (width, height, deviceScaleFactor = 1) => ({ ...devices['iPhone 13'], viewport: { width, height }, deviceScaleFactor });
const guiding = async p => { if (polaris) { await p.evaluate(() => { location.hash = '#ready=p01&step=1.3'; }); await p.reload(); await p.waitForSelector('#guide:not([hidden])', { timeout: 60000 }); } else await ready(p, 3); };
const paused = p => p.evaluate(() => document.getElementById('pause').className === 'on'), closed = async p => !(await p.locator('#menu').count());
/** What is wrong with the first line; jump: do the button's looks in the page and in the code agree? */
const line = (p, lost) => p.evaluate(lost => {
  const b = document.getElementById('lostBtn'), was = b.hidden, bad = []; if (lost) b.hidden = false; const all = () => [...document.querySelectorAll('.crumb button, #version')].filter(e => e.getClientRects().length).map(e => [e.id, e.getBoundingClientRect()]).sort((a, b) => a[1].left - b[1].left), text = l => l.map(([id, r]) => [id, r.left, r.top, r.width, r.height].map(v => +v ? Math.round(v) : v).join()).join(' ');
  const l = all(); if (!l.some(([id]) => id === 'version')) bad.push('no version number (#98, #128)'); l.forEach(([id, r], i) => { if (r.left < 0 || r.right > innerWidth) bad.push(`${id} is off the screen`); const q = l[i - 1]; if (q && q[1].right > r.left + 1.5) bad.push(`${q[0]} and ${id} lie on each other: ${Math.round(q[1].right - r.left)} px`); if (Math.abs((r.top + r.bottom) / 2 - (l[0][1].top + l[0][1].bottom) / 2) > 6) bad.push(`${id} is on another line`); });
  if (document.documentElement.scrollWidth > innerWidth) bad.push('wider than the screen'); const css = document.getElementById('menuCss'); css.disabled = true; const plain = text(all()); css.disabled = false; if (plain !== text(l)) bad.push(`it jumps when the code's looks arrive: ${plain} -> ${text(l)}`); b.hidden = was; return bad;
}, lost);
/** What is wrong with the open help. */
const faults = p => p.evaluate(() => {
  const bad = [], m = document.getElementById('menu'), q = m.getBoundingClientRect(), he = document.documentElement.lang === 'he', shown = m.textContent;
  if (m.querySelector('h2')?.textContent !== (he ? 'איך משתמשים באפליקציה' : 'How to use the app')) bad.push('another title'); if (q.bottom > innerHeight || q.left < 0 || q.right > innerWidth) bad.push('it leaves the screen');
  for (const e of m.querySelectorAll('.h *')) { const r = e.getBoundingClientRect(); if (r.left < q.left - 1 || r.right > q.right + 1) { bad.push('wider than the help: ' + e.textContent.slice(0, 30)); break; } } if (/undefined|null/.test(shown)) bad.push('a hole in the text: ' + shown); if (he && /[a-z]{3}/i.test(shown)) bad.push('English in the Hebrew help: ' + shown.match(/[a-z ]{3,}/i)[0]); if (!he && /[א-ת]/.test(shown)) bad.push('Hebrew in the English help');
  const pictures = m.querySelectorAll('i svg').length, want = ['first', 'back', 'pause', 'next', 'fast', 'skip', 'auto', 'speed', 'sound'].filter(i => document.getElementById(i)).length + ['lostBtn', 'again', 'out', 'restart', 'gearBtn'].filter(i => document.querySelector(`#${i} svg`)).length; if (pictures !== want || want < 9) bad.push(`${pictures} buttons with a picture, the app has ${want}, 9 are right`);
  for (const id of ['lostBtn', 'again', 'out', 'restart', 'gearBtn'].filter(i => i !== 'gearBtn' || document.getElementById(i))) { const w = document.getElementById(id).textContent.trim(); if (![...m.querySelectorAll('p b, div b')].some(b => b.textContent === w)) bad.push(`"${w}" is missing`); }
  for (const s of m.querySelectorAll('i svg')) { const r = s.getBoundingClientRect(); if (r.width < 15 || r.height < 15) bad.push('an empty picture'); } m.scrollTop = 1e5; const last = m.querySelector('.last').getBoundingClientRect(); if (last.bottom > q.bottom) bad.push("the end can't be reached"); m.scrollTop = 0;
  const b = document.getElementById('helpBtn'), r = b.getBoundingClientRect(); if (!b.contains(document.elementFromPoint((r.left + r.right) / 2, (r.top + r.bottom) / 2))) bad.push("a tap doesn't reach the cross"); if (b.getAttribute('aria-label') !== (he ? 'סגירת העזרה' : 'Close the help')) bad.push('the name of the cross'); return bad;
});
(async () => {
  const site = await open(polaris ? '' : undefined), page = async l => { const p = polaris ? await site.page(l, { at: '', before: q => discs(q, site.url) }) : await site.page('', l); errors.push(p.errors); return p; }; if (out) fs.mkdirSync(out, { recursive: true });
  const screens = [[390, 664], [320, 568], [844, 390]].flatMap(s => [[...s, false], [...s, true]]).map(([w, h, he]) => async () => {
    const p = await page(look(w, h, out ? 2 : 1)); if (he) { await p.locator('.crumb').getByText('עברית').click(); await p.waitForTimeout(300); }
    for (const screen of ['first', 'guiding']) {
      const where = `${w}x${h}${he ? ' Hebrew' : ''}, ${screen}: `; if (screen === 'guiding') { await guiding(p); await p.waitForTimeout(400); }
      for (const x of await line(p, screen === 'guiding')) bad.push(where + x); ok(await p.getAttribute('#helpBtn', 'aria-label') === (he ? 'איך משתמשים באפליקציה' : 'How to use the app'), where + 'the name of the button'); const shot = n => out && p.screenshot({ path: path.join(out, `${app}-${w}-${he ? 'he' : 'en'}-${screen}${n}.png`) });
      if (w === 390 && screen === 'guiding') { for (const wide of [430, 375, 360, 350, 320]) { await p.setViewportSize({ width: wide, height: h }); await p.waitForTimeout(150); for (const x of await line(p, true)) bad.push(where.replace('390', wide) + x); } await p.setViewportSize({ width: w, height: h }); await p.waitForTimeout(150); }
      await shot(''); await p.click('#helpBtn'); for (const x of await faults(p)) bad.push(where + x); await shot('-help'); await p.click('#helpBtn'); await p.waitForTimeout(100); ok(await closed(p), where + "the cross doesn't close it");
    } await p.context().close();
  });
  const closing = async () => {
    const p = await page(look(390, 664)); await guiding(p); const here = p.url(), there = async () => await closed(p) && p.url() === here && await p.locator('#guide').isVisible() && !(await p.evaluate(() => history.state?.menu));
    for (const [name, close] of [['Back', () => p.goBack()], ['a tap beside it', () => p.locator('#menuShade').click({ position: { x: 4, y: 660 } })], ['Escape', () => p.keyboard.press('Escape')]]) { await p.click('#helpBtn'); await close(); await p.waitForTimeout(200); ok(await there(), `${name} does not only close the help`); }
    await p.click('#menuBtn'); ok(await p.locator('#menu .m-row').count() === 4 + await p.locator('#menu [data-part=settings]').count() && !(await p.locator('#menu .h').count()), 'after the help, the menu is not the menu'); await p.click('#menuBtn'); await p.waitForTimeout(200); await p.click('#helpBtn'); ok(await p.locator('#menu .h').count() === 1, 'after the menu, the help is not the help'); await p.keyboard.press('Escape'); await p.context().close();
  };
  const waits = async () => {      // the sentence and the turns wait behind it
    const p = await page(look(390, 664)); await guiding(p); await p.waitForTimeout(300); const word = () => p.getAttribute('#pause', 'title');
    if (await word() === 'Repeat') { await p.click('#pause'); await p.waitForTimeout(100); } ok(await word() === 'Pause', 'the test itself: nothing runs'); await p.click('#helpBtn'); ok(await paused(p), 'the guiding goes on behind it'); await p.keyboard.press('Escape'); await p.waitForTimeout(150); ok(!(await paused(p)), 'it does not go on after it');
    if (await word() === 'Repeat') await p.click('#pause'); await p.waitForTimeout(100); await p.click('#pause'); ok(await paused(p), 'the test itself: Pause'); await p.click('#helpBtn'); await p.keyboard.press('Escape'); await p.waitForTimeout(600); ok(await paused(p), "the reader's own Pause is gone after it"); await p.context().close();
  };
  const all = [closing, waits, ...screens]; await Promise.all([0, 1, 2].map(async () => { while (all.length) await all.shift()(); }));
  for (const e of errors) for (const x of e) bad.push('error in the page: ' + x); await site.close(); console.log(bad.length ? bad.map(b => 'WRONG: ' + b).join('\n') : `ok: ${app}: the "?" and the help, on three screens, English and Hebrew`); process.exit(bad.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
