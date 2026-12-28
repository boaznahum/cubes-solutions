// The outlines of every app on one sheet (#156): the piece that moves on a white-orange and on other colours, a place beside it, both also on the floating faces.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/outlines_look.cjs OUT.png [WIDTH of one cube]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../..'), [out, width = 330] = process.argv.slice(2), TYPE = { js: 'text/javascript', html: 'text/html', json: 'application/json', css: 'text/css' };
// app: [what its Drawing shows, the two lists of marks]
const o = 'orange', c = 'cyan';
const APPS = {
  'beginner-3x3': [[{ at: 'DFL', colour: o }, { at: 'UR', colour: o }], [{ at: 'UFR', colour: o }, { at: 'FL', colour: c }, { at: 'DBL', colour: o }]],
  '2x2': [[{ at: 'DFL', colour: o }], [{ at: 'UFR', colour: o }, { at: 'UFL', colour: c }, { at: 'DBL', colour: o }]],
  skewb: [[{ at: 'DLF', colour: o }, { at: 'U', colour: o }], [{ at: 'URF', colour: o }, { at: 'F', colour: c }, { at: 'DLB', colour: o }]],
  'bandaged-5x5-step2': [[{ place: 'F14 F24', colour: o }, { place: 'U55', colour: o }], [{ place: 'R11', colour: o }, { place: 'F33', colour: c }, { place: 'L33', colour: o }]],
  'polaris-cube': [[{ piece: 'star:F', colour: o }], [{ piece: 'corner:URF', colour: o }, { piece: 'star:U', colour: c }]],
};
(async () => {
  const site = http.createServer((q, r) => { let f = path.join(ROOT, q.url.split('?')[0]); if (f.endsWith('/')) { r.setHeader('content-type', 'text/html'); return r.end('<!DOCTYPE html><html lang="en"><body></body></html>'); } fs.readFile(f, (e, d) => { r.statusCode = e ? 404 : 200; r.setHeader('content-type', TYPE[f.split('.').pop()] || 'application/octet-stream'); r.end(d); }); }).listen(0);
  const b = await chromium.launch(), shots = [], bad = [];
  for (const [app, sets] of Object.entries(APPS)) {
    const p = await b.newPage({ viewport: { width: 4 * width, height: +width } }); p.on('pageerror', e => bad.push(`${app}: ${e.message}`)); await p.goto(`http://localhost:${site.address().port}/apps/${app}/`);
    await p.evaluate(async ([sets, w]) => {
      const m = await import('./src/cube.js'), { Drawing } = await import('./src/draw.js'), cube = m.solved ? m.step(m.solved(), { kind: 'all', what: 60 }).next : m.SOLVED ? new m.Cube(m.SOLVED) : new m.Cube(Object.fromEntries(m.CELLS.map(id => [id, { F: 'B', R: 'R', B: 'G', L: 'O', U: 'Y', D: 'W' }[id[0]]])), [['F14', 'F24']]); document.body.style.cssText = 'margin:0;max-width:none;padding:0;display:flex';
      for (const dark of [false, true]) for (const marks of sets) { const c = document.createElement('canvas'); c.style.cssText = `width:${w}px;height:${w}px;flex:none;background:${dark ? '#16171a' : '#fff'}`; document.body.append(c); const d = new Drawing(c); d.faces = ['L']; d.show(cube, marks); }
    }, [sets, +width]).catch(e => bad.push(`${app}: ${e.message}`)); shots.push(await p.screenshot()); await p.close();
  }
  const p = await b.newPage({ viewport: { width: 4 * width, height: 100 } }); await p.setContent(`<body style="margin:0">${shots.map(s => `<img style="display:block" src="data:image/png;base64,${s.toString('base64')}">`).join('')}`); await p.screenshot({ path: out, fullPage: true });
  await b.close(); site.close(); console.log(bad.length ? bad.map(x => 'WRONG: ' + x).join('\n') : out); process.exit(+!!bad.length);
})();
