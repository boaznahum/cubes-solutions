// After a push: the row of buttons on the live site, in every app: the newest version, a ready cube, Next twice, Back once, no error, no missing file.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/live_buttons.cjs [APP ...]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), apps = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const app of apps.length ? apps : ['2x2', 'beginner-3x3', 'skewb', 'bandaged-5x5-step2', 'polaris-cube']) {
    const p = await b.newPage({ viewport: { width: 390, height: 664 }, hasTouch: true, isMobile: true }), wrong = [], base = 'https://boaznahum.github.io/cubes-solutions/'; p.on('pageerror', e => wrong.push(e.message)); p.on('response', r => { if (r.status() >= 400) wrong.push(`${r.status()} ${r.url()}`); });
    if (app === 'polaris-cube') await require('../../apps/polaris-cube/test/site.cjs').discs(p, `${base}apps/${app}/`);
    await p.goto(`${base}apps/${app}/`); await p.waitForFunction(() => document.getElementById('version').textContent, null, { timeout: 60000 }); const version = await p.textContent('#version');
    await p.click('#sound', { timeout: 1500 }).catch(() => {}); await p.click('#choose', { timeout: 60000 }).catch(e => wrong.push(e.message.split('\n')[0])); await p.locator('#list button').first().click(); await p.waitForFunction(() => !document.getElementById('guide').hidden, null, { timeout: 60000 });
    const buttons = () => p.evaluate(() => [...document.querySelectorAll('#bar button')].filter(e => e.getClientRects().length).map(e => `${e.id}${e.disabled ? '-' : '+'}`).join(' ')), text = () => p.evaluate(() => `${document.getElementById('title').textContent} | ${document.getElementById('rolled')?.textContent}`), seen = [await text()];
    for (const id of ['next', 'next', 'back']) { await p.waitForFunction(i => { const e = document.getElementById(i); return e && !e.disabled; }, id, { timeout: 60000 }); await p.click('#' + id); await p.waitForTimeout(3500); seen.push(await text()); }
    if (new Set(seen).size < 2) wrong.push('Next does nothing'); console.log(`${wrong.length ? 'WRONG' : 'ok'}: ${app} ${version}: ${await buttons()}${wrong.length ? ': ' + wrong.join('; ') : ''}`); bad += !!wrong.length; await p.close();
  }
  await b.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
