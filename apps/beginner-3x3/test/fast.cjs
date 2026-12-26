// Fast forward (Boaz, issue 34): while a row of moves is played, >> is in the place of Next; a tap plays the rest of the row at three times the speed, silent, to its end and no further.
//   NODE_PATH=$(npm root -g) node test/fast.cjs [OUTDIR]      OUTDIR: for pictures
const path = require('path'), { devices } = require('playwright'), { open, ready, next } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open(); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  const row = p => p.evaluate(() => { const l = [...document.querySelectorAll('#title span')]; return l.length > 2 && l[0].className === 'now' ? l.length : 0; });
  /** To the start of the first row of moves. */
  const start = async (way, query = '', look = { ...devices['iPhone 13'], deviceScaleFactor: out ? 2 : 1 }) => {      // sharp pictures take 0.1 s each here, without a graphics chip: no place to measure speed
    const p = await site.page(query, look); if (query === '?hebrew') { await p.click('#lang'); await p.waitForTimeout(300); }
    await ready(p, 5); if (way === 'advanced') await p.click('[data-way=advanced]'); let n = 0; for (let k = 0; k < 60 && !(n = await row(p)); k++) await next(p);
    // what happens, with the time: the turns that light up, the sounds, the buttons
    await p.evaluate(() => { const t0 = performance.now(), $ = id => document.getElementById(id), l = window.log = []; let was = ''; const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { l.push([performance.now() - t0, 'sound']); return play.call(this); };
      const look = () => { const now = `${$('title').textContent.trim()} | ${[...document.querySelectorAll('#title span')].findIndex(e => e.className === 'now')} | ${$('fast').hidden ? $('next').disabled ? 'off' : 'next' : $('fast').disabled ? 'fast, not yet' : $('fast').className ? 'fast, on' : 'fast'}`; if (now !== was) l.push([performance.now() - t0, now]); was = now; requestAnimationFrame(look); }; look(); window.mark = t => l.push([performance.now() - t0, t]); });
    return [p, n];
  };
  const log = p => p.evaluate(() => window.log.map(([t, w]) => [Math.round(t), w])), tap = async p => { await p.waitForFunction(() => { const f = document.getElementById('fast'); return !f.hidden && !f.disabled; }, null, { polling: 20 }); await p.evaluate(async () => { const f = document.getElementById('fast'), on = () => f.getAttribute('aria-pressed') === 'true', begun = () => /^[UDFBRLMxyz]['2]?\.$/.test(document.getElementById('subtitle').textContent.trim().replace(/[\u2066\u2069]/g, '')); for (let k = 0; k < 9 && !on(); k++) { if (begun()) window.mark('tap'); f.click(); for (let j = 0; j < 100 && !on() && !begun(); j++) await new Promise(r => setTimeout(r, 20)); } }); };      // a tap in the talk before the row skips the talk only (issue 73)
  await Promise.all([['beginner', ''], ['advanced', '?hebrew']].map(async ([way, query]) => {
    const [p, n] = await start(way, query); if (out) await p.screenshot({ path: path.join(out, `fast-${way}-1.png`) });
    await tap(p); await p.waitForTimeout(500); if (out) await p.screenshot({ path: path.join(out, `fast-${way}-2.png`) }); await p.waitForFunction(() => document.getElementById('fast').hidden, null, { polling: 20 }); await p.waitForTimeout(300); if (out) await p.screenshot({ path: path.join(out, `fast-${way}-3.png`) });
    const there = await p.evaluate(() => [!document.getElementById('next').disabled, JSON.parse(localStorage.getItem('beginner-3x3')).at]); ok(there[0], `${way}: then it waits for Next`); await p.evaluate(() => { window.mark('next'); document.getElementById('next').click(); }); await p.waitForTimeout(1500);
    const l = await log(p), at = l.findIndex(x => x[1] === 'tap'); if (process.env.SHOW) console.log(way, n, JSON.stringify(l));
    const end = l.findIndex((x, k) => k > at && x[1] !== 'sound' && !/fast/.test(x[1])), ms = l[end][0] - l[at][0];
    ok(out || ms < 900 + n * 480, `${way}: ${n} moves in ${ms} ms`); ok(!l.slice(at, end).some(x => x[1] === 'sound'), `${way}: silent until the end of the row`); ok(l.slice(end).some(x => x[1] === 'sound'), `${way}: after it the voice is back`);
    ok(!p.errors.length, `${way}: no errors ${p.errors}`);
  }));
  // Next twice quickly at the start of a row: only one step on. Pause in the fast part, "Go on"; Back; and a tap in the middle of the row.
  {
    const [p] = await start('beginner'), at = () => p.evaluate(() => JSON.parse(localStorage.getItem('beginner-3x3')).at), off = () => p.evaluate(() => document.getElementById('fast').className !== 'on');
    await p.waitForTimeout(500); await p.click('#pause'); ok(await p.locator('#next').isVisible() && !(await p.locator('#fast').isVisible()), 'Pause: Next is back in its place'); const was = await at();
    await p.evaluate(() => { const b = document.elementFromPoint(...(r => [r.x + r.width / 2, r.y + r.height / 2])(document.getElementById('next').getBoundingClientRect())); b.click(); document.getElementById('fast').click(); }); await p.waitForTimeout(150); ok(await at() === was + 1 && await off(), 'Next tapped twice: one move on, not fast');
    await tap(p); await p.waitForTimeout(60); await p.click('#pause'); await p.waitForTimeout(900); const held = await at(); await p.waitForTimeout(500); ok(await at() === held && await p.locator('#next').isVisible(), 'Pause holds the fast part too');
    await p.click('#pause'); await p.waitForFunction(() => document.getElementById('fast').hidden && !document.getElementById('next').disabled, null, { timeout: 9000 }); ok(await off() && await at() === was + 2, '"Go on": to the end of the row');
    await p.click('#back'); await p.waitForTimeout(100); ok(await off() && await at() === was + 1, 'Back: the last move but one, at the normal speed'); ok(!p.errors.length, `no errors ${p.errors}`);
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
