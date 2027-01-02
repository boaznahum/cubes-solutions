// Fast forward (Boaz, issue 83): a button of its own beside Next. A tap at any moment, also on a page that waits, runs fast to the start of the next sub-step, and the page there begins as always.
//   NODE_PATH=$(npm root -g) node test/fast.cjs [OUTDIR]      OUTDIR: for pictures      (each moment and each page: comments.cjs 83)
const path = require('path'), { devices } = require('playwright'), { open, ready, next} = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open(); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; }, look = { ...devices['iPhone 13'], deviceScaleFactor: out ? 2 : 1 };      // sharp pictures take 0.1 s each here, without a graphics chip: no place to measure speed
  const at = p => p.evaluate(() => JSON.parse(localStorage.getItem('2x2x3')).at), fast = p => p.evaluate(() => document.getElementById('fast').getAttribute('aria-pressed') === 'true' && !document.getElementById('fast').hidden);
  const tap = async p => { await p.waitForFunction(() => { const f = document.getElementById('fast'); return !f.hidden && !f.disabled; }, null, { polling: 20 }); await p.evaluate(() => document.getElementById('fast').click()); };
  /** The first page with a sentence before a row of moves. */
  const row = async (way, he) => { const p = await site.page('', look); if (he) { await p.click('#lang'); await p.waitForTimeout(300); } await ready(p, 7); if (way === 'advanced') await p.click('[data-way=advanced]'); for (let k = 0; k < 90 && !(await p.evaluate(() => document.querySelectorAll('#title span').length > 2)); k++) await next(p); return p; };
  await Promise.all([['beginner', false], ['advanced', true]].map(async ([way, he]) => {
    const p = await row(way, he), from = await at(p); await p.waitForTimeout(600); if (out) await p.screenshot({ path: path.join(out, `fast-${way}-1.png`) });
    await p.evaluate(() => { const l = window.log = [], t0 = performance.now(), $ = id => document.getElementById(id); let was = '';
      (function each() { const now = $('title').textContent + [...document.querySelectorAll('#title span')].findIndex(e => e.className === 'now'); if (now !== was) l.push([performance.now() - t0, 'turn', $('fast').className]); was = now; requestAnimationFrame(each); })(); });
    await tap(p); await p.waitForTimeout(60); ok(await fast(p), `${way}: a tap in the talk before the moves, and it runs`); if (out) { await p.waitForTimeout(500); await p.screenshot({ path: path.join(out, `fast-${way}-2.png`) }); }
    const t = Date.now(); await p.waitForFunction(() => document.getElementById('fast').className !== 'on', null, { polling: 20, timeout: 30000 }); const ms = Date.now() - t, to = await at(p); await p.waitForTimeout(900); if (out) await p.screenshot({ path: path.join(out, `fast-${way}-3.png`) });
    const l = await p.evaluate(() => window.log), turns = l.filter(x => x[1] === 'turn' && x[2] === 'on').length; ok(turns > 2, `${way}: the turns are seen on the way: ${turns}`);
    ok(to > from && (out || ms < 1200 + turns * 700), `${way}: from page ${from} to ${to} in ${ms} ms`); ok(!p.errors.length, `${way}: no errors ${p.errors}`);
  }));
  // Next twice quickly: only one page on. Pause in the run, "Go on"; Back
  const p = await row('beginner'); await p.waitForTimeout(500); await p.click('#pause'); ok(await p.locator('#next').isEnabled() && await p.locator('#fast').isEnabled(), 'Pause: Next is on, and >> too'); const was = await at(p);
  await p.evaluate(() => { const b = document.elementFromPoint(...(r => [r.x + r.width / 2, r.y + r.height / 2])(document.getElementById('next').getBoundingClientRect())); b.click(); b.click(); }); await p.waitForFunction(was => JSON.parse(localStorage.getItem('2x2x3')).at !== was, was, { timeout: 25000 }).catch(() => {}); await p.waitForTimeout(150); ok(await at(p) === was + 1 && !(await fast(p)), 'Next tapped twice: one page on, not fast');
  await p.click('#back'); await p.waitForTimeout(100); await tap(p); await p.waitForTimeout(300); await p.click('#pause'); await p.waitForTimeout(900); const held = await at(p), still = await p.evaluate(() => document.getElementById('cube').toDataURL()); await p.waitForTimeout(900); ok(await at(p) === held && await p.locator('#next').isVisible() && still === await p.evaluate(() => document.getElementById('cube').toDataURL()), 'Pause stops the run');
  await p.click('#pause'); await p.waitForTimeout(60); ok(await fast(p), '"Go on": it runs on'); await p.waitForFunction(() => document.getElementById('fast').className !== 'on', null, { timeout: 30000 }); const end = await at(p); ok(end > held, `to the next sub-step, page ${end}`);
  await p.click('#back'); await p.waitForTimeout(100); ok(await at(p) === end - 1 && !(await fast(p)), 'Back: one page back, at the normal speed'); ok(!p.errors.length, `no errors ${p.errors}`);
  await p.waitForTimeout(100); await p.click('#pause'); await p.waitForTimeout(100); await tap(p); await p.waitForTimeout(60); ok((await fast(p) || await at(p) === end) && /^Pause/.test(await p.getAttribute('#pause', 'aria-label')), 'a tap on >> while it is paused: it runs'); await p.waitForFunction(() => document.getElementById('fast').className !== 'on', null, { timeout: 30000 });
  await p.waitForFunction(() => !document.getElementById('next').disabled, null, { timeout: 60000 }); const here = await at(p); await tap(p); await p.waitForTimeout(200); ok(await at(p) > here, 'a tap on >> on a page that waits');
  // from the start of the last step, one tap after the other, to the solved cube
  await Promise.all(['beginner', 'advanced'].map(async way => {
    const q = await site.page('', look); await ready(q, 7); if (way === 'advanced') await q.click('[data-way=advanced]'); for (let k = 0; k < 9 && !(await q.evaluate(() => /3 of 3/.test(document.getElementById('where').textContent))); k++) { await q.click('#skip'); await q.waitForTimeout(100); }
    const stops = []; for (let k = 0; k < 20 && !(await q.evaluate(() => document.getElementById('title').textContent === 'Solved!')); k++) { await tap(q); await q.waitForTimeout(80); await q.waitForFunction(() => document.getElementById('fast').className !== 'on', null, { polling: 20, timeout: 30000 }); stops.push(await at(q)); }
    ok(stops.length > 1 && stops.every((n, i) => !i || n > stops[i - 1]), `${way}, the last step: it stops at pages ${stops.join(', ')}, the last one is "Solved!"`); await tap(q); await q.waitForFunction(() => document.getElementById('fast').disabled, null, { timeout: 15000 }); ok(await q.locator('#next').isDisabled() && !q.errors.length, `${way}: a tap there too, and then nothing more comes ${q.errors}`);
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
