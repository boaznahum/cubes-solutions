// The phone is turned, or the window changes its size, while the text has rolled: the last sentence stands whole at the bottom of its place, at once, also in the middle of a roll. A reader who scrolled back isn't pulled away.
//   NODE_PATH=$(npm root -g) node test/turned.cjs [live]
const { open, ready } = require('./site.cjs');
const SIZES = [[844, 340], [1200, 800], [844, 390], [390, 844], [667, 331], [375, 547], [320, 568], [568, 320], [390, 664]];
(async () => {
  const site = await open(process.argv[2]); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  const start = async he => { const p = await site.page('', { viewport: { width: 390, height: 664 }, hasTouch: true }); if (he) { await p.click('#lang:visible, .crumb .lang:visible'); await p.waitForTimeout(150); } await ready(p, 7); await p.waitForFunction(() => document.querySelectorAll('#rolled .old').length > 1, null, { timeout: 30000 }); return p; };
  /** How much of the last sentence is under the edge (for one longer than its place: over the edge), one frame after the change. */
  const cut = p => p.evaluate(() => new Promise(f => requestAnimationFrame(() => requestAnimationFrame(() => { const b = document.getElementById('rolled').getBoundingClientRect(), s = document.getElementById('subtitle').getBoundingClientRect(); f(s.height > b.height + 2 ? Math.abs(s.top - b.top) : Math.abs(b.bottom - s.bottom)); }))));
  await Promise.all([false, true].flatMap(he => [
    async () => {      // it stands: on Pause, so that nothing else puts it right
      const p = await start(he); await p.click('#pause'); await p.waitForTimeout(1200); const wrong = []; let last = '390x664';
      for (const [width, height] of SIZES) { await p.setViewportSize({ width, height }); const c = await cut(p); if (c > 1.6) wrong.push(`${last} -> ${width}x${height}: ${c.toFixed(1)}`); last = `${width}x${height}`; }
      ok(!wrong.length, `${he ? 'Hebrew' : 'English'}, standing: ${SIZES.length} changes of the size, the last sentence is whole ${wrong.join(', ')}`);
      // a finger that only touched the text didn't scroll it back
      await p.evaluate(() => { const r = document.getElementById('rolled'); for (const t of ['touchstart', 'touchend']) r.dispatchEvent(new Event(t)); }); await p.setViewportSize({ width: 844, height: 340 }); await p.waitForTimeout(100); await p.setViewportSize({ width: 390, height: 844 }); const c = await cut(p); ok(c <= 1.6, `a finger touched the text and didn't move it: still whole (${c.toFixed(1)})`);
      // scrolled back by hand, and long let go
      const box = await p.locator('#rolled').boundingBox(); await p.mouse.move(box.x + 60, box.y + 30); await p.mouse.wheel(0, -60); await p.waitForTimeout(2200); const end = () => p.evaluate(() => { const r = document.getElementById('rolled'); return [r.scrollTop, r.scrollHeight - r.clientHeight].map(Math.round); });
      const a = await end(); await p.setViewportSize({ width: 375, height: 760 }); await p.waitForTimeout(200); const b = await end(); ok(a[0] < a[1] - 20 && b[0] < b[1] - 20, `scrolled back by hand: it is not pulled away (${a.join(' of ')}, then ${b.join(' of ')})`); ok(!p.errors.length, `no errors ${p.errors}`);
    },
    async () => {      // in the middle of a roll
      const p = await start(he), got = [];
      for (const [width, height] of [[844, 340], [390, 844], [667, 331], [375, 547]]) {
        const n = await p.evaluate(() => document.getElementById('subtitle').textContent); await p.waitForFunction(t => document.getElementById('subtitle').textContent !== t, n, { polling: 10, timeout: 30000 }).catch(() => p.click('#next')); await p.waitForTimeout(60);
        await p.setViewportSize({ width, height }); await p.waitForTimeout(30); got.push(await cut(p)); await p.waitForTimeout(900); got.push(await cut(p));
      }
      ok(got.every(c => c <= 1.6), `${he ? 'Hebrew' : 'English'}, while it rolls: whole at once, and after it ${got.map(c => c.toFixed(1)).join(' ')}`);
    }]).map(f => f()));
  await site.close(); console.log(bad ? `WRONG: ${bad}` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.log(e); process.exit(1); });
