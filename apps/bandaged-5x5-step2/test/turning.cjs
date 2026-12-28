// The orange outline while a case's moves are turned: a sheet of pictures for the eye.
//   NODE_PATH=$(npm root -g) node test/turning.cjs SHEET.png [number of a ready cube] [which case of it]
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const root = path.join(__dirname, '../../..'), TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.css': 'text/css' };
const server = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const b = await chromium.launch(), base = `http://localhost:${server.address().port}`;
  try {
    const p = await b.newPage({ viewport: { width: 1500, height: 900 } }); await p.goto(base + '/apps/bandaged-5x5-step2/index.html');
    const said = await p.evaluate(async ([n, which]) => {
      const at = f => new URL('src/' + f, location.href).href, [{ Drawing }, { readPage }, { script }, { ready }, { spec, moved }] = await Promise.all(['draw.js', 'page.js', 'guide.js', 'bank.js', 'cube.js'].map(f => import(at(f))));
      const { cases } = readPage(await (await fetch('../../guides/bandaged-5x5/index.html')).text()), bank = await (await fetch('cubes.json')).json();
      const s = script(ready(bank[n]), cases, 'quick').filter(x => x.sequence)[which], F = [0, .2, .4, .6, .8, 1];
      document.body.replaceChildren(); document.body.style.cssText = `max-width:none;margin:0;display:grid;grid-template-columns:repeat(${F.length + 1},200px);background:#fff`;
      let cube = s.cube.copy(), tile = s.tile, out = [];
      for (const m of s.sequence) {
        const [axis, layers, k] = spec(m), angle = (k === 3 ? -1 : k) * Math.PI / 2;
        for (const f of [...F, 'after']) {
          if (f === 'after') { cube = cube.copy().turn(m); tile = moved(tile, m); }
          const c = document.createElement('canvas'); c.style.cssText = 'width:200px;height:204px;border:0'; document.body.append(c);
          new Drawing(c).show(cube, [{ place: tile, colour: 'orange' }], f === 'after' ? undefined : { axis, layers, angle: angle * f });
        }
        out.push(`${m}: ${tile}`);
      }
      return `case ${s.place.number}, ${s.tile} | ${out.join(' | ')}`;
    }, [+(process.argv[3] || 0), +(process.argv[4] || 0)]);
    console.log(said); await p.screenshot({ path: process.argv[2], fullPage: true });
  } finally { await b.close(); server.close(); }
});
