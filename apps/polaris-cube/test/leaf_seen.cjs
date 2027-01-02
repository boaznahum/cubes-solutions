// Which leaf places are really seen on the cube in the turning position: how many pixels change if only this leaf goes grey. draw.js (SEEN) puts an arrow there, else on the floating face.   NODE_PATH=$(npm root -g) node test/leaf_seen.cjs
const { open } = require('./site.cjs');
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 1 }, { at: '#learn=moves&step=corners' }); await p.waitForFunction(() => app.steps.length);
  console.log(JSON.stringify(await p.evaluate(async () => {
    const { draw } = await import('./src/render.js'), { solved, step } = await import('./src/cube.js'), { OPEN } = await import('./src/way.js'), { leafPlace } = await import('./src/see.js'), { GUIDE } = await import('./src/guide.js'), cube = step(solved(), OPEN).next, out = {}, el = document.createElement('canvas'); el.width = el.height = 300;
    const shot = grey => { const g = el.getContext('2d'); g.clearRect(0, 0, 300, 300); draw(el, cube.pose, { ...GUIDE.view, scale: 80, x: 150, y: 150, grey }); return g.getImageData(0, 0, 300, 300).data; }, all = shot(() => false);
    for (const q of Object.keys(cube.pose).filter(q => q.startsWith('leaf'))) { const one = shot(x => x === q); let n = 0; for (let i = 0; i < one.length; i += 4) if (Math.abs(one[i] - all[i]) + Math.abs(one[i + 1] - all[i + 1]) + Math.abs(one[i + 2] - all[i + 2]) > 30) n++; out[leafPlace(cube, q)] = n; }
    return Object.entries(out).sort((a, b) => b[1] - a[1]);
  }))); await site.close();
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
