// The smooth zoom when other hidden faces come or go (#271):   NODE_PATH=$(npm root -g) node test/zoom.cjs
// From each page of #ready=c07 to the next one with other faces: the size of every picture that is drawn. No picture jumps; "reduce motion": no picture between the two sizes; a tap on Next in the middle of it: the page goes on.
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../shared/test/cubes.cjs'), wrong = [];
(async () => {
  const s = await serve(path.join(__dirname, '../../..')), b = await chromium.launch();
  const visit = async reduced => {
    const p = await (await b.newContext({ viewport: { width: 390, height: 664 }, isMobile: true, hasTouch: true, reducedMotion: reduced ? 'reduce' : 'no-preference' })).newPage(); p.on('pageerror', e => wrong.push(e.message));
    await p.route('**/src/app.js*', async r => { const a = await r.fetch(); await r.fulfill({ response: a, body: await a.text() + '\nwindow.app = { drawing, halt, go, next, now: () => at, pages: () => steps, to: i => { at = i; halt(); } };' }); });
    await p.goto(`http://localhost:${s.address().port}/apps/skewb/#ready=c07`); await p.waitForSelector('#guide:not([hidden])'); await p.waitForFunction(() => window.app?.pages().length > 1); if (await p.locator('#sound:not(.muted)').count()) await p.click('#sound');
    const r = await p.evaluate(async tap => {
      const { needed } = await import(new URL('src/view.js', location.href.split(/[?#]/)[0]).href), N = needed(app.pages()), d = app.drawing, clear = d.g.clearRect.bind(d.g), out = []; let log = [], t0 = 0;
      d.g.clearRect = (...a) => { clear(...a); log.push([performance.now() - t0, d.s]); };
      for (let i = 1; i < N.length; i++) if (N[i] !== N[i - 1]) {
        app.to(i - 1); const from = d.s; log = []; t0 = performance.now(); app.go(i); for (let k = 0; k < 50 && app.now() === i; k++) await new Promise(r => setTimeout(r, 20)); const l = log.slice(0, app.now() === i ? undefined : -2); /* a page may go on by itself, with a zoom of its own */ app.halt(); app.to(i); const to = d.s; out.push({ page: i + 1, way: `"${N[i - 1]}" to "${N[i]}"`, from, to, l }); if (out.length > 5) break;
      }
      let stuck = false; if (tap) { const i = N.findIndex((f, i) => i && f !== N[i - 1]); app.to(i - 1); app.go(i); await new Promise(r => setTimeout(r, 200)); app.next(); app.next(); await new Promise(r => setTimeout(r, 1500)); stuck = app.now() <= i; }
      return { out, stuck };
    }, !reduced);
    if (!r.out.length) wrong.push('no page with other faces'); if (r.stuck) wrong.push('a tap in the middle of the zoom: the page stays');
    for (const { page, way, from, to, l } of r.out) {
      const between = l.filter(([, x]) => Math.abs(x - from) > .5 && Math.abs(x - to) > .5), line = `page ${page}, ${way}: ${from.toFixed(0)} to ${to.toFixed(0)}, ${l.length} pictures, ${between.length} between`; console.log((reduced ? 'reduced: ' : '') + line);
      if (Math.abs(from - to) < 1) continue; if (reduced ? between.length : between.length < 3) wrong.push(line);
      if (!reduced) l.forEach(([t, x], k) => { const [t1, x1] = k ? l[k - 1] : [0, from]; const most = Math.abs(to - from) * 1.5 * (t - t1 + 40) / 700 + 1; if (Math.abs(x - x1) > most) wrong.push(`${line}: a jump of ${Math.abs(x - x1).toFixed(0)} after ${(t - t1).toFixed(0)} ms`); });
    }
  };
  await Promise.all([visit(false), visit(true)]);
  console.log(wrong.length ? wrong.map(t => 'WRONG: ' + t).join('\n') : 'ok: it grows and shrinks softly'); await b.close(); s.close(); process.exit(wrong.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
