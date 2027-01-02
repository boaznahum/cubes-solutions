// What there is room for: the outline of the puzzle in the turning position from one or more points of view, and the box of the drawing with the buttons over it, on each screen. For tools/polaris-cube/shadow_places.py, which looks for the best places of the hidden faces.
//   NODE_PATH=$(npm root -g) node test/shadow_room.cjs OUT.json [YAW,PITCH ...]
const { open } = require('./site.cjs'), fs = require('fs'), [out, ...views] = process.argv.slice(2);
(async () => {
  const site = await open(''), rooms = {}, masks = {};
  for (const [w, h] of [[390, 664], [390, 780], [320, 568], [844, 390]]) {
    const p = await site.page({ viewport: { width: w, height: h }, hasTouch: true }, { at: '#ready=p07&step=2.1' }); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(1500);
    rooms[`${w}x${h}`] = await p.evaluate(() => { const r = document.getElementById('cube').getBoundingClientRect(), rel = b => { const q = b.getBoundingClientRect(); return [q.left - r.left, q.top - r.top, q.width, q.height].map(Math.round); }; return { box: [Math.round(r.width), Math.round(r.height)], buttons: [...document.querySelectorAll('#pace button, #tips button, #help button, #cubebox button, #cubebox > div')].filter(b => b.offsetParent && b.getBoundingClientRect().width).map(b => [b.id || b.textContent.trim(), ...rel(b)]), s: app.drawing.s / (app.drawing.el.width / r.width) }; });
    if (w === 390 && h === 664) for (const v of (views.length ? views : ['-25,22'])) masks[v] = await p.evaluate(async ([yaw, pitch]) => {
      const { draw } = await import('./src/render.js'), { step, solved } = await import('./src/cube.js'), { OPEN } = await import('./src/way.js'), c = document.createElement('canvas'); c.width = c.height = 400; draw(c, step(solved(), OPEN).next.pose, { yaw, pitch, scale: 100, x: 200, y: 200 });
      const d = c.getContext('2d').getImageData(0, 0, 400, 400).data, rows = []; for (let y = 0; y < 400; y++) { let a = [], on = false; for (let x = 0; x <= 400; x++) { const is = x < 400 && d[(y * 400 + x) * 4 + 3] > 60; if (is !== on) { a.push(x); on = is; } } rows.push(a); } return rows; }, v.split(',').map(Number));
    await p.context().close();
  }
  fs.writeFileSync(out, JSON.stringify({ rooms, masks })); console.log(JSON.stringify(rooms)); await site.close(); process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
