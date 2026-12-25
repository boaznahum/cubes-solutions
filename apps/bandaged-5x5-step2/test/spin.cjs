// Six photos that can't tell how the yellow face is turned (after step 2 its whole edge is yellow): the page says so, and a tap on "Turn the yellow face" turns it, until it is the reader's (#53).
//   NODE_PATH=$(npm root -g) node test/spin.cjs [OUT.png]
const { devices } = require('playwright'), { open, facesOf, photosOf, shown, kept } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const site = await open(''), spin = k => (k % 5) * 5 + 4 - Math.floor(k / 5); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  for (const [n, he] of [[14, false], [14, true], [0, false]]) {
    const p = await site.page('', he ? { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } } : devices['iPhone 13']); if (he) { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
    const { colours, faces } = await facesOf(p, n), o = []; [...faces[0].letters].forEach((x, k) => { o[spin(k)] = x; });
    if (faces[0].joins.length) throw new Error('a long tile on the yellow face: turn it too'); faces[0] = { ...faces[0], letters: o.join('') };
    await shown(p, await photosOf(p, faces)); const words = () => p.textContent('#warn'), b = p.locator('#spin button'), name = `cube ${n}${he ? ', Hebrew' : ''}`;
    if (!n) { ok(!(await b.count()) && !(await words()), `${name}: only one way fits, nothing is asked`); await p.context().close(); continue; }
    ok(await b.count() === 1 && /yellow face is turned|הצהובה מסובבת/.test(await words()), `${name}: "${await words()}" "${await b.textContent()}"`); if (out && !he) { await b.scrollIntoViewIfNeeded(); await p.screenshot({ path: out }); }
    // the reader compares: here by the picture of the page itself, with the right cube drawn by the same code
    const right = await p.evaluate(async c => { const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing } = await load('draw.js'), { Cube } = await load('cube.js'), { ready } = await load('bank.js'), e = document.getElementById('checkCube').cloneNode(); document.getElementById('checkCube').after(e); const cube = ready((await (await fetch('cubes.json')).json())[14]); while (cube.colours.F33 !== 'B') cube.turn('y'); new Drawing(e).show(cube); const t = e.toDataURL(); e.remove(); return t; }, colours);
    let taps = 0; while (taps < 5 && await p.evaluate(() => document.getElementById('checkCube').toDataURL()) !== right) { await b.click(); taps++; await p.waitForTimeout(50); }
    ok(taps < 4, `${name}: the right cube after ${taps} taps`); await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])'); const k = (await kept(p)).colours; ok(Object.keys(colours).every(id => k[id] === colours[id]), `${name}: the right cube is started`);
    ok(!p.errors.filter(e => !/voice\/he/.test(e)).length, `${name}: no error`); await p.context().close();
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
