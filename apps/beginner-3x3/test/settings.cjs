// The signs on the page and their switch (#266, #272): on at first, explained once, off at once by "Settings" in the menu and after a reload, and then not explained; the page waits behind the menu.
//   NODE_PATH=$(npm root -g) node test/settings.cjs [live] [OUTDIR for pictures]
const { open } = require('./site.cjs'), { devices } = require('playwright'), path = require('path'), args = process.argv.slice(2), out = args.find(a => a !== 'live');
(async () => {
  const site = await open(args.includes('live') ? 'live' : ''); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  /** How many pixels of the cube are as green as the tick or as red as the cross. */
  const signs = p => p.evaluate(() => { const e = document.getElementById('cube'), d = e.getContext('2d').getImageData(0, 0, e.width, e.height).data; let n = 0; for (let i = 0; i < d.length; i += 4) if (Math.hypot(d[i] - 20, d[i + 1] - 131, d[i + 2] - 59) < 6 || Math.hypot(d[i] - 196, d[i + 1] - 22, d[i + 2] - 28) < 6) n++; return n; });
  const at = async (p, hash) => { await p.evaluate(h => { location.hash = h; }, hash); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(900); await p.click('#pause'); await p.waitForTimeout(150); }, flip = async p => { await p.click('#menuBtn'); await p.click('#menu [data-part=settings]'); await p.click('#menu [data-set=signs]'); await p.keyboard.press('Escape'); await p.waitForTimeout(400); };
  const said = (p, t) => p.evaluate(async () => { const $ = id => document.getElementById(id), l = new Set(); for (let i = 0; i < 700; i++) { l.add($('subtitle').textContent); if ($('next').classList.contains('calls')) break; await new Promise(r => setTimeout(r, 20)); } return [...l].join(' '); });
  await Promise.all([[390, 664, 'en'], [320, 568, 'he'], [740, 340, 'en']].map(async ([width, height, lang]) => { const p = await site.page('', { ...devices['iPhone 13'], viewport: { width, height }, deviceScaleFactor: 2 }), name = `${width} ${lang}`, shot = k => out && p.screenshot({ path: path.join(out, `signs-${width}-${k}.png`) });
    try {
      if (lang === 'he') await p.click('#lang'); await at(p, '#ready=c06&step=3'); ok(!await signs(p), `${name}: no signs in Step 3`);
      for (const [k, step] of [['4a', '4a.1'], ['4b', '4b.2'], ['5', '5'], ['6', '6.1']]) { await at(p, `#ready=${k === '6' ? 'c07' : 'c06'}&step=${step}`); ok(await signs(p) > 40, `${name}: signs in Step ${k}`); await shot(k); }
      await flip(p); ok(!await signs(p), `${name}: off at once`); await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(900); ok(!await signs(p), `${name}: off after a reload`); await flip(p); ok(await signs(p) > 40, `${name}: on again`);
      if (width === 390) { await p.click('#sound'); await p.evaluate(() => { location.hash = '#ready=c06&step=4a'; }); await p.waitForTimeout(500); ok(/a tick is right/.test(await said(p)), `${name}: Step 4 explains them`); await flip(p); await p.evaluate(() => { location.hash = '#ready=c06&step=4'; }); await p.waitForTimeout(500); ok(!/a tick is right/.test(await said(p)), `${name}: off: not explained`); }
      ok(!p.errors.length, `${name}: no error ${p.errors.join(' ')}`);
    } catch (e) { ok(false, `${name}: ${e.message.split('\n')[0]}`); } }));
  await site.close(); console.log(bad ? `${bad} WRONG` : 'all right'); process.exit(bad ? 1 : 0);
})();
