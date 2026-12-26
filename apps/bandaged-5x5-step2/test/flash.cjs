// The 3x3's squares flash in cyan at the start of steps 1 and 5 (#93): on a phone set to "reduce motion" they stay; Pause holds them; ">>" leaves them.   NODE_PATH=$(npm root -g) node test/flash.cjs [live]
const { open, ready } = require('./site.cjs'), { devices } = require('playwright');
(async () => {
  const s = await open(process.argv[2]); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  await Promise.all(['reduce motion', 'pause', '>>'].map(async name => {
    const p = await s.page('', { ...devices['iPhone 13'], ...(name === 'reduce motion' ? { reducedMotion: 'reduce' } : {}) }), look = () => p.evaluate(() => [...document.querySelectorAll('#guide canvas')].find(c => c.clientWidth).toDataURL()), says = (t, ms = 25000) => p.waitForFunction(t => document.getElementById('subtitle').textContent.startsWith(t), t, { timeout: ms }).then(() => true, () => false);
    const nr = await p.evaluate(async () => (await (await fetch('cubes.json')).json()).findIndex(c => /^Step 5/.test(c.name))); await ready(p, nr);
    for (let k = 0; k < 6 && !/back to/.test(await p.textContent('#title')); k++) { await p.click('#next'); await p.waitForTimeout(300); }
    ok(await says('Back to the 3x3'), `${name}: the sentence comes`);
    if (name === '>>') { await p.click('#fast'); await p.waitForFunction(() => !/back to/.test(document.getElementById('title').textContent), null, { timeout: 8000 }).then(() => ok(true, '>>: goes on at once'), () => ok(false, '>>: stays in the flashing')); }
    else {
      if (name === 'pause') { await p.waitForTimeout(150); const a = await look(); await p.waitForTimeout(330); ok(a !== await look(), 'it flashes'); await p.click('#pause'); await p.waitForTimeout(400); }
      const l = []; for (let k = 0; k < 4; k++) { l.push(await look()); await p.waitForTimeout(170); } ok(l.every(x => x === l[0]), `${name}: nothing flashes`); if (name === 'pause') await p.click('#pause');
      ok(await says('R becomes Rw'), `${name}: then it goes on`);
    }
    ok(!p.errors.length, `${name}: errors: ${p.errors.join('; ') || 'none'}`);
  }));
  await s.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
