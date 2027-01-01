// Pictures to look at: the guiding at each step, with the hidden faces of that page and the size of the cube (#258, #268), side by side for each phone, a tablet and a computer.   NODE_PATH=$(npm root -g) node test/view_look.cjs FOLDER [live]
// Each is the first page of its step a moment after it opened (an outline is on the cube then). Only for the eyes: never to git.
const { open } = require('./site.cjs'), fs = require('fs'), path = require('path'), [folder, address] = process.argv.slice(2);
if (!folder) { console.error('node test/view_look.cjs FOLDER [live]'); process.exit(2); }
const SIZES = [[390, 664, 0], [320, 568, 1], [740, 360, 0], [820, 1180, 0], [1280, 800, 0]], STEPS = ['', '1.2', '2.1', '3.1', '4a', '4b', '5', '6'];
(async () => {
  const site = await open(address); fs.mkdirSync(folder, { recursive: true });
  await Promise.all(SIZES.map(async ([width, height, he]) => {
    const look = { viewport: { width, height }, deviceScaleFactor: 1, hasTouch: true, isMobile: true }, shots = [], p = await site.page('', look); if (he) await p.click('#lang');
    for (const step of STEPS) { await p.evaluate(h => { location.hash = h; }, `ready=${/^6/.test(step) ? 'c07' : 'c06'}${step && '&step=' + step}`); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(2600); await p.evaluate(() => { const b = document.getElementById('pause'); if (!b.disabled) b.click(); }); await p.waitForTimeout(300); shots.push((await p.screenshot()).toString('base64')); }
    if (p.errors.length) console.log(width, p.errors);
    const cols = width > height ? 2 : 4, q = await site.page('', { viewport: { width: (width + 6) * cols, height: (height + 6) * Math.ceil(shots.length / cols) }, deviceScaleFactor: 1 });
    await q.setContent(`<body style="margin:0;background:#c0c;display:flex;flex-wrap:wrap;gap:6px">${shots.map(x => `<img width=${width} src="data:image/png;base64,${x}">`).join('')}`); await q.waitForTimeout(200); await q.screenshot({ path: path.join(folder, `${width}.png`) });
  }));
  await site.close();
})().catch(e => { console.error(e.message); process.exit(1); });
