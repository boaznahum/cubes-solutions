// #71: the six photos <-> "Which one is your cube?" <-> "Is this your cube?": each Back is one page back, "Go on" leads forward again without analyzing, and nothing that the reader did is lost.
//   NODE_PATH=$(npm root -g) node test/ways_back.cjs [OUTDIR] [live]
const path = require('path'), { devices } = require('playwright'), { open, facesOf, photosOf, tap, warned } = require('./site.cjs'), opt = process.argv.slice(2), out = opt.find(o => o !== 'live');
const seen = p => p.evaluate(async () => { await new Promise(r => setTimeout(r, 900)); const c = document.getElementById('checkCube'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let h = 0; for (let i = 0; i < d.length; i += 4) h = h * 31 + (d[i] << 16 | d[i + 1] << 8 | d[i + 2]) | 0; return h; });      // the cube on the page, as the reader sees it
const LOOKS = [['iphone', '', devices['iPhone 13']], ['hebrew', '?he', devices['iPhone 13']], ['small', '', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }]];
(async () => {
  const site = await open(opt.includes('live') ? 'live' : undefined); let bad = 0;
  for (const [name, query, look] of LOOKS) {
    const p = await site.page(query, look), wrong = [], ok = (is, what) => { if (!is) wrong.push(what); }, faults = p => { const e = p.errors.filter(e => !/voice\/he/.test(e)); ok(!e.length, String(e)); }, on = async () => p.evaluate(() => ['photos', 'which', 'check', 'corners', 'guide'].find(s => !document.getElementById(s).hidden)), shot = n => out && p.screenshot({ path: path.join(out, `back-${name}-${n}.png`) });
    if (query) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
    // which pages show the sand clock: after a Back there must be none
    await p.evaluate(() => { window.clocks = 0; new MutationObserver(() => { if (document.getElementById('problem').classList.contains('clock')) window.clocks++; }).observe(document.getElementById('problem'), { attributes: true, attributeFilter: ['class'] }); });
    const clocks = () => p.evaluate(() => window.clocks), come = s => p.waitForSelector(`#${s}:not([hidden])`, { timeout: 60000 }), put = async faces => { await p.setInputFiles('#files', await photosOf(p, faces)); await p.waitForSelector('#check:not([hidden]), #which:not([hidden])', { timeout: 60000 }); };
    // 1. no question: photos <-> "Is this your cube?"
    const plain = await facesOf(p, 3); ok(!(await p.locator('#goOn').isVisible()), '"Go on" without photos'); await put(plain.faces);
    if (await on() === 'check') {
      await p.click('#no'); ok(await on() === 'photos', 'Back does not lead to the photos'); ok(await p.locator('#goOn').isVisible(), 'no "Go on"'); await shot('1-photos'); let n = await clocks();
      ok(await p.evaluate(() => { const r = document.getElementById('goOn').getBoundingClientRect(); return r.top >= 0 && r.bottom <= innerHeight; }), '"Go on" is not on the screen');
      await p.click('#goOn'); ok(await on() === 'check', '"Go on" does not lead to the cube'); ok(await clocks() === n, '"Go on" analyzes again');
      // a colour that is put right stays on the way back and forward
      await tap(p, 'L24'); await p.click('#palette [data-colour=W]'); const c = await seen(p), w = await warned(p); await p.click('#no'); await p.click('#goOn'); ok(await seen(p) === c && await warned(p) === w, 'the changed colour is lost');
      // a photo that is only looked at; and one that is moved: that one is analyzed
      await p.click('#no'); n = await clocks(); await p.locator('#thumbs > div > button').first().click(); await p.click('#cornersOk'); ok(await on() === 'check' && await clocks() === n, 'a photo was only looked at, and all is analyzed again');
      await p.click('#no'); await p.locator('#thumbs > div > button').first().click(); const b = await p.locator('#big').boundingBox(); await p.locator('#big').evaluate(e => { const r = e.getBoundingClientRect(), ev = (t, x, y) => e.dispatchEvent(new PointerEvent(t, { clientX: x, clientY: y, pointerId: 1, bubbles: true })); e.setPointerCapture = () => {}; ev('pointerdown', r.left + r.width / 6, r.top + r.height / 4); ev('pointermove', r.left + r.width / 6, r.top + r.height / 4 + 1); ev('pointerup', 0, 0); });
      await p.click('#cornersOk'); await p.waitForFunction(n => window.clocks > n, n, { timeout: 20000 }).catch(() => ok(false, 'the corners were moved, and nothing is analyzed')); await p.waitForSelector('#check:not([hidden]), #which:not([hidden])', { timeout: 60000 }).catch(() => {});
    } else ok(false, 'cube 3 is asked for');
    // 2. with questions
    const q = await site.page(query, look); if (query) { await q.click('.crumb .lang'); await q.waitForTimeout(300); }
    const n2 = await asked(q); ok(n2 > 0, 'no cube with a question was found');
    async function asked(p) {
      const on = () => p.evaluate(() => ['photos', 'which', 'check'].find(s => !document.getElementById(s).hidden)), faces = await p.evaluate(() => document.querySelectorAll('#faces button').length).then(() => many(p));
      if (!faces) return 0;
      await p.setInputFiles('#files', await photosOf(p, faces)); await p.waitForSelector('#check:not([hidden]), #which:not([hidden])', { timeout: 60000 });
      let asked = 0; const heads = []; while (await on() === 'which') { asked++; heads.push(await p.textContent('#whichHow')); await p.locator('#faces button').last().click(); await p.waitForTimeout(150); }
      const cube = await seen(p);
      for (let k = asked; k > 0; k--) { await p.click(k === asked ? '#no' : '#whichBack'); ok(await on() === 'which' && await p.textContent('#whichHow') === heads[k - 1], `Back ${asked - k + 1} does not lead to question ${k}`); }
      if (asked) { await p.click('#whichBack'); ok(await on() === 'photos', 'Back on the first question does not lead to the photos'); if (out) await p.screenshot({ path: path.join(out, `back-${name}-2-photos.png`) }); await p.click('#goOn'); ok(await on() === 'which' && await p.textContent('#whichHow') === heads[0], '"Go on" does not lead to the first question');
        for (let k = 0; k < asked; k++) { await p.locator('#faces button').last().click(); await p.waitForTimeout(100); } ok(await seen(p) === cube, 'the same answers give another cube');
        await p.click('#no'); await p.locator('#faces button').first().click(); await p.waitForTimeout(100); const other = await on() === 'check' ? await seen(p) : null; ok(!other || other !== cube, 'another answer gives the same cube'); }
      faults(p); return asked;
    }
    /** A cube whose photos fit more than one: the first ready one whose yellow face can be turned. */
    async function many(p) { for (const n of [...Array(24).keys()]) { const is = await p.evaluate(async n => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { fits } = await load('assemble.js'), { ready } = await load('bank.js'), c = ready((await (await fetch('cubes.json')).json())[n]); while (c.colours.F33 !== 'B') c.turn('y'); return fits(c).length; }, n); if (is > 1) return (await facesOf(p, n)).faces; } return null; }
    faults(p); if (wrong.length) bad++; console.log(`${wrong.length ? 'WRONG' : 'ok'}: ${name}: ${wrong.join('; ') || `photos, ${n2} question${n2 > 1 ? 's' : ''}, the cube: back and forward`}`);
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
