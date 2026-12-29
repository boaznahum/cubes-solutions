// Do the buttons under the drawing work exactly as before? For code of the guiding that only moves (#140). In two checkouts the same reader taps at random, at every moment: in the middle of a sentence, of a turn, of a break, on Pause, behind the menu.
// After each tap and each wait: the page, the words, and how every button looks. The clock is not the computer's: time goes on only when the test says so, never while a file is loading, and each clip of the voice takes the same time.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/same_buttons.cjs OLD_CHECKOUT [APP ...] [--readers 6] [--taps 60]
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../apps/shared/test/cubes.cjs');
const args = process.argv.slice(2), take = (name, plain) => { const i = args.indexOf(name); return i < 0 ? plain : +args.splice(i, 2)[1]; }, READERS = take('--readers', 6), TAPS = take('--taps', 60), [old, ...only] = args;
if (!old) { console.error('OLD_CHECKOUT is missing'); process.exit(2); }
const ROOTS = { old: path.resolve(old), new: path.join(__dirname, '../..') }, APPS = only.length ? only : ['beginner-3x3', '2x2', 'skewb', 'bandaged-5x5-step2', 'polaris-cube'];
const TAP = ['next', 'next', 'next', 'fast', 'fast', 'pause', 'pause', 'pause', 'first', 'back', 'skip', 'skip', 'auto', 'speed', 'sound', 'lang', 'menu', 'guide', 'way', 'lost'], WAIT = [0, 30, 100, 300, 700, 1500, 1900, 2600, 6000];
/** The same numbers for the same reader, in both versions. */
const dice = seed => () => { seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
/** One reader in one version: what they saw, line by line. */
async function read(b, url, app, seed) {
  const c = await b.newContext({ viewport: { width: 390, height: 664 } }), p = await c.newPage(), seen = [], roll = dice(seed * 7919 + 1); p.on('pageerror', e => seen.push('ERROR ' + e.message));
  if (app === 'polaris-cube') await require('../../apps/polaris-cube/test/site.cjs').discs(p, url);      // without a graphics card a picture of it takes a second
  await p.clock.install({ time: 1.7e12 });
  await p.addInitScript(() => {
    window.requestAnimationFrame = f => setTimeout(() => f(performance.now()), 90); window.cancelAnimationFrame = i => clearTimeout(i);      // few pictures: they are not compared here
    const real = MessageChannel, load = window.fetch; let loads = 0; window.fetch = (...l) => { loads++; return load(...l).finally(() => { loads--; }); };
    window.calm = async () => { for (let n = 0; n < 6; n = loads ? 0 : n + 1) await new Promise(r => { const c = new real(); c.port1.onmessage = r; c.port2.postMessage(0); }); };      // nothing is loading, and everything that waited for it has gone on
    const M = HTMLMediaElement.prototype, runs = new WeakMap(), quiet = a => { clearTimeout(runs.get(a)); runs.delete(a); };
    M.play = function () { quiet(this); this.dispatchEvent(new Event('playing')); runs.set(this, setTimeout(() => { runs.delete(this); this.dispatchEvent(new Event('ended')); }, 1300)); return Promise.resolve(); };
    M.pause = function () { quiet(this); }; M.load = function () {};
    Object.defineProperty(M, 'paused', { get() { return !runs.has(this); } }); Object.defineProperty(M, 'ended', { get() { return false; } });
  });
  const calm = () => p.evaluate(() => window.calm()), run = async ms => { await calm(); await p.clock.runFor(1); await calm(); if (ms > 1) await p.clock.runFor(ms - 1); await calm(); }, look = () => p.evaluate(() => {
    const $ = id => document.getElementById(id), b = e => e && [e.id, e.disabled ? 'off' : 'on', e.hidden ? 'hidden' : '', [...e.classList].sort().join('.'), e.title, e.ariaLabel, e.getAttribute('aria-pressed'), e.querySelector('path')?.getAttribute('d')?.length, e.textContent.trim()].join(',');
    return [location.hash.replace(/^(#cube=[^;]*;)[^;]*/, '$1'), $('title')?.textContent, $('part')?.textContent, $('where')?.textContent, $('subtitle')?.textContent, ['guide', 'lost', 'photos', 'begin'].filter(i => $(i) && !$(i).hidden).join(), ...['first', 'back', 'pause', 'next', 'fast', 'skip', 'auto', 'speed', 'sound'].map(i => b($(i)))].join(' | ');
  });
  await p.goto(url); await p.waitForLoadState('networkidle'); await p.clock.pauseAt(1.7e12 + 36e5); await run(500);      // from here on it stands still; before that it goes on by itself
  await p.evaluate(() => document.getElementById('choose').click()); for (let i = 0; i < 40 && !await p.locator('#list button').count(); i++) await run(100);
  await p.evaluate(n => { const l = document.querySelectorAll('#list button'); l[n % l.length].click(); }, seed); await run(300); if (seed % 2) await p.evaluate(() => document.getElementById('sound').click());
  for (let i = 0; i < TAPS; i++) {
    const what = TAP[Math.floor(roll() * TAP.length)], ms = WAIT[Math.floor(roll() * WAIT.length)], rare = roll(); if (['sound', 'lang', 'menu', 'guide', 'way', 'lost'].includes(what) && rare > .5) continue;
    await p.evaluate(([what, rare]) => {
      const $ = id => document.getElementById(id), tap = e => e && !e.closest('[hidden]') && e.click();
      if (what === 'menu') tap($('menuBtn')); else if (what === 'way') tap([...document.querySelectorAll('[data-way]')][rare < .25 ? 0 : 1]);
      else if (what === 'guide') { Object.defineProperty(document, 'hidden', { configurable: true, get: () => !window.back }); document.dispatchEvent(new Event('visibilitychange')); window.back = true; document.dispatchEvent(new Event('visibilitychange')); window.back = false; Object.defineProperty(document, 'hidden', { configurable: true, get: () => false }); }      // the phone is locked, and open again
      else if (what === 'lost') tap($('lost').hidden ? $('lostBtn') : $('lostYes'));      // and again: this is how my cube looks
      else tap($(what));
    }, [what, rare]); await calm();
    if (what === 'menu') { await run(ms); seen.push(`${i} menu open ${ms}: ${await look()}`); await p.evaluate(() => { const m = document.getElementById('menu'); if (m && !m.hidden) (m.querySelector('.m-x, [aria-label=Close], [aria-label="סגירה"]') || document.getElementById('menuBtn')).click(); }); await p.keyboard.press('Escape'); }
    seen.push(`${i} ${what} at once: ${await look()}`); await run(ms); seen.push(`${i} ${what} +${ms}: ${await look()}`);
  }
  await c.close(); return seen;
}
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const app of APPS) {
    const sites = {}; for (const [k, r] of Object.entries(ROOTS)) sites[k] = await serve(r); let moments = 0, wrong = 0; const pages = new Set();
    for (let seed = 0; seed < READERS; seed++) {
      const [x, y] = await Promise.all(['old', 'new'].map(k => read(b, `http://localhost:${sites[k].address().port}/apps/${app}/`, app, seed).catch(e => ['ERROR ' + e.message]))), at = x.findIndex((l, i) => l !== y[i]), error = [...x, ...y].find(l => l.startsWith('ERROR'));
      moments += x.length; for (const l of x) pages.add(/#cube=[^;]*;[^;]*;(\d+)/.exec(l)?.[1]); if (at < 0 && x.length === y.length && !error) continue;
      wrong++; bad++; const from = at < 0 ? 0 : [...x[at]].findIndex((q, i) => q !== y[at]?.[i]); console.log(`WRONG: ${app}, reader ${seed}, moment ${at} of ${x.length}: ${error || ''}\n  before: ${String(x[at - 1]).slice(0, 160)}\n  old: ${String(x[at]).slice(0, 60)} ...${String(x[at]).slice(Math.max(0, from - 60), from + 160)}\n  new: ...${String(y[at]).slice(Math.max(0, from - 60), from + 160)}`);
    }
    if (!wrong) console.log(`ok: ${app}: ${READERS} readers, ${moments} moments on ${pages.size} different pages, every button the same`); for (const s of Object.values(sites)) s.close();
  }
  await b.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
