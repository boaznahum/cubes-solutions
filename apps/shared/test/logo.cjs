// The logo of an app (#214): a circle of 28 px at the top left, in English and in Hebrew, on four screens. It touches nothing and moves nothing down, and while guiding it isn't there.
//   NODE_PATH=$(npm root -g) node apps/shared/test/logo.cjs APP [OUTDIR for pictures]
const { chromium } = require('playwright'), path = require('path'), { serve } = require('./cubes.cjs'), [app, out] = process.argv.slice(2); if (!app) { console.error('APP is missing'); process.exit(2); }
(async () => {
  const s = await serve(path.join(__dirname, '../../..')), b = await chromium.launch(), wrong = [];
  for (const [w, h] of [[320, 568], [390, 664], [844, 390], [1200, 800]]) for (const he of [false, true]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 }), where = `${w}x${h}${he ? ', Hebrew' : ''}`; p.on('pageerror', e => wrong.push(`${where}: ${e.message}`));
    const url = `http://localhost:${s.address().port}/apps/${app}/`; if (app === 'polaris-cube') await require('../../polaris-cube/test/site.cjs').discs(p, url);      // without a graphics card its pictures take too long
    await p.goto(url); await p.waitForLoadState('networkidle'); if (he) { await p.click('#lang'); await p.waitForTimeout(400); }
    const look = () => p.evaluate(() => {
      const bad = [], l = document.getElementById('logo'), box = e => e.getBoundingClientRect(), q = box(l); if (!q.width) return ['it is not there'];
      const main = box(document.querySelector('.crumb')); if (!l.complete || !l.naturalWidth) bad.push('the picture is missing'); if (Math.round(q.width) !== 28 || Math.round(q.height) !== 28) bad.push(`${q.width} x ${q.height}`); if (Math.abs(q.left - main.left) > 1) bad.push(`not at the left: ${q.left}, the line begins at ${main.left}`);
      for (const e of document.querySelectorAll('.crumb svg, #version, .crumb .link, h1')) { const o = box(e); if (o.width && o.left < q.right + 3 && o.right > q.left && o.top < q.bottom && o.bottom > q.top) bad.push(`it touches ${e.id || e.tagName}`); if (o.width && !e.closest('h1') && o.left < q.left) bad.push(`${e.id || e.tagName} is left of it`); }
      const b = document.getElementById('menuBtn'), m = box(b); if (!b.contains(document.elementFromPoint((m.left + m.right) / 2, (m.top + m.bottom) / 2))) bad.push("a tap doesn't reach the menu"); if (document.documentElement.scrollWidth > innerWidth) bad.push('wider than the screen');
      const title = document.querySelector('h1'), y = box(title).top; l.style.display = 'none'; if (Math.abs(box(title).top - y) > .5) bad.push('it moves the title'); l.style.display = ''; return bad;
    });
    wrong.push(...(await look()).map(t => `${where}: ${t}`)); if (out) await p.screenshot({ path: path.join(out, `${app}-${w}${he ? '-he' : ''}.png`), clip: { x: 0, y: 0, width: Math.min(w, 420), height: 200 } });
    if (w < 1000) { await p.click('#choose'); await p.locator('#list button').first().click(); await p.waitForFunction(() => !document.getElementById('guide').hidden); if (await p.evaluate(() => document.getElementById('logo').getBoundingClientRect().width)) wrong.push(`${where}: it is there while guiding`); }
    await p.close();
  }
  console.log(wrong.length ? wrong.map(t => 'WRONG: ' + t).join('\n') : `ok: ${app}: the logo at the top left, four screens, both languages, nothing touched or moved`); await b.close(); s.close(); process.exit(wrong.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
