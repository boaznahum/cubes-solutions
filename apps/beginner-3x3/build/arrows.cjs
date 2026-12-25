// Pictures of the arrows on the app's cube, to choose from.   NODE_PATH=$(npm root -g) node build/arrows.cjs OUTDIR [STEP]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..'), [out, only] = process.argv.slice(2);
// each: cube = the moves that undo it from the solved cube with the stage's face on top; marks as in draw.js; arrows: [kind, ...]
const STEPS = {
  1: { stage: 'cross', undo: "U' R' U", rows: [
    { text: "1. U': the place comes to the edge", done: '', marks: { orange: 'FR', cyan: 'UF' }, arrows: [['ride', 'UF', "U'", 'cyan']] },
    { text: '2. R: the edge goes up into its place', done: "U'", marks: { orange: 'FR', cyan: 'UR' }, arrows: [['ride', 'FR', 'R', 'orange']] },
    { text: '3. U: the top goes back', done: "U' R", marks: { orange: 'UR' }, arrows: [['ride', 'UR', 'U', 'orange']] }] },
};
const server = http.createServer((q, r) => { const f = path.join(root, q.url.split('?')[0]); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(200, { 'content-type': 'text/html' }); return r.end('<!doctype html>'); } r.writeHead(200, { 'content-type': f.endsWith('.js') ? 'text/javascript' : 'text/html' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const b = await chromium.launch();
  for (const [n, { stage, undo, rows }] of Object.entries(STEPS)) if (!only || only === n) {
    const p = await b.newPage({ viewport: { width: 400 * rows.length + 20, height: 470 }, deviceScaleFactor: 2 }); p.on('pageerror', e => console.log('ERROR', e.message)); await p.goto(`http://localhost:${server.address().port}/`);
    await p.evaluate(async ({ stage, undo, rows }) => {
      const { Cube, SOLVED } = await import('/apps/beginner-3x3/src/cube.js'), { Drawing } = await import('/apps/beginner-3x3/src/draw.js'), { matters } = await import('/apps/beginner-3x3/src/guide.js'), kinds = await import('/apps/beginner-3x3/src/arrows.js');
      document.body.style.cssText = 'margin:10px;display:flex;background:#fff;font:600 19px system-ui';
      for (const r of rows) {
        const box = document.createElement('div'), c = document.createElement('canvas'), t = document.createElement('div'); box.style.width = '400px'; c.style.width = '390px'; t.textContent = r.text; t.style.textAlign = 'center'; box.append(t, c); document.body.append(box);
        const d = new Drawing(c); d.matters = matters({ stage, base: 'W' });
        d.arrows = r.arrows.map(([kind, ...a]) => (kind === 'ride' ? { pts: kinds.ride(a[0], a[1]), colour: a[2] } : { pts: kinds.bow(a[0], a[1], a[2], a[3]), colour: a[4], both: a[5] }));
        d.show(new Cube(SOLVED).turn(`${'cross corners'.includes(stage) ? 'x2 ' : ''}${undo} ${r.done}`), Object.entries(r.marks).flatMap(([colour, at]) => [].concat(at).map(x => ({ at: x, colour }))));
      }
    }, { stage, undo, rows });
    await p.screenshot({ path: path.join(out, `arrows-${n}.png`) }); await p.close();
  }
  await b.close(); server.close();
});
