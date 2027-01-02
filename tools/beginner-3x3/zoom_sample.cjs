// The cube of the 3x3 app grows and shrinks where other hidden faces come (#258): a film of it for Boaz, and how smooth it is on a slow processor.
//   export NODE_PATH=$(npm root -g)
//   node tools/beginner-3x3/zoom_sample.cjs film OUT.mp4         three changes, each from the page before it, at their true speed, 60 pictures a second: the page's clock is turned on by hand, picture by picture, so a slow machine films it right too
//   node tools/beginner-3x3/zoom_sample.cjs measure [COMMIT]     pictures a second during the change, as fast as this machine draws, with the processor slowed 1, 4 and 6 times; COMMIT: with the draw.js of that commit, to compare
// The film goes in Drive or to Boaz, never in git.
const { open } = require('../../apps/beginner-3x3/test/site.cjs'), { execFileSync, spawn } = require('child_process'), path = require('path'), fs = require('fs'), [mode, arg] = process.argv.slice(2), ROOT = path.join(__dirname, '../..');
const PHONE = { viewport: { width: 390, height: 664 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }, SHOWN = [[64, '3.4'], [75, '4a.1'], [92, '4b.2']];      // the pages of the ready cube c06 that begin with a change, and a step shortly before: two faces -> none, none -> left, left -> all three
const silent = p => p.evaluate(() => localStorage.setItem('beginner-3x3-sound', JSON.stringify({ time: Date.now(), on: false }))), at = p => p.evaluate(() => +decodeURIComponent(location.hash).split(';')[2].split('.')[0]);
const FPS = 60;
/** One change, in a page and a file of its own. page: it begins with the change; link: a step not long before it. */
async function clip(site, [page, link], file) {
  const p = await site.page('', PHONE); await silent(p); await p.goto('about:blank'); await p.goto(site.url + '#ready=c06&step=' + link); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(500);
  await p.clock.install(); await p.clock.pauseAt(Date.now() + 2000);
  const tap = () => p.evaluate(() => document.getElementById('next').click()), idle = () => p.evaluate(() => !document.getElementById('next').disabled && document.getElementById('pause').getAttribute('aria-label') === 'Repeat');
  for (let k = 0; !(await at(p) === page - 1 && await idle()); k++) { if (k > 300 || await at(p) >= page) throw new Error(`page ${page - 1} doesn't come, it is ${await at(p)}`); if (await idle()) await tap(); await p.clock.fastForward(900); await p.clock.runFor(34); }
  const out = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', file], { stdio: ['pipe', 'inherit', 'inherit'] }), done = new Promise(r => out.on('close', r));
  const shot = async (times = 1) => { const b = await p.screenshot({ type: 'jpeg', quality: 92 }); for (let k = 0; k < times; k++) if (!out.stdin.write(b)) await new Promise(r => out.stdin.once('drain', r)); };
  await shot(FPS * .7); await tap(); let t = 0; for (let k = 1; k <= FPS * 1.1; k++) { const to = Math.round(k * 1000 / FPS); await p.clock.runFor(to - t); t = to; await shot(); } await shot(FPS * .5);
  out.stdin.end(); await done; console.log(`page ${page}: "${await p.textContent('#title')}"${p.errors.length ? ' ERRORS ' + p.errors : ''}`);
}
async function film(site) {
  const files = SHOWN.map((_, i) => `${arg}.${i}.mp4`); await Promise.all(SHOWN.map((s, i) => clip(site, s, files[i])));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', ...files.flatMap(f => ['-i', f]), '-filter_complex', `concat=n=${files.length}:v=1`, '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', arg]); files.forEach(f => fs.unlinkSync(f));
}
async function measure(site) {
  for (const slow of [1, 4, 6]) {
    const p = await site.page('', { ...PHONE, deviceScaleFactor: 3 }); await silent(p);
    if (arg) await p.route('**/beginner-3x3/src/draw.js', r => r.fulfill({ contentType: 'text/javascript', body: execFileSync('git', ['-C', ROOT, 'show', `${arg}:apps/beginner-3x3/src/draw.js`]) }));
    await p.goto('about:blank'); await p.goto(site.url + '#ready=c06&step=4a'); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(1500);
    await p.evaluate(async () => { const { Drawing: { prototype: D } } = await import(new URL('src/draw.js', location.href.split('#')[0]).href), { look } = D; window.runs = []; D.look = async function (...a) { const l = [performance.now()], n = this.next; this.next = async function () { await n.call(this); l.push(performance.now()); }; const ok = await look.apply(this, a); delete this.next; if (l.length > 2) window.runs.push(l); return ok; }; });
    await (await p.context().newCDPSession(p)).send('Emulation.setCPUThrottlingRate', { rate: slow });
    for (const step of ['5', '4a', '4b', '4a', '5']) { await p.evaluate(h => { location.hash = h; }, `ready=c06&step=${step}`); await p.waitForTimeout(2500); }
    const runs = await p.evaluate(() => window.runs), gaps = runs.flatMap(l => l.slice(2).map((t, i) => t - l[i + 1])), first = runs.map(l => l[1] - l[0]), sorted = [...gaps].sort((a, b) => a - b);
    console.log(`${slow} times slower: ${runs.length} changes, ${(1000 * gaps.length / gaps.reduce((a, b) => a + b, 0)).toFixed(0)} pictures a second; the longest wait between two ${Math.max(...gaps).toFixed(0)} ms, 95 of 100 under ${sorted[Math.floor(sorted.length * .95)].toFixed(0)} ms; before the first ${Math.max(...first).toFixed(0)} ms${p.errors.length ? ' ERRORS ' + p.errors : ''}`); await p.context().close();
  }
}
(async () => { if (!(mode === 'film' && arg || mode === 'measure')) { console.error('film OUT.mp4 | measure [COMMIT]'); process.exit(2); } const site = await open(); await (mode === 'film' ? film : measure)(site); await site.close(); })().catch(e => { console.error(e.message); process.exit(1); });
