// Fits the numbers of the light in render.js (marked /*name*/) to the model's own pictures: tries each a little more and a little less, keeps what is nearer.
//   NODE_PATH=$(npm root -g) node shine_fit.cjs STILLS_DIR [ROUNDS] [SECONDS]      the pictures: stills.py. Prints the numbers; write them into render.js by hand.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), [dir, rounds = 3, seconds = 100] = process.argv.slice(2), end = Date.now() + seconds * 1000, code = fs.readFileSync(path.join(__dirname, '../src/render.js'), 'utf8'), MARK = /\/\*(\w+)\*\/([\d.]+)/g;
const SHOTS = [['solved', 0, 0], ['open', 1, 0], ['turn', 1, .5]].filter(s => fs.existsSync(path.join(dir, s[0] + '.png'))); let now = Object.fromEntries([...code.matchAll(MARK)].map(m => [m[1], +m[2]]));
const server = http.createServer((q, r) => {
  const u = new URL(q.url, 'http://x'), part = u.pathname.match(/^\/v(\d+)(\/.*)/), f = path.join(ROOT, part ? part[2] : u.pathname); if (u.pathname === '/') { r.setHeader('content-type', 'text/html'); r.end('<body>'); return; }
  r.setHeader('content-type', 'text/javascript'); if (part && f.endsWith('polaris-cube/src/render.js')) { r.end(code.replace(MARK, (_, k) => `${tried[k].toFixed(4)}`)); return; } fs.readFile(f, (e, d) => { r.statusCode = e ? 404 : 200; r.end(d); });
});
let tried = now, n = 0;
(async () => {
  await new Promise(r => server.listen(0, r)); const b = await chromium.launch(), stills = SHOTS.map(s => [...s, 'data:image/png;base64,' + fs.readFileSync(path.join(dir, s[0] + '.png')).toString('base64')]);
  const measure = async v => {
    tried = v; const p = await b.newPage(); p.on('pageerror', e => console.log('error:', e.message)); await p.goto(`http://localhost:${server.address().port}/`);
    const l = await p.evaluate(async ([stills, base]) => { const { solved, step } = await import(base + '/apps/polaris-cube/src/cube.js'), { draw } = await import(base + '/apps/polaris-cube/src/render.js'), out = [];
      for (const [, open, turn, still] of stills) { let c = solved(); if (open) c = step(c, { kind: 'all', what: 60 }).next; const pose = turn ? step(c, { kind: 'turn', what: "URF'" }).at(turn) : c.pose, img = new Image(); img.src = still; await img.decode(); const w = 300, mine = Object.assign(document.createElement('canvas'), { width: w, height: w }), its = Object.assign(document.createElement('canvas'), { width: w, height: w });
        draw(mine, pose, { scale: w / 4.2, x: w / 2, y: w / 2, yaw: -25, pitch: 22 }); const g = its.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(img, 0, 0, w, w); const [x, y] = [mine, its].map(c => c.getContext('2d').getImageData(0, 0, w, w).data); let n = 0, sum = 0;
        for (let i = 0; i < x.length; i += 4) { if (x[i + 3] < 250 || y[i + 3] < 250) continue; n++; for (let k = 0; k < 3; k++) sum += Math.abs(x[i + k] - y[i + k]) / 3; } out.push(sum / n); }
      return out; }, [stills, `/v${++n}`]);
    await p.close(); return l;
  }, mean = l => l.reduce((a, b) => a + b) / l.length;
  let first = await measure(now), best = mean(first); console.log('before', best.toFixed(2), first.map(x => x.toFixed(1)).join(' '));
  for (let r = 0, by = .35; r < rounds && Date.now() < end; r++, by /= 2) for (const k of Object.keys(now)) for (const f of [1 + by, 1 / (1 + by)]) { if (Date.now() > end) break; const v = { ...now, [k]: now[k] * f }, m = mean(await measure(v)); if (m < best) { best = m; now = v; break; } }
  console.log('after ', best.toFixed(2), (await measure(now)).map(x => x.toFixed(1)).join(' '), JSON.stringify(now), n, 'tries'); await b.close(); server.close();
})();
