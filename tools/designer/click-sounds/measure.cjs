// How the sounds differ, in numbers: the middle pitch of each click, and how loud the slide is beside it; and is the click at its place, does it end in silence?   node measure.cjs
const { turnSound, KINDS, CLICK_AT } = require('./sound.js'), rms = x => Math.sqrt(x.reduce((s, v) => s + v * v, 0) / x.length);
for (const k in KINDS) {
  let bad = '';
  for (const ms of [1417, 850, 654, 500, 283]) { const d = turnSound(k, ms); let m = 0; d.forEach((v, i) => { if (Math.abs(v) > Math.abs(d[m])) m = i; }); if (d.some(Number.isNaN) || Math.abs(m / 44.1 - ms * CLICK_AT) > 30 || Math.max(...d.slice(-200).map(Math.abs)) > .02) bad += ' BAD at ' + ms; }
  const d = turnSound(k, 850), a = Math.round(850 * CLICK_AT * 44.1), w = d.slice(a, a + 2048); let n = 0, t = 0, over = 0;
  for (let f = 200; f < 8000; f += 60) { let x = 0, y = 0; w.forEach((v, i) => { x += v * Math.cos(2 * Math.PI * f * i / 44100); y += v * Math.sin(2 * Math.PI * f * i / 44100); }); const p = x * x + y * y; n += p * f; t += p; }
  w.forEach((v, i) => { if (Math.abs(v) > .08) over = i; });
  console.log(k.padEnd(8), 'pitch', Math.round(n / t), ' heard for ms', Math.round(over / 44.1), ' slide', (rms(d.slice(13230, 22050)) / rms(w)).toFixed(3), bad || ' ok');
}
