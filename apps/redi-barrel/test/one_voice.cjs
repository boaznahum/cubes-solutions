// This app has no voice yet (#329). So: nothing asks for a clip, the phone's own voice never speaks, and no text promises a voice. When the clips are there, this becomes the test of the others: one voice at a time.
//   NODE_PATH=$(npm root -g) node test/one_voice.cjs [live]
const { open, ready, next } = require('./site.cjs');
(async () => {
  const site = await open(process.argv[2]); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  for (const he of [false, true]) {
    const p = await site.page(), asked = [], said = []; p.on('request', r => { if (/\.(m4a|mp3|wav)\b|\/voice\//.test(r.url())) asked.push(r.url()); });
    await p.addInitScript(() => { window.spoken = 0; if (window.speechSynthesis) speechSynthesis.speak = () => { window.spoken++; }; }); await p.reload(); await p.waitForFunction(() => document.getElementById('choose').onclick);
    if (he) { await p.click('#lang:visible, .crumb .lang:visible'); await p.waitForTimeout(200); }
    const look = async () => { const t = await p.evaluate(() => [document.body.innerText, ...[...document.querySelectorAll('[aria-label],[title]')].filter(e => e.getClientRects().length).flatMap(e => [e.getAttribute('aria-label') || '', e.title])].join('\n')); said.push(...t.split('\n').filter(x => /\bvoice\b|(^|[\s"])(ה|ב|ל)?קול(?=[\s".,]|$)/i.test(x))); };
    await look(); await p.click('#helpBtn'); await p.waitForSelector('#menu'); await look(); await p.keyboard.press('Escape'); await p.waitForSelector('#menu', { state: 'detached' }); await ready(p, 2); for (let k = 0; k < 9; k++) { await next(p); await look(); }
    const spoken = await p.evaluate(() => window.spoken); ok(!asked.length && !spoken, `${he ? 'Hebrew' : 'English'}: nine pages, ${asked.length} clips asked for, the phone spoke ${spoken} times`); ok(!said.length, `no text about a voice ${[...new Set(said)].slice(0, 4).join(' | ')}`); ok(!p.errors.length, `no errors ${p.errors}`); await p.context().close();
  }
  await site.close(); console.log(bad ? `WRONG: ${bad}` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.log(e); process.exit(1); });
