// Pictures of the cube as the app draws it, to look at.   NODE_PATH=$(npm root -g) node test/look.cjs OUT.png [dark]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..');
const server = http.createServer((q, r) => { const f = path.join(root, q.url.split('?')[0]); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(q.url === '/' ? 200 : 404, { 'content-type': 'text/html' }); return r.end('<!doctype html>'); } r.writeHead(200, { 'content-type': f.endsWith('.js') ? 'text/javascript' : 'text/html' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1240, height: 460 }, deviceScaleFactor: 2, colorScheme: process.argv[3] || 'light' });
  p.on('pageerror', e => console.log('ERROR', e.message)); 
  await p.goto(`http://localhost:${server.address().port}/`);
  console.log(await p.evaluate(async dark => {
    document.body.style.cssText = `margin:10px;display:flex;gap:10px;background:${dark ? '#14181f' : '#fff'}`;
    const { Cube, SOLVED } = await import('/apps/beginner-3x3/src/cube.js'), { Drawing } = await import('/apps/beginner-3x3/src/draw.js');
    const put = () => { const c = document.createElement('canvas'); c.style.width = '400px'; document.body.append(c); return new Drawing(c); };
    const mixed = new Cube(SOLVED).turn("R U2 F' L D B2 R' U F D' L2 B");
    put().show(mixed, [{ at: 'UF', colour: 'orange' }, { at: 'BR', colour: 'cyan' }]);
    put().show(mixed, [{ at: 'UFR', colour: 'orange' }], { axis: 0, layers: [1], angle: -.6 });
    const d = put(); d.matters = (piece, colour) => !piece.includes('Y'); d.show(new Cube(SOLVED).turn("U R U' R' U' F' U F"), [{ at: 'UF', colour: 'orange' }, { at: 'FR', colour: 'cyan' }]);
    const e = new Drawing(document.createElement('canvas')), t0 = performance.now(); for (let i = 0; i < 20; i++) e.show(mixed); return `${((performance.now() - t0) / 20).toFixed(0)} ms a picture (software drawing)`;
  }, process.argv[3] === 'dark'));
  await p.screenshot({ path: process.argv[2] }); await b.close(); server.close();
});
