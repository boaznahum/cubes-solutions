// Six photos in very different light: if a good cube is blamed, the page must say that the light may be the reason (Boaz, 2026-12-25). Two made-up cubes that are blamed so (test/photos.py DIR uneven).
//   NODE_PATH=$(npm root -g) node test/light.cjs DIR/black [OUTDIR]      DIR/black: made by test/make_photos.py; OUTDIR: for pictures
const path = require('path'), fs = require('fs'), { devices } = require('playwright'), { open } = require('./site.cjs'), [dir, out] = process.argv.slice(2);
const LIGHTS = [[1, 1, 1, 1], [1.12, 1, .78, 1], [.86, 1, 1.12, 1], [.55, .55, .55, 1], [1.3, 1.3, 1.3, 1], [1, 1, 1, .75]], UNEVEN = { 2: n => (n * 5 + 2) % 6, 3: n => (n + 3) % 6 };      // as in photos.py
(async () => {
  const site = await open(); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  await Promise.all([[0, 2, 'en', devices['iPhone 13']], [6, 3, 'en', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }], [6, 3, 'he', devices['iPhone 13']]].map(async ([cube, k, lang, look]) => {
    const p = await site.page('', look); if (lang === 'he') await p.click('#lang');
    const files = await p.evaluate(async list => Promise.all(list.map(async ({ url, light: [r, g, b, curve] }) => {
      const im = await createImageBitmap(await (await fetch(url)).blob()), c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0);
      const d = x.getImageData(0, 0, c.width, c.height); for (let i = 0; i < d.data.length; i += 4) [r, g, b].forEach((m, j) => { d.data[i + j] = 255 * Math.min(1, d.data[i + j] / 255 * m) ** curve; }); x.putImageData(d, 0, 0); return c.toDataURL('image/png').split(',')[1];
    })), [1, 2, 3, 4, 5, 6].map((n, i) => ({ url: 'data:image/jpeg;base64,' + fs.readFileSync(path.join(dir, String(cube), n + '.jpg')).toString('base64'), light: LIGHTS[UNEVEN[k](i)] })));
    await p.setInputFiles('#files', files.map((f, i) => ({ name: `${i}.png`, mimeType: 'image/png', buffer: Buffer.from(f, 'base64') })));
    await p.waitForFunction(() => document.querySelectorAll('#thumbs button').length === 6 && !/^(Reading|Analyzing|קוראים|בודקים)/.test(document.getElementById('problem').textContent), null, { timeout: 90000 }); await p.waitForTimeout(500);
    const says = () => p.evaluate(() => (document.getElementById('check').hidden ? document.getElementById('problem') : document.getElementById('warn')).textContent), t = await says(), name = `cube ${cube}, uneven ${k}, ${lang}`;
    ok(/\blight\b|האור/.test(t), `${name}: "${t}"`); ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${name}: nothing is too wide`); if (out) await p.screenshot({ path: path.join(out, `light-${cube}-${lang}.png`), fullPage: true });
    if (await p.locator('#check').isVisible()) {      // a square that the reader changes: then it is no longer about the photos
      const box = await p.locator('#checkCube').boundingBox(); for (let y = .2; y < .8 && !(await p.locator('#palette').isVisible()); y += .06) await p.locator('#checkCube').click({ position: { x: box.width * .44, y: box.height * y } });
      await p.locator('#palette button').first().click(); ok(!/\blight\b|האור/.test(await says()), `${name}: after a tap on a square and its colour the light is not named any more`);
    }
    ok(!p.errors.length, `${name}: no errors ${p.errors}`);
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
