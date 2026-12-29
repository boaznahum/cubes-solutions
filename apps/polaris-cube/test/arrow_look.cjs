// The arrows of every kind of movement and the guiding in the dark, for the eye, no test:   NODE_PATH=$(npm root -g) node test/arrow_look.cjs OUTDIR
const path = require('path'), { open } = require('./site.cjs');
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width: 390, height: 664 }, colorScheme: 'dark' }, { at: '' }); await p.click('#choose'); await p.click('#list button:nth-child(11)'); await p.click('#pause');
  for (const [name, m] of Object.entries({ half: { kind: 'all', what: 60 }, back: { kind: 'all', what: -60 }, 'right-up': { kind: 'turn', what: 'URF' }, 'right-down': { kind: 'turn', what: "URF'" }, left: { kind: 'hold', what: 'UR' }, twist: { kind: 'twist', what: "drf'" }, over: { kind: 'hold', what: 'FD' }, 'half-round': { kind: 'hold', what: 'UB' } })) {
    await p.evaluate(async m => { const { arrows } = await import('./src/arrows.js'), { camera } = await import('./src/render.js'), { step } = await import('./src/cube.js'), d = app.drawing; d.stop(); const c = app.steps[0].cube, open = step(c, { kind: 'all', what: 60 }).next; d.arrows = arrows(m, camera(32, 27).slice(6)).map(pts => ({ pts })); d.show(m.what === 60 ? c : open, []); }, m);
    await p.screenshot({ path: path.join(process.argv[2], `arrow-${name}.png`), clip: { x: 0, y: 260, width: 390, height: 340 } });
  }
  console.log(p.errors.join('\n') || 'no error'); await site.close();
})().catch(e => { console.error(e); process.exit(2); });
