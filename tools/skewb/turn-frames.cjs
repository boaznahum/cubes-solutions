/* How smooth is a turn in an app? Counts the pictures that are drawn during each kind of turn, and times one picture. Can save a film strip of a turn.
     NODE_PATH=$(npm root -g) node tools/skewb/turn-frames.cjs [skewb|beginner-3x3] [--slow 6] [--noshadow] [--strip OUT.png MOVE] [--webkit]
   --slow N: the processor N times slower (only Chromium). --noshadow: as if the canvas had no shadows. */
const { chromium, webkit, devices } = require('playwright'), { open } = require('../../apps/skewb/test/site.cjs'), a = process.argv.slice(2);
const has = f => a.includes(f), val = (f, d, n = 1) => (has(f) ? a[a.indexOf(f) + n] : d), app = has('beginner-3x3') ? 'beginner-3x3' : 'skewb', MOVES = app === 'skewb' ? ["R'", 'L', 'y', 'y2', 'side'] : ['R', 'U', 'y'];
(async () => {
  const site = await open(''), b = await (has('--webkit') ? webkit : chromium).launch(), p = await (await b.newContext(devices['iPhone 13'])).newPage(); p.on('pageerror', e => console.log('ERROR', e.message));
  if (has('--noshadow')) await p.addInitScript(() => Object.defineProperty(CanvasRenderingContext2D.prototype, 'shadowColor', { set() {}, get() { return '#0000'; } }));
  await p.goto(site.url.replace('skewb', app)); await p.waitForTimeout(1200);
  if (!has('--webkit') && has('--slow')) await (await p.context().newCDPSession(p)).send('Emulation.setCPUThrottlingRate', { rate: +val('--slow') });
  const r = await p.evaluate(async ({ MOVES, strip }) => {
    const load = f => import(new URL('src/' + f, location.href).href), { Drawing } = await load('draw.js'), { Cube, SOLVED } = await load('cube.js'), c = document.createElement('canvas'); c.style.cssText = 'position:fixed;left:0;top:0;width:350px;z-index:9;background:#fbfaf6'; document.body.append(c);
    const d = new Drawing(c), cube = new Cube(SOLVED), out = [], look = d.show.bind(d); d.show(cube);
    const read = () => c.getContext('2d').getImageData(5, 5, 1, 1).data[0];      // waits until it is really drawn
    let n = 0, t = 0, pics = []; d.show = (...x) => { const s = performance.now(); look(...x); read(); t += performance.now() - s; if (x[2]) { n++; if (strip) pics.push([x[2].f ?? 0, c.toDataURL()]); } };
    for (const m of strip ? [strip] : MOVES) { n = t = 0; let all = 0; const count = d.show; d.show = (...x) => { all++; count(...x); }; await d.play(cube, [m]); d.show = count; out.push(`${m}: ${n} pictures, ${(t / all).toFixed(1)} ms each`); }
    if (!strip) return out;
    const want = [0, .2, .4, .6, .8, 1], chosen = want.map(w => pics.reduce((x, y) => (Math.abs(y[0] - w) < Math.abs(x[0] - w) ? y : x))), s = document.createElement('canvas'), W = c.width / 2, H = c.height / 2; s.width = W * 3; s.height = H * 2; const g = s.getContext('2d'); g.fillStyle = '#fbfaf6'; g.fillRect(0, 0, s.width, s.height);
    for (const [i, [, u]] of chosen.entries()) { const im = new Image(); im.src = u; await im.decode(); g.drawImage(im, i % 3 * W, Math.floor(i / 3) * H, W, H); } return s.toDataURL();
  }, { MOVES, strip: has('--strip') ? val('--strip', '', 2) : null });
  if (has('--strip')) { require('fs').writeFileSync(val('--strip'), Buffer.from(r.split(',')[1], 'base64')); console.log('saved', val('--strip')); } else console.log(`${app}${has('--noshadow') ? ', no shadow' : ''}${has('--slow') ? `, ${val('--slow')}x slower` : ''}: ${r.join('; ')}`);
  await b.close(); await site.close();
})().catch(e => { console.error(e); process.exit(2); });
