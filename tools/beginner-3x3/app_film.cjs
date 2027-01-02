// The real app filmed, with each click that it plays (#274) and the spoken voice laid on the film: a browser films without sound. Needs ffmpeg.
//   NODE_PATH=$(npm root -g) node app_film.cjs OUTPUT-FOLDER '#ready=c05&step=2.2' 36      -> OUTPUT-FOLDER/demo.mp4, 36 seconds
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const root = path.resolve(__dirname, '../..'), out = path.resolve(process.argv[2]), HASH = process.argv[3], LONG = +process.argv[4] * 1000, RATE = 44100;
const TYPE = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml' };
const server = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPE[f.split('.').pop()] || 'application/octet-stream' }); r.end(/beginner-3x3.index.html$/.test(f) && f.includes('apps') ? fs.readFileSync(f, 'utf8').replace(/(<meta name=.viewport. content=.)[^"']*/, '$1width=390') : fs.readFileSync(f)); });
const wavOf = f => { const w = path.join(out, 'wav', path.basename(f, '.m4a') + '.wav'); fs.mkdirSync(path.dirname(w), { recursive: true }); if (!fs.existsSync(w)) execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', f, '-ar', String(RATE), '-ac', '1', '-c:a', 'pcm_s16le', w]); return w; };
server.listen(0, async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }), size = { width: 780, height: 1520 };
  const cx = await b.newContext({ viewport: size, deviceScaleFactor: 1, isMobile: true, hasTouch: true, recordVideo: { dir: path.join(out, 'raw'), size: { width: 780, height: 1520 } } }), p = await cx.newPage();
  p.on('pageerror', e => console.log('ERROR', e.message));
  await p.addInitScript(() => { window.spoken = []; window.heard = []; const gains = new WeakMap(), link = AudioNode.prototype.connect; AudioNode.prototype.connect = function (to, ...a) { (this.to ||= []).push(to); return link.call(this, to, ...a); };
    const start = AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start = function (...a) { let loud = 1, n = this; while (n) { if (n.gain) loud *= n.gain.value; n = n.to?.[0]; } window.heard.push([Date.now(), 'click', loud, [...this.buffer.getChannelData(0)], this.buffer.sampleRate]); return start.apply(this, a); }; const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { if (!this.hooked) { this.hooked = 1; const log = t => () => window.spoken.push([Date.now(), t, this.src, this.currentTime, this.playbackRate]); this.addEventListener('playing', log('on')); this.addEventListener('pause', log('off')); this.addEventListener('ended', log('off')); } return play.call(this); }; });
  await p.route('**/voice/*.m4a*', r => r.fulfill({ contentType: 'audio/wav', body: fs.readFileSync(wavOf(path.join(root, new URL(r.request().url()).pathname))) }));
  await p.goto(`http://localhost:${server.address().port}/apps/beginner-3x3/${HASH}`);
  await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(1200);
  const mark = await p.evaluate(() => new Promise(ok => { const d = document.createElement('div'); d.style.cssText = 'position:fixed;inset:0;background:#f0f;z-index:99999'; document.body.append(d); requestAnimationFrame(() => requestAnimationFrame(() => { const t = Date.now(); setTimeout(() => { d.remove(); ok(t); }, 500); })); }));
  const end = Date.now() + LONG; let n = 0;
  while (Date.now() < end) { const can = await p.evaluate(() => { const e = document.querySelector('#next'); return e && !e.disabled; }); if (can) { await p.waitForTimeout(500); await p.click('#next').catch(() => {}); n++; } await p.waitForTimeout(200); }
  const { heard, spoken, now } = await p.evaluate(() => ({ heard: window.heard || [], spoken: window.spoken, now: Date.now() }));
  const v = p.video(); await cx.close(); const raw = await v.path(); await b.close(); server.close();
  // where the mark is in the film
  const px = execFileSync('ffmpeg', ['-v', 'error', '-i', raw, '-t', '20', '-vf', 'fps=50,scale=1:1,format=rgb24', '-f', 'rawvideo', '-'], { maxBuffer: 1e8 }); let first = -1, last = -1;
  for (let i = 0; i * 3 < px.length; i++) if (px[i * 3] > 200 && px[i * 3 + 1] < 60 && px[i * 3 + 2] > 200) { if (first < 0) first = i; last = i; }
  if (first < 0) throw new Error('no mark in the film');
  const cut = last / 50 + .06, t0 = mark + (cut - first / 50) * 1000, len = (now - t0) / 1000, mix = new Float32Array(Math.ceil((len + 1) * RATE));
  const clicks = heard; clicks.forEach(([t, , loud, s, rate]) => { const at = Math.round((t - t0) / 1000 * RATE), n = Math.floor(s.length * RATE / rate); for (let j = 0; j < n; j++) if (at + j >= 0 && at + j < mix.length) mix[at + j] += s[Math.floor(j * rate / RATE)] * loud; });
  spoken.forEach(([t, what, src, c, rate], i) => { if (what !== 'on' || !/m4a/.test(src)) return; const off = spoken.slice(i + 1).find(x => x[1] === 'off'), till = off ? off[0] : now, w = fs.readFileSync(wavOf(path.join(root, new URL(src).pathname))), a = new Int16Array(w.buffer.slice(w.byteOffset + 78, w.byteOffset + w.length - (w.length % 2))), at = Math.round((t - t0) / 1000 * RATE);
    for (let j = 0; j < (till - t) / 1000 * RATE; j++) { const k = Math.round(c * RATE + j * rate); if (k >= a.length) break; if (at + j >= 0 && at + j < mix.length) mix[at + j] += a[k] / 32768 * .9; } });
  fs.writeFileSync(path.join(out, 'mix.raw'), Buffer.from(mix.map(v => Math.max(-1, Math.min(1, v))).buffer));
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(cut), '-i', raw, '-f', 'f32le', '-ar', String(RATE), '-ac', '1', '-i', path.join(out, 'mix.raw'), '-t', String(len), '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', path.join(out, 'demo.mp4')]);
  console.log({ next: n, clicks: clicks.length, at: clicks.map(c => ((c[0] - t0) / 1000).toFixed(1)).join(' '), loud: [...new Set(heard.map(h => h[2].toFixed(2)))].join(' '), sentences: spoken.filter(s => s[1] === 'on').length, len });
});
