// "Play with the cube" (#279), to find the reason when apps/beginner-3x3/test/play.cjs complains; it prints, it doesn't judge:
//   picture: how far the cube of the guiding differs (0 to 255) after the pencil and Back, and after a move and "No". 1 is only the noise of the drawing
//   link:    the events and the address when a link (LINK, as '#ready=c06&step=5') is opened while the page is open. c06 has no Step 6 in Beginner
//   head:    the middle of the title, "Solve it" and "Back" on the page: they stand in one line
// NODE_PATH=$(npm root -g) node tools/beginner-3x3/app_test/play_probe.cjs [live] [LINK]
const { open, ready } = require('../../../apps/beginner-3x3/test/site.cjs'), args = process.argv.slice(2), link = args.find(a => a[0] === '#') || '#ready=c06&step=5';
(async () => {
  const s = await open(args.includes('live') ? 'live' : undefined), look = { viewport: { width: 390, height: 760 }, hasTouch: true, isMobile: true, deviceScaleFactor: 1, reducedMotion: 'reduce' };
  const p = await s.page('', look); await ready(p, 2); await p.click('#sound'); await p.waitForFunction(() => document.getElementById('pause').getAttribute('aria-label') === 'Repeat', null, { timeout: 20000 });
  const take = () => p.evaluate(() => { const c = document.getElementById('cube'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data, was = window.was ||= d; return d.reduce((m, v, i) => Math.max(m, Math.abs(v - was[i])), 0); }); await take();
  await p.click('#playBtn'); await p.click('#play .back'); await p.waitForTimeout(300); console.log('picture, the pencil and Back:', await take());
  await p.click('#playBtn'); await p.evaluate(() => [...document.querySelectorAll('#play .moves button')].find(b => b.textContent === 'D').click()); await p.click('#play .back'); await p.click('#playedNo'); await p.waitForTimeout(300); console.log('picture, a move and No:', await take());
  const q = await s.page('', look); await ready(q, 5); await q.click('#sound'); await q.click('#playBtn'); q.on('console', m => console.log('link,', m.text()));
  await q.evaluate(l => { for (const t of ['popstate', 'hashchange']) addEventListener(t, () => console.log(t, location.hash.slice(0, 40))); location.hash = l; }, link); await q.waitForTimeout(1500);
  console.log('link, now:', await q.evaluate(() => [location.hash.slice(0, 40), document.getElementById('play').hidden ? 'shut' : 'open', document.getElementById('where').textContent].join(' | ')));
  const r = await s.page('', look); await r.click('#turnIt'); console.log('head:', await r.evaluate(() => ['h2', '.solve', '.back'].map(c => { const b = document.querySelector('#play ' + c).getBoundingClientRect(); return `${c} ${((b.top + b.bottom) / 2).toFixed(1)}`; }).join(', ')));
  console.log('errors:', [...p.errors, ...q.errors, ...r.errors]); await s.close();
})().catch(e => { console.error(e.message); process.exit(1); });
