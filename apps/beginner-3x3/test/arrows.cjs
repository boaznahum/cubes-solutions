// The arrows that show what an algorithm will do, on the page, in both modes: do they come before its first turn, and are they gone when it begins?
// (That they are true is checked by test/script.mjs.)      NODE_PATH=$(npm root -g) node test/arrows.cjs [OUTDIR]       OUTDIR: for pictures of the screens. SITE=address: the live page. PART=1 or 2: half of them
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..'), out = process.argv[2];
const T = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', mp3: 'audio/mpeg' };
const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': T[f.split('.').pop()] || 'application/octet-stream' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const { Cube, SOLVED } = await import('../src/cube.js'), { held, script } = await import('../src/guide.js'), { readPage } = await import('../src/page.js'), { simple } = await import('../src/simple.js');
  const { cases } = readPage(fs.readFileSync(path.join(root, 'guides/beginner-3x3/index.html'), 'utf8')), found = {}; let seed = 7, bad = 0; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
  // one step of each kind, in each mode: said with a sentence, or only with the name of the first turn
  for (let n = 0; n < 150; n++) {
    const cube = held(new Cube(SOLVED).turn(Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' ')));
    for (const [way, rules] of [['beginner', simple(cases)], ['advanced', cases]]) script(cube, rules, way, { base: 'W' }).forEach((s, at) => { const a = s.acts.find(a => a.arrows); if (a && (a.arrows[0][2] || a.arrows[0][0] !== 'layer' || !s.acts.slice(0, s.acts.indexOf(a)).some(x => x.move))) found[`${way} ${a.arrows[0][0] === 'layer' ? (a.arrows[0][2] ? s.stage : 'whole cube') : s.rule.case} ${a.arrows.map(x => x.slice(0, 2).join('-')).join(' ')}${a.move ? ' (no sentence)' : ''}`] ??= { way, cube, at, s, a, n: a.arrows[0][0] === 'round' ? 3 : a.arrows.length }; });
  }
  const all = Object.entries(found), part = +process.env.PART, list = part ? all.filter((_, i) => i % 2 === part - 1) : all, b = await chromium.launch(process.env.SITE && process.env.HTTPS_PROXY ? { proxy: { server: process.env.HTTPS_PROXY } } : {}), url = process.env.SITE || `http://localhost:${server.address().port}/apps/beginner-3x3/`;
  await Promise.all(Array.from({ length: 10 }, (_, k) => k).map(async lane => {
    const p = await (await b.newContext(devices['iPhone 13'])).newPage(); let name = ''; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${name}: ${what}`); if (!is) bad++; }; p.on('pageerror', e => ok(false, e.message)); await p.goto(url);
    for (const [k, { way, cube, at, s, a, n }] of list.filter((_, i) => i % 10 === lane)) {
      name = k;
      await p.evaluate(t => { localStorage.clear(); localStorage.setItem('beginner-3x3', t); }, JSON.stringify({ time: Date.now(), parts: [{ colours: cube.colours, way, base: 'W', open: null, cut: 0 }], from: 'photos', at, look: JSON.stringify([s.title, s.after.colours]), sound: true })); await p.goto(url);
      await p.evaluate(async () => { const { Drawing } = await import('./src/draw.js'), show = Drawing.prototype.show; window.log = []; Drawing.prototype.show = function (c, m, turning) { if (!this.small) window.log.push([performance.now(), this.arrows.length, !!turning, document.getElementById('subtitle').textContent]); return show.call(this, c, m, turning); }; });
      await p.click('#mine'); await p.locator('#mineList .pick').first().click();
      try {
        await p.waitForFunction(() => window.log.some(x => x[1]), null, { timeout: 25000 }); await p.waitForTimeout(a.move ? 330 : 750); if (out) await p.screenshot({ path: path.join(out, `${k.replace(/[^a-z-]+/gi, '_')}.png`) });
        await p.waitForFunction(() => window.log.some(x => x[2]), null, { timeout: 25000 });
      } catch { ok(false, 'no arrows, or no turn'); continue; }
      const log = await p.evaluate(() => window.log), come = log.find(x => x[1]), turn = log.find(x => x[2]), words = [...new Set(log.filter(x => x[1]).map(x => x[3]))].join(' ');
      ok(come[0] < turn[0] && log.filter(x => x[1]).every(x => x[1] === n), `${n} there, with: ${words}`); ok(words.includes(a.say), 'with their sentence'); ok(log.every(x => !x[2] || !x[1]), `gone when the first turn begins, after ${((turn[0] - come[0]) / 1000).toFixed(1)} s`);
    }
  }));
  console.log(`${list.length} of ${all.length} kinds`); if (all.length < 60) bad++;
  await b.close(); server.close(); process.exit(bad ? 1 : 0);
});
