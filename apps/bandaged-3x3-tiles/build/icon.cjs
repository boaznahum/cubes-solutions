// The picture of the app and, until it has its own, of the guide in the lists: the solved cube as the app draws it -> icon.png.   NODE_PATH=$(npm root -g) node build/icon.cjs
const fs = require('fs'), path = require('path'), { open } = require('../test/site.cjs');
(async () => {
  const app = await open(''), p = await app.page(390, 664, { deviceScaleFactor: 4 });
  const url = await p.evaluate(async () => {
    const { Drawing } = await import('./src/draw.js'), { solvedFrom, GUIDE } = await import('./src/solved.js'), { lookIs } = await import('./src/render.js'), get = f => fetch(GUIDE + f).then(r => r.json()); lookIs(await get('look.json'));
    const big = document.createElement('canvas'); big.style.cssText = 'position:fixed;left:0;top:0;width:192px'; document.body.append(big); new Drawing(big, true).show(solvedFrom(await get('cube.json')));
    const c = Object.assign(document.createElement('canvas'), { width: 192, height: 192 }), k = 192 / big.height, g = c.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(big, (192 - big.width * k) / 2, 0, big.width * k, 192); return c.toDataURL('image/png');
  });
  fs.writeFileSync(path.join(__dirname, '../icon.png'), Buffer.from(url.split(',')[1], 'base64')); await app.close();
})().catch(e => { console.error(e); process.exit(2); });
