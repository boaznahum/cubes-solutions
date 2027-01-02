// Pictures for the design of free play, from the real 3x3 app with a few words and an icon put in:  node tools/designer/free-play/mock.cjs OUT.png [width height]
//   python3 -m http.server 8123 &      in the root of the repository; end it afterwards
// Left: the pencil in the guiding. Right: the page after Back, when the cube was changed; its frame is the screen of "I'm lost".
const { chromium } = require('playwright'), [out, w = 390, h = 760] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] }), p = await (await b.newContext({ viewport: { width: +w, height: +h }, deviceScaleFactor: 2, hasTouch: true, isMobile: true })).newPage();
  await p.goto('http://localhost:8123/apps/beginner-3x3/index.html#ready=c06&step=3.2'); await p.waitForFunction(() => document.querySelector('#guide:not([hidden]) #title, #guide:not([hidden]) h2')); await p.waitForTimeout(2500);
  await p.evaluate(() => { const t = document.querySelector('#guide h2'), i = document.createElement('button'); i.setAttribute('aria-label', 'Play with the cube'); i.innerHTML = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20l1-4.5L16.5 4 20 7.5 8.5 19zM14 6.5l3.5 3.5"/></svg>'; i.style.cssText = 'float:right;width:44px;height:44px;min-height:44px;padding:0;margin:-8px 0;color:var(--accent);display:grid;place-items:center'; t.prepend(i); });
  const one = await p.screenshot(); await p.evaluate(() => { document.getElementById('lostBtn').click(); });
  await p.waitForTimeout(800); await p.evaluate(() => { const $ = i => document.getElementById(i), s = $('lost'), h = s.querySelector('h1, h2, .lead'); if (h) h.textContent = 'You changed the cube. Steps 1 and 2 are done, we go on with Step 3.'; $('lostWhen').textContent = 'Does your cube look like this now?'; $('lostYes').textContent = 'Yes, go on'; $('lostNo').textContent = 'No, as it was before'; $('lostNo').disabled = false; $('lostBack').textContent = 'Play on'; $('lostPhotos').hidden = true; s.querySelectorAll('p').forEach(e => { if (!e.id) e.hidden = true; }); });
  const two = await p.screenshot(), q = await b.newPage({ viewport: { width: 2 * w + 10, height: +h } });
  await q.setContent(`<body style="margin:0;background:#888;display:flex;gap:10px">${[one, two].map(i => `<img width="${w}" src="data:image/png;base64,${i.toString('base64')}">`).join('')}`); await q.screenshot({ path: out }); await b.close();
})();
