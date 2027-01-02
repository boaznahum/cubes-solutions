// A clip that hangs (#207), in a real browser: the server sends nothing, or half of a clip, and then stops. All cases side by side, about 15 seconds.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/voice_hangs.cjs
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const root = path.join(__dirname, '../..');
const real = Buffer.alloc(44 + 48000 * 4 * 5); real.write('RIFF', 0); real.writeUInt32LE(real.length - 8, 4); real.write('WAVEfmt ', 8); real.writeUInt32LE(16, 16);      // a tone of 5 seconds: the test browser can't play the .m4a of the apps
real.writeUInt16LE(1, 20); real.writeUInt16LE(2, 22); real.writeUInt32LE(48000, 24); real.writeUInt32LE(192000, 28); real.writeUInt16LE(4, 32); real.writeUInt16LE(16, 34); real.write('data', 36); real.writeUInt32LE(real.length - 44, 40);
for (let i = 0; i < 480000; i++) real.writeInt16LE(Math.round(3000 * Math.sin(i / 36)), 44 + 2 * i);
const list = JSON.stringify({ Good: 'good.wav', Nothing: 'nothing.wav', Half: 'half.wav', Missing: 'missing.wav' });
const server = http.createServer((q, a) => {
  const u = q.url.split('?')[0], send = (type, body) => { a.writeHead(200, { 'content-type': type }); a.end(body); };
  if (u === '/') return send('text/html', '<!doctype html>'); if (u.endsWith('index.json')) return send('application/json', list);
  if (u.endsWith('good.wav')) return send('audio/wav', real);
  if (u.endsWith('half.wav')) { a.writeHead(200, { 'content-type': 'audio/wav', 'content-length': real.length }); return a.write(real.subarray(0, real.length >> 1)); }
  if (u.endsWith('nothing.wav')) return;
  if (u.endsWith('.js') && fs.existsSync(path.join(root, u))) return send('text/javascript', fs.readFileSync(path.join(root, u)));
  a.writeHead(404); a.end();
}).listen(0, async () => {
  const at = `http://localhost:${server.address().port}`, browser = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); let bad = 0;
  const say = async text => { const page = await (await browser.newContext()).newPage(); await page.goto(at); return page.evaluate(async text => {
    const { Voice } = await import('/apps/shared/voice.js'), v = new Voice(() => {}); v.hang = 3000; v.time = () => 500; await v.load('/v/index.json');
    const t = performance.now(), end = await Promise.race([v.say([text]), new Promise(r => setTimeout(() => r('hangs'), 40000))]); return { end, ms: Math.round(performance.now() - t), length: v.audio.duration, played: v.audio.currentTime }; }, text); };
  const all = await Promise.all(['Good', 'Nothing', 'Half', 'Missing'].map(async t => [t, await say(t)]));
  for (const [t, r] of all) {
    const right = r.end === true && { Good: Math.abs(r.ms / 1000 - r.length) < 1.5, Nothing: r.ms > 3300 && r.ms < 5000, Half: r.played > 0.3 && r.ms > 3500 + r.played * 1000 - 300 && r.ms < 6000 + r.played * 1000, Missing: r.ms < 2000 }[t];
    console.log(`${right ? 'ok' : 'WRONG'}: ${t}: ${JSON.stringify(r)}`); if (!right) bad++;
  }
  await browser.close(); server.closeAllConnections(); server.close(); process.exit(bad ? 1 : 0);
});
