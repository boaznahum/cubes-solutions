// The list "Moves" opens and closes again: with its button, which then says Close and is not covered, with the button back, and with a tap on the list. The page stays the same.   NODE_PATH=$(npm root -g) node test/moves_close.cjs 390x664 [he] [OUTDIR]      (one screen a run)
const { open } = require('./site.cjs'), [size, ...rest] = process.argv.slice(2), he = rest.includes('he'), out = rest.find(a => a !== 'he'), [width, height] = size.split('x').map(Number); let bad = 0;
(async () => {
  const site = await open('');
  {
    const p = await site.page({ viewport: { width, height }, deviceScaleFactor: 1, hasTouch: true }, { at: '', before: q => q.addInitScript(h => { try { if (h) localStorage.setItem('polaris-guided-lang', 'he'); } catch {} }, he) }); await p.evaluate(() => { location.hash = 'ready=p09&step=3.1'; }); await p.waitForFunction(() => app.steps.length); await p.waitForTimeout(500);
    const name = `${width} ${he ? 'he' : 'en'}`, say = (ok, t) => { if (!ok) bad++; console.log(ok ? 'ok   ' : 'WRONG', name, t); }, page = () => p.evaluate(() => app.at), was = await page(), shown = () => p.locator('#chart').isVisible(), free = () => p.evaluate(() => { const b = document.getElementById('movesBtn'), r = b.getBoundingClientRect(), t = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2); return (t === b || b.contains(t)) && b.innerText.trim(); });
    const word = await free(); for (const [how, close] of [['its button', () => p.click('#movesBtn')], ['back', () => p.click('#back')], ['a tap on the list', () => p.click('#chart', { position: { x: 20, y: 100 } })]]) {
      await p.click('#movesBtn'); const now = await free(); say(await shown() && now && now !== word, `open, the button: ${now}`);
      if (how === 'its button') { const over = await p.evaluate(() => { const b = document.getElementById('movesBtn').getBoundingClientRect(), hit = e => { const r = e.getBoundingClientRect(); return r.right > b.left + 1 && r.left < b.right - 1 && r.bottom > b.top + 1 && r.top < b.bottom - 1; }, t = document.createRange(), s = document.querySelector('#chart p'); t.selectNodeContents(s); return [...document.querySelectorAll('#chart figure')].some(hit) || [...t.getClientRects()].some(r => hit({ getBoundingClientRect: () => r })); }); say(!over, 'the button covers nothing'); if (out) await p.screenshot({ path: `${out}/moves-${name.replace(' ', '-')}.png` }); }
      await close(); say(!(await shown()) && (await page()) === was && (await free()) === word, `closed with ${how}`);
    }
    if (p.errors.length) say(false, p.errors.join('; '));
  } await site.close(); console.log(bad ? `${bad} WRONG` : 'all right'); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
