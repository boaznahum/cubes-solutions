// Pages of the guiding side by side, as on a phone, to look at:   NODE_PATH=$(npm root -g) node test/pages_look.cjs OUT.png READY PAGE ... [he] [320x568]
// PAGE: 24 (its end), 24.0 (its start), 24.2 (after two turns), 24.2.5 (in the middle of the third). "list": only names all pages. a: the arrows of the page too (24.0a)
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../shared/test/cubes.cjs'), [, , OUT, ID, ...rest] = process.argv, he = rest.includes('he'), [W, H] = (rest.find(a => /^\d+x\d+$/.test(a)) || '390x664').split('x').map(Number);
(async () => {
  const s = await serve(path.join(__dirname, '../../..')), b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: W, height: H } })).newPage(); p.on('pageerror', e => console.log('WRONG', e.message));
  await p.route('**/src/app.js*', async r => { const a = await r.fetch(); await r.fulfill({ response: a, body: await a.text() + '\nwindow.app = { drawing, halt, inside, marksAt, steps: () => steps, to: (i, n) => { at = i; halt(n, n !== null); } };' }); });
  await p.goto(`http://localhost:${s.address().port}/apps/skewb/#ready=${ID}`); await p.waitForFunction(() => window.app?.steps().length > 1); if (he) await p.evaluate(() => document.getElementById('lang').click());
  if (rest.includes('list')) console.log((await p.evaluate(() => app.steps().map((x, i) => `${i + 1} ${x.stage}: ${x.title}${x.sum ? ` (${x.sum})` : ''} [${x.turn.join(' ')}]`))).join('\n'));
  const shots = []; for (const a of rest.filter(a => /^\d+(\.\d+)*a?$/.test(a))) {
    await p.evaluate(async a => {
      const arrows = a.endsWith('a'), [n, made, part] = a.replace('a', '').split('.'), load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), [{ drawn }, { spec }, { carried }] = await Promise.all(['arrows.js', 'cube.js', 'draw.js'].map(load)), i = n - 1, d = app.drawing, x = app.steps()[i]; app.to(i, made === undefined ? null : +made); document.getElementById('subtitle').textContent = '';
      const cube = app.inside(x, +made || 0), marks = app.marksAt(i, +made || 0); if (arrows) { d.arrows = drawn(x.acts.find(a => a.arrows).arrows); d.show(cube, marks); }
      if (part) { const m = x.turn[+made], f = +`.${part}`; d.show(cube, marks.map(m => (m.colour === 'cyan' ? { ...m, still: true } : m)), { move: spec(m), name: m, f, part: f, next: cube.copy().turn(m), then: carried(marks, m), more: () => false }); }
    }, a); shots.push((await p.screenshot()).toString('base64'));
  }
  if (shots.length) { await p.setViewportSize({ width: (W + 8) * shots.length, height: H }); await p.goto('about:blank'); await p.setContent(`<body style="margin:0;display:flex;gap:8px;background:red">${shots.map(x => `<img src="data:image/png;base64,${x}">`).join('')}`); await p.screenshot({ path: OUT }); }
  await b.close(); s.close();
})();
