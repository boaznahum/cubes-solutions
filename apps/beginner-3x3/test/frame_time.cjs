// How long one frame of a turn takes, in milliseconds.   NODE_PATH=$(npm root -g) [SLOW=6] node test/frame_time.cjs [live]
// This computer draws without a graphics card, so only a comparison says something: this checkout against the site.
const { open } = require('./site.cjs');
(async () => {
  const site = await open(process.argv[2]), p = await site.page(); if (process.env.SLOW) await (await p.context().newCDPSession(p)).send('Emulation.setCPUThrottlingRate', { rate: +process.env.SLOW });
  console.log(await p.evaluate(async () => {
    const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing } = await load('draw.js'), { Cube, SOLVED } = await load('cube.js'), c = document.createElement('canvas'); c.style.width = '360px'; document.body.append(c);
    const d = new Drawing(c), cube = new Cube(SOLVED), g = c.getContext('2d'), t0 = performance.now(); d.show(cube); g.getImageData(0, 0, 1, 1); const first = performance.now() - t0, t = performance.now();
    for (let i = 0; i < 12; i++) { d.show(cube, [{ at: 'UFR', colour: 'orange' }], { axis: 1, layers: [1], angle: i / 8 }); g.getImageData(0, 0, 1, 1); }
    const frame = (performance.now() - t) / 12, signs = [-1, 0, 1].flatMap(x => [-1, 0, 1].map(z => [x, z])).filter(([x, z]) => x || z).map((_, i) => ({ id: 'U' + ['11', '12', '13', '21', '23', '31', '32', '33'][i], kind: 'safe' }));
    d.signs = signs; const u = performance.now(); if (d.badges) for (let i = 0; i < 200; i++) d.badges({ axis: 0, layers: [1], angle: i / 130 }); g.getImageData(0, 0, 1, 1);      // the signs that ride (#276)
    return `first picture ${Math.round(first)} ms, then ${Math.round(frame)} ms a frame, ${c.width} pixels wide; eight signs in a turn: ${((performance.now() - u) / 200).toFixed(2)} ms a frame`;
  })); await site.close(); process.exit(0);
})().catch(e => { console.error(e.message); process.exit(1); });
