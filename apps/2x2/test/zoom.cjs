// The smooth zoom (#271): from page to page of a ready cube the cube never jumps to its new size, and with "reduce motion" there is no film.   NODE_PATH=$(npm root -g) node test/zoom.cjs [live]
const { open, next } = require('./site.cjs');
(async () => {
  const site = await open(process.argv.includes('live') ? 'live' : ''); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok   ' : 'WRONG'} ${what}`); if (!is) bad++; };
  await Promise.all([['c08', 'beginner', 'no-preference'], ['c08', 'advanced', 'no-preference'], ['c08', 'beginner', 'reduce']].map(async ([id, way, motion]) => {
    const p = await site.page('', { viewport: { width: 390, height: 664 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true, reducedMotion: motion });
    await p.evaluate(async () => {
      const { Drawing } = await import(new URL('src/draw.js', location.href).href), { words, film } = Drawing.prototype; window.seen = []; window.films = 0;
      Drawing.prototype.film = function (...a) { if (this.el.id === 'cube') { window.films++; window.filming = true; } return film.apply(this, a); };
      Drawing.prototype.words = function (...a) { if (this.el.id === 'cube') { const l = window.seen, now = [performance.now(), this.s, this.ox, this.oy]; if (!l.length || l.at(-1)[1] !== now[1] || l.at(-1)[2] !== now[2]) l.push(now); else l.at(-1)[0] = now[0]; } return words.apply(this, a); };
    });
    await p.evaluate(h => { location.hash = h; }, `#ready=${id}&way=${way}`); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(1200);
    let pages = 0; for (; pages < 14; pages++) { await next(p); await p.waitForTimeout(950); }
    const { seen, films } = await p.evaluate(() => ({ seen: window.seen, films: window.films }));
    if (motion === 'reduce') ok(!films, `${id}, ${way}, reduced motion: no film on ${pages} pages`);
    else {      // the size follows a soft curve of 700 ms: in so much time it can't change by more than this
      const sizes = seen.map(s => s[1]), range = Math.max(...sizes) - Math.min(...sizes); let worst = 0;
      for (let i = 1; i < seen.length; i++) { const dt = seen[i][0] - seen[i - 1][0], most = range * Math.min(1, 1.5 * (dt + 40) / 700) + 1; worst = Math.max(worst, Math.abs(sizes[i] - sizes[i - 1]) / most); }
      ok(films > 1 && seen.length > films * 4 && worst <= 1, `${id}, ${way}: ${films} films on ${pages} pages, ${seen.length} sizes between them, the largest step is ${Math.round(100 * worst)}% of what the curve allows`);
    }
    if (p.errors.length) ok(false, p.errors.join(' | ')); await p.context().close();
  }));
  await site.close(); console.log(bad ? `WRONG: ${bad}` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
