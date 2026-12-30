// Every figure of the Polaris guide by its number, one picture each, on a phone 320 wide (light and dark) and a laptop (1280 x 720).
// Says for each: the file, its own size, the size on the page; and what is wrong (missing, no caption, two pictures, sticks out).
// Run:  NODE_PATH=$(npm root -g) node tools/polaris-cube/figures_look.cjs OUT_FOLDER [URL of the page]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const out = process.argv[2];
if (!out) { console.error('say the folder for the pictures'); process.exit(1); }
const url = process.argv[3] || 'file://' + path.resolve(__dirname, '../../guides/polaris-cube/index.html');
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  let bad = 0;
  for (const [name, o] of [['phone', { viewport: { width: 320, height: 640 }, deviceScaleFactor: 2 }],
    ['dark', { viewport: { width: 320, height: 640 }, deviceScaleFactor: 2, colorScheme: 'dark' }],
    ['desk', { viewport: { width: 1280, height: 720 } }]]) {
    const p = await b.newPage(o);
    await p.goto(url, { waitUntil: 'networkidle' });
    const list = await p.evaluate(() => [...document.querySelectorAll('figure')].map(f => {
      const i = f.querySelectorAll('img, svg'), c = f.querySelectorAll('figcaption'), m = i[0], r = m && m.getBoundingClientRect();
      return { file: m && (m.getAttribute('src') || 'svg'), own: m && [m.naturalWidth, m.naturalHeight], page: r && [Math.round(r.width), Math.round(r.height)],
        bad: [i.length !== 1 && 'pictures: ' + i.length, c.length !== 1 && 'captions: ' + c.length, m && m.naturalWidth === 0 && 'missing',
          r && (r.left < 0 || r.right > innerWidth) && 'sticks out', innerWidth > 700 && r && r.height > innerHeight && 'higher than a laptop window',
          c[0] && !getComputedStyle(c[0], '::before').content.includes('Figure') && 'no number'].filter(Boolean) };
    }));
    const wide = await p.evaluate(() => document.documentElement.scrollWidth);
    console.log(`${name}: ${list.length} figures, page ${wide} wide of ${o.viewport.width}`);
    if (wide > o.viewport.width) bad++;
    const figs = await p.$$('figure');
    for (let n = 0; n < figs.length; n++) {
      const f = list[n];
      if (name === 'desk') console.log(`${n + 1}\t${f.file}\town ${f.own.join('x')}\tpage ${f.page.join('x')}`);
      if (f.bad.length) { bad++; console.log(`${name} ${n + 1} ${f.file}: ${f.bad.join(', ')}`); }
      await figs[n].screenshot({ path: path.join(out, `${name}-${String(n + 1).padStart(2, '0')}.png`) });
    }
  }
  await b.close();
  process.exit(bad ? 1 : 0);
})();
