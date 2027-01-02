// Pictures of every kind of arrow from a piece to its place (#265), full grown, as on a phone.   NODE_PATH=$(npm root -g) node test/arrows_look.cjs OUTDIR [he]
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../shared/test/cubes.cjs'), [, , OUT, HE] = process.argv;
(async () => {
  const s = await serve(path.join(__dirname, '../../..')), b = await chromium.launch(), p = await (await b.newContext({ viewport: { width: 390, height: 664 } })).newPage(); p.on('pageerror', e => console.log('WRONG', e.message));
  await p.route('**/src/app.js*', async r => { const a = await r.fetch(); await r.fulfill({ response: a, body: await a.text() + '\nwindow.app = { drawing, halt, steps: () => steps, to: i => { at = i; halt(); } };' }); });
  const done = new Set(); for (const id of ['c05', 'c06', 'c07', 'c02']) {
    await p.goto('about:blank'); await p.goto(`http://localhost:${s.address().port}/apps/skewb/#ready=${id}`); await p.waitForFunction(() => window.app?.steps().length > 1); if (HE && (await p.textContent('#lang')).includes('עב')) await p.click('#lang');
    const l = await p.evaluate(() => app.steps().flatMap((x, i) => { const a = x.acts.flatMap(a => a.arrows || []).filter(a => 'corner centre'.includes(a[0])); return a.length ? [[i, x.stage + '-' + a.map(a => a.join('')).join('-')]] : []; }));
    for (const [i, name] of l) if (!done.has(name)) { done.add(name); await p.evaluate(async i => { const { drawn } = await import(new URL('src/arrows.js', location.href.split(/[?#]/)[0]).href), x = app.steps()[i], d = app.drawing; app.to(i); let c = x.cube, m = x.before; const a = x.acts.find(a => a.arrows?.some(a => 'corner centre'.includes(a[0]))); d.arrows = drawn(a.arrows); d.show(c, a.marks || m); }, i); await p.screenshot({ path: path.join(OUT, `arrow-${done.size}.png`) }); console.log(done.size, id, i + 1, name); }
  }
  await b.close(); s.close();
})();
