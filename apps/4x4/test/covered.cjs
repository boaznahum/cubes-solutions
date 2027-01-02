// Does the box of Auto and speed, or "Moves", ever lie on the cube? Every kind of picture (which hidden faces are drawn) of whole solutions, more sizes than screen.cjs; half a minute, the control one.
//   node test/covered.cjs [FOLDER]      FOLDER: a picture of each fault
//   node test/covered.cjs control       the cube doesn't keep away from the buttons: this must find faults, else the test sees nothing
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..', '..', '..'), arg = process.argv[2], control = arg === 'control', bad = []; let looked = 0;
const TYPE = { html: 'text/html', js: 'text/javascript', json: 'application/json', css: 'text/css', svg: 'image/svg+xml' };
const server = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith(path.sep)) f += 'index.html';
  fs.readFile(f, (e, b) => { if (!e && control && f.endsWith('4x4/src/draw.js')) b = String(b).replace('place(w, h, this.faces, this.free())', 'place(w, h, this.faces, [])'); r.writeHead(e ? 404 : 200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(e ? '' : b); }); });
const SIZES = [[390, 844], [390, 664], [360, 740], [320, 568], [412, 915], [844, 390], [768, 1024], [1280, 800]], CUBES = ['d10', 'd01', 'd03'];
(async () => {
  await new Promise(r => server.listen(0, r)); const b = await chromium.launch(), jobs = SIZES.flatMap(s => ['en', 'he'].map(l => [s, l])); let k = 0;
  /** The page now, and how many points of the cube are behind each of the two. */
  const look = async p => {
        const at = await p.evaluate(() => ({ title: document.getElementById('title').textContent, off: document.getElementById('skip').disabled, free: ['pace', 'movesBtn'].map(id => { const e = document.getElementById(id); e.style.visibility = 'hidden'; const r = e.getBoundingClientRect(); return { x: Math.ceil(r.left), y: Math.ceil(r.top), width: Math.floor(r.width) - 1, height: Math.floor(r.height) - 1 }; }), g: getComputedStyle(document.body).backgroundColor.match(/\d+/g).map(Number) }));
        const shots = []; for (const clip of at.free) shots.push((await p.screenshot({ clip })).toString('base64')); 
        return [at, await p.evaluate(async ([shots, g]) => { const out = []; for (const s of shots) { const i = new Image(); i.src = 'data:image/png;base64,' + s; await i.decode(); const c = document.createElement('canvas'); c.width = i.width; c.height = i.height; const x = c.getContext('2d'); x.drawImage(i, 0, 0); const d = x.getImageData(0, 0, c.width, c.height).data; let n = 0; for (let k = 0; k < d.length; k += 4) if (Math.abs(d[k] - g[0]) + Math.abs(d[k + 1] - g[1]) + Math.abs(d[k + 2] - g[2]) > 24) n++; out.push(n); } ['pace', 'movesBtn'].forEach(id => { document.getElementById(id).style.visibility = ''; }); return out; }, [shots, at.g])];
  };
  const one = async ([[width, height], lang], cube) => {
    const c = await b.newContext({ viewport: { width, height } }); await c.addInitScript(l => localStorage.setItem('4x4-lang', l), lang); const p = await c.newPage();
    await p.goto(`http://localhost:${server.address().port}/apps/4x4/#ready=${cube}`); await p.waitForFunction(() => document.getElementById('subtitle').textContent); const seen = new Set();
    for (let n = 0; n < 60; n++) {
      await p.waitForTimeout(40); let [at, l] = await look(p); looked++;
      if (l.some(n => n > 3)) { await p.waitForTimeout(1200); [at, l] = await look(p); }      // hidden faces that go fade out, for a moment also behind a button: only what stays counts
      for (const [j, n] of l.entries()) { const id = `${width}x${height} ${lang} ${cube} ${['Auto', 'Moves'][j]}`; if (n > 3) { bad.push([id, n, at.title]); if (arg && !control && !seen.has(id)) { seen.add(id); await p.screenshot({ path: path.join(arg, `covered-${id.replace(/ /g, '-')}.png`) }); } } }
      if (at.off) break; await p.evaluate(() => document.getElementById('skip').click());
    }
    await c.close();
  };
  await Promise.all([0, 1, 2, 3].map(async () => { while (k < jobs.length) { const j = jobs[k++]; for (const cube of CUBES) await one(j, cube).catch(e => bad.push([j.join(' '), 0, e.message.split('\n')[0]])); } }));
  await b.close(); server.close(); const by = {}; for (const [id, n, t] of bad) { by[id] ||= [0, 0, t]; by[id][0]++; if (n > by[id][1]) { by[id][1] = n; by[id][2] = t; } }
  Object.entries(by).forEach(([id, [pages, n, t]]) => console.log(`${id}: on ${pages} pages, at most ${n} points ("${t}")`)); console.log(`${looked} pages looked at, ${bad.length} ${bad.length ? 'with something covered' : 'covered'}`); process.exit((bad.length > 0) !== control ? 1 : 0);
})();
