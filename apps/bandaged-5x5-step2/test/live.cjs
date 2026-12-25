// The page on the site, on four screens: does it open, is nothing wider than the screen, do the buttons fit, does it survive quick taps, and three reloads with the cube at the same step?
//   NODE_PATH=$(npm root -g) node test/live.cjs [here | URL] [OUTDIR]      here: this checkout and not the site. OUTDIR: for pictures
const { devices } = require('playwright'), path = require('path'), { open, ready, next, kept } = require('./site.cjs'), args = process.argv.slice(2), here = args.includes('here'), url = args.find(a => /^https?:/.test(a)), out = args.find(a => a !== 'here' && a !== url);
const SCREENS = { 'iPhone 13': devices['iPhone 13'], 'small, dark': { ...devices['iPhone SE'], colorScheme: 'dark' }, 'on its side': devices['iPhone 13 landscape'], computer: { viewport: { width: 1280, height: 800 } } };
(async () => {
  const site = await open(here ? '' : url || 'live'); let bad = 0; console.log(site.url);
  await Promise.all(Object.entries(SCREENS).map(async ([name, look], n) => {
    const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${name}: ${what}`); if (!is) bad++; };
    try {
      const p = await site.page('', look), wide = () => p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1), shot = k => out && p.screenshot({ path: path.join(out, `${name.replace(/\W+/g, '-')}-${k}.png`) }), state = async () => { const k = await kept(p); return [k.at, (await p.textContent('#title')).trim(), p.url().split('#')[1]].join(' | '); };
      ok(await p.locator('#photos').isVisible() && !(await wide()), 'the first screen, not wider than the screen'); await shot(1);
      await ready(p, 3 + n); for (let k = 0; k < 4; k++) await next(p);
      const fit = await p.evaluate(() => { const c = document.getElementById('cube').getBoundingClientRect(), b = document.getElementById('bar').getBoundingClientRect(), s = document.getElementById('subtitle'); return { cube: Math.round(c.width), seen: b.bottom <= innerHeight + 1, cut: s.scrollHeight > s.clientHeight + 2 }; });
      ok(!(await wide()) && fit.cube > 120 && fit.seen && !fit.cut, `guiding: the cube ${fit.cube} px, the buttons on the screen: ${fit.seen}, the sentence whole: ${!fit.cut}`); await shot(2);
      await p.evaluate(async () => { for (let i = 0; i < 40; i++) { for (const x of ['next', 'pause', 'back', 'next', 'pause', 'next']) document.getElementById(x).click(); await new Promise(r => setTimeout(r, 15)); } }); await p.waitForTimeout(400);
      if (!(await kept(p)).at) await next(p); await p.click('#back'); const was = await state(); await next(p); ok(await state() !== was, 'after 240 quick taps Next still works');
      const now = await state(); let same = 0; for (let k = 0; k < 3; k++) { await p.reload(); await p.waitForSelector('#guide:not([hidden])', { timeout: 15000 }); await p.waitForTimeout(300); if (await state() === now && await p.locator('#next').isEnabled()) same++; }
      ok(same === 3, `three reloads: ${same} times the same cube at the same step, waiting for Next`);
      ok(!p.errors.length, `no error ${p.errors.join('; ')}`);
    } catch (e) { ok(false, e.message.split('\n')[0]); }
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
