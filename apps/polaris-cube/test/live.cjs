// A short look at the page on the site, on four screens: does it open, is nothing wider than the screen or below it, does the cube do what the buttons say, does it survive quick taps, does it open again?
//   NODE_PATH=$(npm root -g) node test/live.cjs [here] [OUTDIR]      here: this checkout and not the site. OUTDIR: for pictures
const { devices } = require('playwright'), path = require('path'), { open, rest, state, press, quick } = require('./site.cjs'), args = process.argv.slice(2), here = args.includes('here'), out = args.find(a => a !== 'here');
const SCREENS = { 'iPhone 13': devices['iPhone 13'], 'small, dark': { ...devices['iPhone SE'], colorScheme: 'dark' }, 'on its side': devices['iPhone 13 landscape'], computer: { viewport: { width: 1280, height: 800 } } };
const BACK = { turn: 'turnBack', turnBack: 'turn', twist: 'twistBack', twistBack: 'twist' }, NAME = { turn: 'URF', turnBack: "URF'", twist: 'urf', twistBack: "urf'" };
(async () => {
  const site = await open(here ? '' : 'live'); let bad = 0; console.log(site.url);
  for (const [name, look] of Object.entries(SCREENS)) {
    const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${name}: ${what}`); if (!is) bad++; };
    try {
      const p = await site.page(look), shot = k => out && p.screenshot({ path: path.join(out, `${name.replace(/\W+/g, '-')}-${k}.png`) });
      const fits = () => p.evaluate(() => { const w = document.documentElement.scrollWidth > innerWidth + 1, low = [...document.querySelectorAll('#cube, #say, #buttons button')].filter(e => { const r = e.getBoundingClientRect(); return r.bottom > innerHeight + 1 || r.right > innerWidth + 1 || r.left < -1; }).map(e => e.id); return { good: !w && !low.length, cube: Math.round(document.getElementById('cube').getBoundingClientRect().height), low }; });
      let f = await fits(); ok(f.good && f.cube > 150, `closed: all on one screen, the cube ${f.cube} px ${f.low}`); await shot(1);
      const first = await state(p); await p.click('#all'); await rest(p); f = await fits(); ok((await state(p)).open && f.good, `the corners are twisted, still all on one screen ${f.low}`); await shot(2);
      const list = ['turnBack', 'twist', 'turn', 'twistBack', 'turn', 'turn', 'twistBack', 'turnBack']; await quick(p, ...list); let s = await state(p); ok(s.moves === list.map(i => NAME[i]).join(' '), `eight taps, eight moves: ${s.moves}`); await shot(3);
      await quick(p, ...Array(list.length + 1).fill('undo')); s = await state(p); ok(s.pose === first.pose && !s.open, 'all undone: the solved cube');
      const many = Array.from({ length: 60 }, (_, i) => Object.keys(BACK)[i * 7 % 4]); await quick(p, 'all', ...many, ...[...many].reverse().map(i => BACK[i]), 'all'); s = await state(p); ok(s.moves.split(' ').length === 120 + 2 * list.length && s.pose === first.pose, 'after 120 quick taps, there and back, it is the solved cube again');
      await press(p, 'scramble'); await rest(p); s = await state(p); ok(s.open && s.moves.split(' ').length >= 20 && s.pose !== first.pose, 'Scramble mixes it');
      const again = async () => { await p.reload(); await p.waitForFunction(() => globalThis.polaris && document.querySelector('#say').innerText, null, { timeout: 60000 }); }; await quick(p, 'turn'); s = await state(p); await again(); const now = await state(p); ok(now.pose === s.pose && now.moves === s.moves && await p.isEnabled('#undo'), 'a reload keeps the cube');
      await press(p, 'reset'); await rest(p); ok((await state(p)).pose === first.pose, 'Reset');
      await again(); ok(await p.isVisible('#cube') && await p.isEnabled('#all') && (await state(p)).pose === first.pose, 'a reload after Reset: the solved cube');
      ok(!p.errors.length, `no error ${p.errors.join('; ')}`); await p.context().close();
    } catch (e) { ok(false, e.message.split('\n')[0]); }
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
