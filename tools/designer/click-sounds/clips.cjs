// (room: 1.16: a turning layer stays inside the picture.) One short clip for each sound: the cube of the 3x3 app turns, always the same moves, and the sound is laid on each turn. Needs ffmpeg.
//   node clips.cjs OUTPUT-FOLDER        -> A-speed-cube.mp4 ...; about half a minute for four
//   node clips.cjs OUTPUT-FOLDER D1,D2   -> only these
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), http = require('http'), { execFileSync, spawn } = require('child_process'), { turnSound, CLICK_AT } = require('./sound.js');
const ROOT = path.resolve(__dirname, '../../..'), FPS = 30, RATE = 44100, W = 720, H = 900, TOP = 90, SIDE = 720;
const CLIPS = [['A', 'speed', 'Speed cube'], ['B', 'classic', 'Old cube'], ['C', 'magnet', 'Magnetic cube'], ['D', 'soft', 'Soft tick'],
  ['D1', 'soft1', 'Rounder'], ['D2', 'soft2', 'Higher'], ['D3', 'soft3', 'Shorter'], ['D4', 'soft4', 'Longer'],
  ['D5', 'soft5', 'Double tick'], ['D6', 'soft6', 'With a soft slide'], ['D7', 'soft7', 'Muffled'], ['D8', 'soft8', 'Brighter']].filter(c => !process.argv[3] || process.argv[3].split(",").includes(c[0]));
// the moves: four single turns at Normal, then eight at Fast, with the times of the app (apps/shared/pace.js: 850, 260; fast 1.7)
const turns = []; let t = 700; const four = ['R', 'U', "R'", "U'"];
four.forEach(m => { turns.push({ m, at: t, ms: 850, loud: 1 }); t += 850 + 700; }); t += 500;
[...four, ...four].forEach(m => { turns.push({ m, at: t, ms: 850 / 1.7, loud: .8 }); t += (850 + 260) / 1.7; }); const END = t + 700, N = Math.ceil(END / 1000 * FPS);
(async () => {
  const out = process.argv[2], tmp = path.join(out, 'frames'); fs.mkdirSync(tmp, { recursive: true });
  const TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json' };
  const srv = http.createServer((q, r) => { if (q.url === '/blank') { r.setHeader('content-type', 'text/html'); return r.end('<!DOCTYPE html><body style="margin:0;background:#fff">'); } const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f)) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', TYPE[path.extname(f)] || 'application/octet-stream'); r.end(fs.readFileSync(f)); }).listen(0);
  const url = `http://localhost:${srv.address().port}`, b = await chromium.launch();
  // each frame: the turns that are over, and how far the turn of now is; frames that look alike are drawn once
  const frames = Array.from({ length: N }, (_, i) => { const ms = i / FPS * 1000; let done = 0, f = 0; for (const x of turns) { if (ms >= x.at + x.ms) done++; else if (ms > x.at) f = (ms - x.at) / x.ms; } return { done, f }; });
  const key = x => x.done + '-' + x.f.toFixed(4), need = [...new Map(frames.map(x => [key(x), x])).values()];
  const shots = Array.from({ length: 4 }, async (_, w) => {
    const p = await b.newPage({ viewport: { width: SIDE, height: H } }); p.on('pageerror', e => console.log('ERROR', e.message)); await p.goto(url + '/blank');
    for (let i = w; i < need.length; i += 4) {
      const data = await p.evaluate(async ({ x, moves, SIDE }) => {
        if (!window.ready) { const [d, c] = await Promise.all([import('/apps/beginner-3x3/src/draw.js'), import('/apps/beginner-3x3/src/cube.js')]); const el = document.createElement('canvas'); el.style.cssText = `display:block;width:${SIDE}px;height:${SIDE * 1.12}px`; document.body.append(el); window.ready = { ...c, d: Object.assign(new d.Drawing(el, true), { room: 1.16 }), el }; }
        const { Cube, SOLVED, spec, quarters, d, el } = window.ready; let c = new Cube({ ...SOLVED }); for (const m of moves.slice(0, x.done)) c = c.copy().turn(m);
        if (x.f) { const m = moves[x.done], [axis, layers] = spec(m); d.show(c, [], { axis, layers, angle: quarters(m) * Math.PI / 2 * (x.f * x.f * (3 - 2 * x.f)) }); } else d.show(c);
        const k = document.createElement('canvas'); k.width = el.width; k.height = el.height; const g = k.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, k.width, k.height); g.drawImage(el, 0, 0); return k.toDataURL('image/png');
      }, { x: need[i], moves: turns.map(y => y.m), SIDE });
      fs.writeFileSync(path.join(tmp, key(need[i]) + '.png'), Buffer.from(data.split(',')[1], 'base64'));
    }
  });
  const titles = (async () => { const p = await b.newPage({ viewport: { width: W, height: TOP } }); for (const [l, , name] of CLIPS) { await p.setContent(`<body style="margin:0;height:${TOP}px;background:#0a47b8;color:#fff;display:flex;align-items:center;gap:22px;padding:0 30px;box-sizing:border-box;font:700 42px sans-serif"><span style="background:#ffd500;color:#111;border-radius:12px;padding:4px 20px">${l}</span>${name}`); await p.screenshot({ path: path.join(tmp, `title-${l}.png`) }); } })();
  await Promise.all([...shots, titles]); await b.close(); srv.close();
  fs.writeFileSync(path.join(tmp, 'list.txt'), frames.map(x => `file '${key(x)}.png'\nduration ${1 / FPS}`).join('\n'));
  const run = a => new Promise((ok, no) => spawn('ffmpeg', ['-v', 'error', '-y', ...a], { stdio: 'inherit' }).on('exit', c => (c ? no(new Error('ffmpeg ' + c)) : ok())));
  await Promise.all(CLIPS.map(async ([l, kind, name]) => {
    const d = new Float32Array(Math.ceil(END / 1000 * RATE)); turns.forEach((x, i) => turnSound(kind, x.ms, i % 5 + 1, RATE).forEach((v, j) => { d[Math.round(x.at / 1000 * RATE) + j] += v * x.loud; }));
    const raw = path.join(tmp, kind + '.raw'); fs.writeFileSync(raw, Buffer.from(d.map(v => Math.max(-1, Math.min(1, v))).buffer));
    const file = path.join(out, `${l}-${name.toLowerCase().replaceAll(' ', '-')}.mp4`);
    await run(['-f', 'concat', '-i', path.join(tmp, 'list.txt'), '-i', path.join(tmp, `title-${l}.png`), '-f', 'f32le', '-ar', RATE, '-ac', 1, '-i', raw, '-filter_complex', `[0]fps=${FPS},pad=${W}:${H}:(ow-iw)/2:${TOP}:white[a];[a][1]overlay=0:0,format=yuv420p[v]`, '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-crf', 20, '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-t', END / 1000, file].map(String));
    // heard where it is seen? The loudest place in the finished file, near each click
    const back = new Float32Array(new Uint8Array(execFileSync('ffmpeg', ['-v', 'error', '-i', file, '-f', 'f32le', '-ac', '1', '-ar', String(RATE), '-'], { maxBuffer: 1e8 })).buffer);
    const off = turns.map(x => { const want = x.at + x.ms * CLICK_AT, a = Math.round((want - 100) / 1000 * RATE); let m = a; for (let i = a; i < a + .25 * RATE; i++) if (Math.abs(back[i]) > Math.abs(back[m])) m = i; return Math.round(m / RATE * 1000 - want); });
    console.log(path.basename(file), Math.round(fs.statSync(file).size / 1024) + ' KB', (END / 1000).toFixed(1) + ' s', 'click off by ms:', off.join(' '));
  }));
  fs.rmSync(tmp, { recursive: true });
})();
