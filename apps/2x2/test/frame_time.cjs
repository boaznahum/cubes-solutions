// How long one frame of a turn takes, in milliseconds.   NODE_PATH=$(npm root -g) node test/frame_time.cjs [live]
// This computer draws without a graphics card, so only a comparison says something: this checkout against the site.
const { open } = require('./site.cjs');
(async () => {
  const site = await open(process.argv[2]), p = await site.page();
  console.log(await p.evaluate(async () => {
    const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing } = await load('draw.js'), { Cube, SOLVED } = await load('cube.js'), c = document.createElement('canvas'); c.style.width = '360px'; document.body.append(c);
    const d = new Drawing(c), cube = new Cube(SOLVED), g = c.getContext('2d'), t0 = performance.now(); d.show(cube); g.getImageData(0, 0, 1, 1); const first = performance.now() - t0, t = performance.now();
    for (let i = 0; i < 12; i++) { d.show(cube, [{ at: 'UFR', colour: 'orange' }], { axis: 1, layers: [.5], angle: i / 8 }); g.getImageData(0, 0, 1, 1); }
    return `first picture ${Math.round(first)} ms, then ${Math.round((performance.now() - t) / 12)} ms a frame, ${c.width} pixels wide`;
  })); await site.close(); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
