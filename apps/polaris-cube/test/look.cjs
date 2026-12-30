// The app's cube beside the same pictures drawn by Blender (stills.py): same size, place, hold and light. Prints how different they are (of 255), and writes one picture of all.
//   node look.cjs STILLS_DIR OUT.png [APP_DIR]      APP_DIR: also each picture of the app alone, for beside.py
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.png': 'image/png', '.svg': 'image/svg+xml' };
const SHOTS = [['solved', 0, 0], ['open', 1, 0], ['turn', 1, 60], ['begun', 1, 22], ['after', 1, 120], ['left', 0, 0, 28], ['below', 0, 0, -28, -24]].filter(s => fs.existsSync(path.join(process.argv[2], s[0] + '.png')));
(async () => {
  const [stills, out, apart] = process.argv.slice(2), server = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (q.url === '/') { r.setHeader('content-type', 'text/html'); r.end('<body style="margin:0;background:#F4F3F0">'); return; } fs.readFile(f, (e, d) => { if (e) { r.statusCode = 404; r.end(); return; } r.setHeader('content-type', TYPE[path.extname(f)] || 'text/plain'); r.end(d); }); }).listen(0);
  const browser = await chromium.launch(), page = await browser.newPage({ viewport: { width: 5 * 400, height: 800 } });
  page.on('pageerror', e => { console.log('error:', e.message); process.exitCode = 1; });
  await page.goto(`http://localhost:${server.address().port}/`);
  for (const [name, open, turn, yaw = -25, pitch = 22] of SHOTS) {
    const still = 'data:image/png;base64,' + fs.readFileSync(path.join(stills, name + '.png')).toString('base64');
    const r = await page.evaluate(async ([still, open, turn, yaw, pitch]) => {
      const { solved, step } = await import('/apps/polaris-cube/src/cube.js'), { draw } = await import('/apps/polaris-cube/src/render.js');
      let cube = solved(), pose = cube.pose; if (open) { cube = step(cube, { kind: 'all', what: 60 }).next; pose = cube.pose; } if (turn) { const m = step(cube, { kind: 'turn', what: "URF'" }), far = f => { const a = m.at(f)['star:F'], b = m.at(0)['star:F']; return Math.acos(Math.max(-1, Math.min(1, (a.reduce((s, v, i) => s + v * b[i], 0) - 1) / 2))) * 180 / Math.PI; }; let lo = 0, hi = 1; for (let i = 0; i < 20; i++) { const f = (lo + hi) / 2; if (far(f) < turn) lo = f; else hi = f; } pose = m.at(turn === 120 ? 1 : lo); }      // turn: degrees
      const img = new Image(); img.src = still; await img.decode(); const w = img.width, h = img.height, scale = w / 4.2, mine = Object.assign(document.createElement('canvas'), { width: w, height: h }), its = Object.assign(document.createElement('canvas'), { width: w, height: h });
      const t = performance.now(); draw(mine, pose, { scale, x: w / 2, y: h / 2, yaw, pitch }); mine.getContext('2d').getImageData(0, 0, 1, 1); const ms = performance.now() - t;
      const g = its.getContext('2d'); g.drawImage(img, 0, 0); const [a, b] = [mine, its].map(c => c.getContext('2d').getImageData(0, 0, w, h).data);
      let n = 0, sum = 0, edge = 0; const bias = [0, 0, 0];
      for (let i = 0; i < a.length; i += 4) { if ((a[i + 3] > 128) !== (b[i + 3] > 128)) edge++; if (a[i + 3] < 250 || b[i + 3] < 250) continue; n++; for (let k = 0; k < 3; k++) { sum += Math.abs(a[i + k] - b[i + k]) / 3; bias[k] += a[i + k] - b[i + k]; } }
      const row = document.createElement('div'); row.style = 'height:400px;display:inline-block;width:400px;overflow:hidden;vertical-align:top'; for (const [i, c] of [its, mine].entries()) { c.style = 'height:400px;width:400px'; const box = row.cloneNode(false); box.id = 'b' + i; box.append(c); (document.getElementById('row' + i) || document.body.appendChild(Object.assign(document.createElement('div'), { id: 'row' + i, style: 'white-space:nowrap' }))).append(box); }
      return { mean: +(sum / n).toFixed(1), bias: bias.map(v => +(v / n).toFixed(1)), ms: Math.round(ms), png: mine.toDataURL() };
    }, [still, open, turn, yaw, pitch]);
    if (apart) fs.writeFileSync(path.join(apart, name + '.png'), Buffer.from(r.png.split(',')[1], 'base64')); delete r.png; console.log(name, JSON.stringify(r));
  }
  await page.screenshot({ path: out }); await browser.close(); server.close();
})();
