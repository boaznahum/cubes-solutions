/* Pictures of the live Polaris app, guide and cheat sheet on a phone, to look at during a check of the cube (how-to-create-a-cube/CHECK-A-CUBE.md).
 * Run:  NODE_PATH=$(npm root -g) node tools/polaris-cube/check_shots.cjs OUT_DIR [app] [guide]     without a part: both. OUT_DIR is outside git.
 * app: the first screen, the ready cubes (top and scrolled), each step and a lesson, with the buttons that are seen. guide: the whole page and the sheet, headings, overflow, errors. */
const { chromium, devices } = require('playwright'), fs = require('fs'), path = require('path');
const { open } = require('../../apps/polaris-cube/test/site.cjs');
const [out, ...parts] = process.argv.slice(2), want = p => !parts.length || parts.includes(p), at = n => path.join(out, n + '.png');
if (!out) { console.log('usage: node check_shots.cjs OUT_DIR [app] [guide]'); process.exit(1); }
fs.mkdirSync(out, { recursive: true });
const seen = p => p.evaluate(() => [...document.querySelectorAll('button,a')].filter(e => e.offsetParent).map(e => (e.id || '') + ':' + (e.textContent.trim() || e.getAttribute('aria-label') || '').slice(0, 30)).join(' | '));
async function app() {
  const s = await open('live');
  let p = await s.page(undefined, { at: '' }); await p.waitForTimeout(1500); await p.screenshot({ path: at('first') }); console.log('first:', await seen(p));
  await p.click('#choose'); await p.waitForTimeout(1500); await p.screenshot({ path: at('ready') }); await p.mouse.wheel(0, 3000); await p.waitForTimeout(500); await p.screenshot({ path: at('ready-end') }); console.log('ready:', await seen(p));
  for (const [name, hash] of [['step1', '#ready=p08&step=1.1'], ['step2', '#ready=p08&step=2.1'], ['step3', '#ready=p08&step=3.1'], ['moves', '#learn=moves&step=R']]) {
    p = await s.page(undefined, { at: hash }); await p.waitForTimeout(3000);
    for (let i = 1; i <= 2; i++) {
      await p.screenshot({ path: at(`${name}-${i}`) }); console.log(`${name}-${i}:`, (await p.innerText('body')).replace(/\n+/g, ' / ').slice(0, 300));
      if (await p.locator('#skipIntro').isVisible()) await p.click('#skipIntro'); else await p.click('#next').catch(() => {}); await p.waitForTimeout(3500);
    }
    if (p.errors.length) console.log(name, 'errors:', p.errors);
  }
  await s.close();
}
async function guide() {
  const b = await chromium.launch(), p = await (await b.newContext({ ...devices['iPhone 13'], deviceScaleFactor: 1 })).newPage(), errors = [];
  p.on('pageerror', e => errors.push(e.message)); p.on('response', r => { if (r.status() >= 400) errors.push(r.status() + ' ' + r.url()); });
  for (const [name, url] of [['guide', 'guides/polaris-cube/'], ['sheet', 'guides/polaris-cube/cheat-sheet.html']]) {
    await p.goto('https://boaznahum.github.io/cubes-solutions/' + url);
    await p.evaluate(async () => { for (const i of document.images) i.loading = 'eager'; await Promise.all([...document.images].map(i => i.decode().catch(() => 1))); });
    console.log(name, 'height', await p.evaluate(() => document.body.scrollHeight), 'overflow', await p.evaluate(() => document.documentElement.scrollWidth - innerWidth));
    console.log(await p.evaluate(() => [...document.querySelectorAll('h2,h3')].map(e => e.tagName + ' ' + e.textContent.trim()).join('\n')));
    await p.screenshot({ path: at(name), fullPage: true });
  }
  console.log('errors:', errors.slice(0, 5)); await b.close();
}
(async () => { if (want('app')) await app(); if (want('guide')) await guide(); })();
