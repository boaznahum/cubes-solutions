// A slow phone or a slow line (#230): the list of the ready cubes, cubes.json, doesn't arrive. A new mixed cube needs nothing of it: within 6 seconds its first page has a title and words, not only buttons.
//   NODE_PATH=$(npm root -g) node apps/shared/test/_slow.cjs APP [live]
const [app, where] = process.argv.slice(2), own = require('./_site.cjs')(app, true);
(async () => {
  const s = await own.open(where === 'live' ? 'live' : undefined), p = await s.page('', { viewport: { width: 390, height: 664 }, hasTouch: true, isMobile: true }); await p.route('**/cubes.json*', () => {});
  await p.click('#scramble'); await p.click('#mixGo'); await p.waitForSelector('#guide:not([hidden])', { timeout: 20000 }).catch(() => {});
  const words = () => p.evaluate(() => { const g = document.getElementById('guide'), c = g.cloneNode(true); c.querySelectorAll('button, [hidden]').forEach(e => e.remove()); return g.hidden ? '' : c.textContent.replace(/\s+/g, ' ').trim(); });
  let t = ''; for (const end = Date.now() + 6000; Date.now() < end && t.length < 20;) { t = await words(); await p.waitForTimeout(100); }
  const ok = t.length >= 20 && !p.errors.length; console.log(ok ? `ok: ${app}: "${t.slice(0, 70)}"` : `WRONG: ${app}: a new cube waits for the list of the ready cubes, its page says only "${t}" ${p.errors}`); await s.close(); process.exit(ok ? 0 : 1);
})().catch(e => { console.log(`WRONG: ${app}: ${e.message.split('\n')[0]}`); process.exit(1); });
