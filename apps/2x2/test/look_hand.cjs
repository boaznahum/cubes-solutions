// Pictures of the page "Enter your cube" (#189): empty, half full, with a fault, full; on phones of 320 and 390, light and dark, English and Hebrew.   node test/look_hand.cjs OUTDIR
const { open } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const s = await open(''), { CELLS } = await import('../src/cube.js'), { SIDES, possible } = await import('../src/hand.js');
  // the cube of the six real photos of 2026-12-27, side by side: what each photo shows, turned as the reader holds it
  const T = require('./hand_cube.cjs').real(await import('../src/cube.js'));
  for (const [w, h, dark, he] of [[320, 568, false, false], [390, 780, true, false], [320, 568, false, true], [390, 780, false, true]]) {
    const p = await s.page('', { viewport: { width: w, height: h }, deviceScaleFactor: 2, colorScheme: dark ? 'dark' : 'light', isMobile: true, hasTouch: true }); if (he) await p.click('#lang');
    const shot = async n => { await p.waitForTimeout(400); await p.screenshot({ path: `${out}/${he ? 'he' : 'en'}-${w}-${n}.png` }); };
    await shot('0first'); await p.click('#byHand'); await shot('1empty');
    const put = async id => { await p.click(`#hand [data-key=colour${T[id]}]`); await p.click(`#hand .face [data-key=${id}]`); };
    for (const side of SIDES.slice(0, 2)) { for (const [id] of side.cells) await put(id); await p.click('#hand [data-do=on]'); await p.waitForTimeout(1500); }
    await put(SIDES[2].cells[0][0]); await put(SIDES[2].cells[2][0]); await shot('2half');
    const id = SIDES[2].cells[0][0], was = T[id]; { const there = Object.fromEntries([...SIDES[0].cells, ...SIDES[1].cells, SIDES[2].cells[0], SIDES[2].cells[2]].map(([i]) => [i, T[i]])); T[id] = [...'WYBRGO'].find(k => k !== was && possible({ ...there, [id]: k }).why) || 'W'; } await put(id); T[id] = was; await shot('3fault'); await put(id);
    for (const side of SIDES.slice(2)) { for (const [i] of side.cells) if (!(await p.getAttribute(`#hand .face [data-key=${i}]`, 'class')).includes('has')) await put(i); if (side !== SIDES[5]) { await p.click('#hand [data-do=on]'); await p.waitForTimeout(2200); } }
    await shot('4full'); await p.click('#hand [data-do=on]'); await shot('5check');
    console.log(w, he, await p.evaluate(() => [document.documentElement.scrollWidth, document.querySelector('#check').hidden, document.querySelector('#warn').textContent, location.hash].join(' ')), CELLS.length);
  }
  process.exit();
})();
