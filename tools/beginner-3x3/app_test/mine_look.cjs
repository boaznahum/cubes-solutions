// "My cubes" with seven cubes: Back is at the top, above every cube, on the screen without scrolling, and it goes back (#204). Pictures of it.   NODE_PATH=$(npm root -g) node tools/beginner-3x3/app_test/mine_look.cjs OUTDIR [live]
const path = require('path'), { open } = require('../../../apps/beginner-3x3/test/site.cjs'), out = path.resolve(process.argv[2]); let bad = 0; const ok = (is, t) => { console.log(`${is ? 'ok' : 'WRONG'}: ${t}`); if (!is) bad++; };
require('fs').mkdirSync(out, { recursive: true });
(async () => {
  const s = await open(process.argv[3] === 'live' ? 'live' : '');
  const one = async ([w, h, he]) => {
    const p = await s.page('', { viewport: { width: w, height: h }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }); if (he) await p.click('#lang');
    for (let k = 0; k < 7; k++) { await p.click('#choose'); await p.locator('#list button').nth(k).click(); await p.waitForSelector('#guide:not([hidden])'); await p.goto(s.url); await p.waitForFunction(() => document.getElementById('mine').onclick); }
    await p.click('#mine'); await p.waitForSelector('#mineList .pick'); await p.waitForTimeout(400); await p.screenshot({ path: path.join(out, `mine-${w}${he ? '-he' : ''}.png`) });
    const r = await p.evaluate(() => { const q = e => e.getBoundingClientRect(), b = q(document.getElementById('mineBack')), l = q(document.querySelector('#mineList .pick')), t = q(document.querySelector('#library h2')); return { above: b.bottom <= l.top, seen: b.top >= 0 && b.bottom <= innerHeight, big: b.height >= 40 && b.width >= 44, apart: b.right <= t.left || t.right <= b.left, wide: document.documentElement.scrollWidth <= innerWidth, cubes: document.querySelectorAll('#mineList .pick').length, y: scrollY }; });
    ok(r.above && r.seen && r.big && r.apart && r.wide && r.cubes >= 5 && !r.y, `${w}${he ? ', Hebrew' : ''}: ${JSON.stringify(r)}`); await p.click('#mineBack'); ok(await p.isVisible('#photos'), 'Back goes to the first page'); await p.close();
  };
  const all = [[390, 780, false], [390, 780, true], [320, 568, false], [320, 568, true]]; await Promise.all([0, 1].map(async () => { for (let x; (x = all.shift());) await one(x); })); await s.close(); console.log(bad ? bad + ' wrong' : 'all right'); process.exit(bad ? 1 : 0);
})();
