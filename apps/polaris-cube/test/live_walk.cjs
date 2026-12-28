// The app on the site as a reader uses it: scramble, Start, Next to the end, a reload in the middle.   node test/live_walk.cjs DIR [address]   It ends on the page "The ... are done" with the link to the guide, or "Solved". Pictures in DIR; exit 1: something is wrong.
const { chromium, devices } = require('playwright');
const [dir, url = 'https://boaznahum.github.io/cubes-solutions/apps/polaris-cube/'] = process.argv.slice(2);
// The voice is on, as for a new reader: Next waits until the page is spoken, so a whole cube takes some minutes (after about 20 it gives up). >> is off only at the very end.
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ ...devices['iPhone 13'] }), p = await c.newPage(), bad = [];
  p.on('pageerror', e => bad.push('error: ' + e.message)); p.on('response', r => r.status() >= 400 && bad.push(r.status() + ' ' + r.url()));
  const button = t => p.locator('button:visible, [role=button]:visible').filter({ hasText: new RegExp('^\\s*' + t + '\\s*$') }).first(), title = () => p.evaluate(() => [...document.querySelectorAll('h1,h2')].filter(h => h.offsetParent).map(h => h.textContent.trim()).join(' / '));
  await p.goto(url + '?x=' + Date.now(), { waitUntil: 'networkidle' }); await p.screenshot({ path: dir + '/1.png' });
  await button('Scramble').click(); await p.waitForTimeout(2500); await p.screenshot({ path: dir + '/2.png' });
  await button('Start').click(); await p.waitForTimeout(3000);
  const seen = [await title()], end = async () => /are done|solved/i.test(seen.at(-1)) && await p.evaluate(() => document.getElementById('next').disabled && document.getElementById('fast').disabled); let again = false;
  for (let n = 0; n < 1000 && !(await end()); n++) {
    const next = button('Next'); if (await next.isEnabled()) await next.click(); await p.waitForTimeout(1200);
    const t = await title(); if (t !== seen.at(-1)) seen.push(t);
    if (!again && seen.length === 6) { again = true; await p.reload({ waitUntil: 'networkidle' }); await p.waitForTimeout(3000); const now = await title(); console.log(now === t ? 'ok    a reload goes on at: ' + t : (bad.push('reload'), 'WRONG after a reload: ' + t + ' -> ' + now)); await p.screenshot({ path: dir + '/3.png' }); }
  }
  console.log(seen.join(' > ')); if (!(await end())) bad.push('the end was not reached');
  await p.screenshot({ path: dir + '/4.png' }); console.log(bad.length ? 'WRONG: ' + bad.join('; ') : 'all right'); await b.close(); process.exit(bad.length ? 1 : 0);
})();
