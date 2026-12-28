// Pictures of "By hand" to look at (#188): empty, half full, a fault, all there, on phones and in Hebrew; four pages at a time.   NODE_PATH=$(npm root -g) node test/hand_look.cjs OUTDIR
const { open } = require('./site.cjs'), out = process.argv[2];
(async () => {
  const s = await open('', false), { SIDES } = await import('../src/hand.js'), { Cube, SOLVED } = await import('../src/cube.js'), real = new Cube(SOLVED).turn("R L' y R side L R' y L").colours;
  const look = async ([w, h, he, dark]) => {
    const p = await s.page('', { viewport: { width: w, height: h }, isMobile: w < 1000, hasTouch: w < 1000, colorScheme: dark ? 'dark' : 'light' }), name = `${out}/${w}${he ? '-he' : ''}${dark ? '-dark' : ''}`, shot = async (n, ms = 200) => { await p.waitForTimeout(ms); await p.screenshot({ path: `${name}-${n}.png` }); };
    const put = async (id, k = real[id]) => { await p.click(`#hand [data-key=colour${k}]`); await p.locator(`#hand .face [data-key=${id}]`).evaluate(e => e.click()); }; if (he) await p.click('#lang'); await shot('0-first'); await p.click('#byHand'); await shot('1-empty');
    for (const [id] of SIDES[0].cells) await put(id); await p.click('#hand [data-do=on]'); for (const [id] of SIDES[1].cells.slice(0, 3)) await put(id); await shot('2-half', 2000); await put(SIDES[1].cells[0][0], real[SIDES[0].cells[1][0]]); await shot('3-fault');
    for (let n = 1; n < 6; n++) { await p.click(`#hand [data-key=side${n}]`); for (const [id] of SIDES[n].cells) if (n > 1 || id === SIDES[1].cells[0][0] || SIDES[1].cells.findIndex(c => c[0] === id) > 2) await put(id); } await shot('4-full', 3000); await p.click('#hand [data-do=on]'); await shot('5-check', 500); if (p.errors.length) console.log(name, p.errors); await p.close();
  }, todo = [[390, 780], [390, 780, false, true], [320, 568], [320, 568, true], [667, 375], [1200, 800]];
  await Promise.all([1, 2, 3, 4].map(async () => { for (let x; (x = todo.shift());) await look(x); })); await s.close();
})().catch(e => { console.error(e); process.exit(1); });
