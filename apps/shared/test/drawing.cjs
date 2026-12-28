// The shared drawing in one app (#140): drawing.js, gl.js, arrow.js. Outlines come, and stop() ends them; arrows grow and the page can take them off; every picture comes back when the phone emptied it, and when it took the WebGL away (#100, #196).
//   NODE_PATH=$(npm root -g) node apps/shared/test/drawing.cjs APP
// Is it drawn exactly as before a change? tools/cube-infra/same_drawing.cjs
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..'), app = process.argv[2], TYPE = { js: 'text/javascript', json: 'application/json', css: 'text/css' };
const site = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) { r.setHeader('content-type', 'text/html'); return r.end('<!DOCTYPE html><html lang="en"><body></body></html>'); } fs.readFile(f, (e, d) => { r.statusCode = e ? 404 : 200; r.setHeader('content-type', TYPE[f.split('.').pop()] || 'application/octet-stream'); r.end(d); }); });
site.listen(0, async () => {
  const b = await chromium.launch(), p = await b.newPage(); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${app}: ${what}`); if (!is) bad++; }; p.on('pageerror', e => ok(false, e.message)); await p.goto(`http://localhost:${site.address().port}/apps/${app}/`);
  const got = await p.evaluate(async () => {
    const m = await import('./src/cube.js'), { Drawing } = await import('./src/draw.js'), { scene } = await import('./src/render.js'), { Moving } = await import('../shared/drawing.js'), wait = ms => new Promise(r => setTimeout(r, ms));
    const cube = m.solved ? m.solved() : m.SOLVED ? new m.Cube(m.SOLVED) : new m.Cube(Object.fromEntries(m.CELLS.map(id => [id, { F: 'B', R: 'R', B: 'G', L: 'O', U: 'Y', D: 'W' }[id[0]]])), [['F14', 'F24']]);
    const make = small => { const c = document.createElement('canvas'); c.style.cssText = `display:block;width:120px${m.solved ? ';height:120px' : ''}`; document.body.append(c); return new Drawing(c, small); }, two = [make(false), make(true)], [d] = two;
    const mark = m.solved ? { piece: 'corner:URF' } : m.SOLVED ? { at: (m.PLACES || []).includes('URF') ? 'URF' : 'UFR' } : { place: 'F14 F24' }, orange = [{ ...mark, colour: 'orange' }];
    const of = x => x.g.getImageData(0, 0, x.el.width, x.el.height).data, seen = () => two.map(x => of(x).filter((v, i) => i % 4 === 3 && v).length), same = (a, b) => a.every((v, i) => v === b[i]), out = {}; out.shared = d instanceof Moving;
    for (const x of two) x.show(cube, []); const plain = seen(); out.drawn = plain; const before = of(d); out.faded = await d.fade(cube, [], orange, 100); out.outline = !same(before, of(d));
    const half = d.fade(cube, orange, [], 5000); await wait(30); d.stop(); out.stopped = await half; d.show(cube, []); out.back = same(before, of(d));
    d.arrows = [{ pts: [[-1, 1.2, 1], [0, 1.4, 1], [1, 1.2, 1], [1.3, 1.1, .5]] }]; d.show(cube, []); out.arrow = !same(before, of(d)); d.arrows = []; d.show(cube, []); out.gone = same(before, of(d));
    const empty = () => { for (const x of two) x.g.clearRect(0, 0, x.el.width, x.el.height); }; empty(); dispatchEvent(new Event('pageshow')); out.page = seen();
    const gl = scene(); empty(); gl.g.getExtension('WEBGL_lose_context').loseContext(); for (let i = 0; i < 100 && !seen().every(Boolean); i++) await wait(100); out.lost = seen(); out.other = scene() !== gl; return out;
  });
  const { drawn } = got, all = l => l.length === 2 && l.every((n, i) => n === drawn[i]);
  ok(got.shared, 'its Drawing is the shared one'); ok(drawn.every(n => n > 500), `both pictures are there: ${drawn} points`); ok(got.faded === true && got.outline, 'an outline comes'); ok(got.stopped === false && got.back, 'stop() ends it, and the next picture has no outline');
  ok(got.arrow && got.gone, 'an arrow is drawn, and gone when the page takes it off'); ok(all(got.page), `emptied by the phone, back in the page: ${got.page} points`); ok(got.other && all(got.lost), `without WebGL for a moment: a new canvas, ${got.lost} points`);
  await b.close(); site.close(); process.exit(+!!bad);
});
