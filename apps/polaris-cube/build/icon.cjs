// Draws the app's icon from the model, as the app draws the cube: icon.png.   NODE_PATH=$(npm root -g) node build/icon.cjs
const fs = require('fs'), path = require('path'), { open } = require('../test/site.cjs');
(async () => {
  const site = await open(''), p = await site.page(undefined, { at: '' });
  const url = await p.evaluate(async () => { const { draw } = await import('./src/render.js'), { solved } = await import('./src/cube.js'), big = Object.assign(document.createElement('canvas'), { width: 768, height: 768 }), c = Object.assign(document.createElement('canvas'), { width: 192, height: 192 }); draw(big, solved().pose, { yaw: 32, pitch: 27, scale: 240, x: 384, y: 384 }); const g = c.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(big, 0, 0, 192, 192); return c.toDataURL('image/png'); });
  fs.writeFileSync(path.join(__dirname, '../icon.png'), Buffer.from(url.split(',')[1], 'base64')); await site.close();
})().catch(e => { console.error(e); process.exit(2); });
