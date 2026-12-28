// By hand (#189): a square changed on "Is this your cube?" must still be changed after Back, also after a reload there, also in a browser that keeps nothing.
//   NODE_PATH=$(npm root -g) node tools/2x2/qa/by_hand_back.cjs [ADDRESS, the live site]
const { chromium } = require('playwright'), app = '../../../apps/2x2/', url = process.argv[2] || 'https://boaznahum.github.io/cubes-solutions/apps/2x2/';
(async () => {
  const T = require(app + 'test/hand_cube.cjs').real(await import(app + 'src/cube.js')), { SIDES } = await import(app + 'src/hand.js'), b = await chromium.launch(); let bad = 0;
  const all = p => p.evaluate(() => { const l = {}; document.querySelectorAll('#hand .sides button').forEach((s, i) => { l[i] = [...s.querySelectorAll('i')].map(x => getComputedStyle(x).backgroundColor).join(' '); }); return JSON.stringify(l); });
  await Promise.all([[false, false], [true, false], [true, true]].map(async ([reload, nothing]) => {
    const p = await b.newPage({ viewport: { width: 390, height: 780 }, isMobile: true, hasTouch: true }); p.setDefaultTimeout(15000);
    if (nothing) await p.addInitScript(() => { Storage.prototype.setItem = () => { throw new Error('full'); }; Storage.prototype.getItem = () => null; });
    await p.goto(url, { waitUntil: 'networkidle' }); await p.click('#byHand');
    for (const s of SIDES) { for (const [id] of s.cells) { await p.click(`#hand [data-key=colour${T[id]}]`); await p.click(`#hand .face [data-key=${id}]`); } if (s === SIDES[5]) p.was = await all(p); await p.click('#hand [data-do=on]'); }
    await p.waitForSelector('#check:not([hidden])'); const r = await p.locator('#checkCube').boundingBox(); await p.mouse.click(r.x + r.width * .5, r.y + r.height * .4);
    await p.evaluate(() => [...document.querySelectorAll('#palette button')].find(x => !x.disabled && x.getAttribute('aria-pressed') !== 'true').click()); await p.waitForTimeout(300);
    if (reload) { await p.reload({ waitUntil: 'networkidle' }); await p.waitForSelector('#check:not([hidden])'); }
    await p.click('#no'); await p.waitForTimeout(500); const there = await p.isVisible('#hand'), now = there && await all(p), a = there ? [p.was, now].map(x => x.match(/rgba?\([^)]*\)/g)) : [[], []], n = a[0].filter((x, i) => x !== a[1][i]).length, ok = n === 1; bad += !ok;
    console.log(`${ok ? 'ok   ' : 'WRONG'} changed${reload ? ', reloaded' : ''}${nothing ? ', nothing kept' : ''}, Back: ${!there ? 'not on the page by hand' : n === 0 ? 'the old colour again' : n === 1 ? 'the change is there' : n + ' squares are other ones'}`);
  }).map(x => x.catch(e => { bad++; console.log('WRONG stopped:', e.message.split('\n')[0]); })));
  await b.close(); process.exit(bad ? 1 : 0);
})();
