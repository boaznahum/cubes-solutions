// A quick look at two things: Back stays above the ready cubes while the list moves (#256), and in Step 1 the 8 corners flash cyan while the page says that they are like a 2x2 (#284).
//   NODE_PATH=$(npm root -g) node test/like_2x2.cjs [live] [OUTDIR: with pictures]
const { open, discs } = require('./site.cjs');
const args = process.argv.slice(2), out = args.find(a => a !== 'live'); let bad = 0; const ok = (good, what) => { console.log(good ? 'ok  ' : 'BAD ', what); if (!good) bad++; };
(async () => {
  const site = await open(args.includes('live') ? 'live' : '');
  const all = [[390, false, false], [320, true, false], [320, false, true], [390, true, true]], one = process.env.CASE;      // CASE=0 to 3: only that one
  const look = async ([width, he, calm]) => {
    const name = `${width} ${he ? 'Hebrew' : 'English'}${calm ? ', reduce motion' : ''}`, file = name.replace(/\W+/g, '-');
    const p = await site.page({ viewport: { width, height: width < 390 ? 568 : 780 }, deviceScaleFactor: out ? 2 : 1, isMobile: true, hasTouch: true, reducedMotion: calm ? 'reduce' : 'no-preference' }, { at: '', voice: false });
    if (!out) { await discs(p, site.url); await p.reload(); await p.waitForFunction(() => globalThis.app); }      // without OUTDIR each piece is a disc, as in flash.cjs: else one picture takes a second here and no flash fits in the sentence
    if (he) await p.click('#lang'); await p.click('#choose'); await p.waitForSelector('#list button');
    const back = () => p.evaluate(() => { const r = document.getElementById('bankBack').getBoundingClientRect(), e = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2); return { y: Math.round(r.y), h: r.height, seen: e?.id === 'bankBack', in: r.left >= 0 && r.right <= innerWidth && document.documentElement.scrollWidth <= innerWidth, over: r.bottom <= document.querySelector('#list button').getBoundingClientRect().top, moved: scrollY }; });
    const a = await back(); if (out) await p.screenshot({ path: `${out}/list-${file}-top.png` });
    await p.evaluate(() => scrollTo(0, document.documentElement.scrollHeight)); await p.waitForTimeout(200); const b = await back(); if (out) await p.screenshot({ path: `${out}/list-${file}-end.png` });
    ok(a.seen && a.over && a.in && a.h >= 44, `${name}: Back is above the list ${JSON.stringify(a)}`); ok(b.moved > 50 && b.seen && b.y >= 0 && b.in, `${name}: and it stays at the end of the list ${JSON.stringify(b)}`);
    // Step 1
    await p.evaluate(() => scrollTo(0, 0)); await p.click('#list button'); await p.waitForFunction(() => globalThis.app && app.steps.length);
    const at = await p.evaluate(() => app.steps.findIndex(s => s.title === 'The goal of Step 1')); if (at < 0) { ok(false, `${name}: no page "The goal of Step 1"`); await p.close(); return; }
    await p.evaluate(async ([i, slow]) => { const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), P = Drawing.prototype, { show, mix } = P, sub = document.getElementById('subtitle'); window.seen = []; const cyan = () => (app.drawing.last?.[1] || []).filter(m => m.colour === 'cyan').length;
      P.show = function (c, m = [], t) { const r = show.call(this, c, m, t); if (this === app.drawing) seen.push([sub.textContent, m.filter(x => x.colour === 'cyan').length, null]); return r; }; P.mix = function (x, y, f) { mix.call(this, x, y, f); if (this === app.drawing) seen.push([sub.textContent, 8, f]); }; if (slow) Object.assign(app.PACE, { sentence: 14000, longest: 20000, flash: 6000 }); app.go(i); }, [at, !!out]);
    const shots = async () => { if (!out) return; for (const [part, f] of [['pale', x => x !== null && x < .3], ['strong', x => x === null || x > .9]]) { if (calm && part === 'pale') continue; for (let k = 0; k < 150 && !f(await p.evaluate(() => seen.at(-1)?.[1] === 8 ? seen.at(-1)[2] : .5)); k++) await p.waitForTimeout(40); await p.screenshot({ path: `${out}/step1-${file}-${part}.png` }); } };
    await p.waitForFunction(() => seen.some(s => s[1] === 8), null, { timeout: 30000 }).catch(() => {}); await shots();
    await p.waitForFunction(() => { const first = seen.find(s => s[1] === 8)?.[0]; return first && seen.some((s, i) => s[0] !== first && s[1] === 0 && i > seen.findIndex(x => x[1] === 8)); }, null, { timeout: 40000 }).catch(() => {});
    const r = await p.evaluate(() => { const l = seen.filter(s => s[1] === 8), first = l[0]?.[0], f = l.filter(s => s[2] !== null).map(s => s[2]); let n = 0; for (let j = 2; j < f.length; j++) if (f[j - 1] < f[j - 2] && f[j - 1] <= f[j] && f[j - 1] < .5) n++; return { text: first, flashes: n, mixes: f.length, values: f.slice(0, 12).map(x => +x.toFixed(2)), last: seen.at(-1) }; });
    ok(r.text && (he ? /8 פינות/ : /same 8 corners/).test(r.text), `${name}: the 8 corners are cyan at "${r.text}"`);
    ok(calm ? r.mixes === 0 : r.flashes >= (out ? 1 : 2), `${name}: ${calm ? 'they stand still' : 'they flash'} (${r.flashes} times, ${r.mixes} pictures: ${r.values})`); ok(r.last?.[1] === 0, `${name}: the cyan is gone when the next sentence has come`);
    await p.close();
  };
  const mine = one ? [all[one]] : all; for (let k = 0; k < mine.length; k += 2) await Promise.all(mine.slice(k, k + 2).map(look));      // two at once: more is too much for a small computer
  await site.close?.(); console.log(bad ? `${bad} BAD` : 'all ok'); process.exit(bad ? 1 : 0);
})();
