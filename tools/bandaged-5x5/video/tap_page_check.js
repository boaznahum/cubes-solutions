// Checks tap-page.html as on a phone: reads the cubes of tap_page_photos.py (PHOTODIR), one of them by choosing the
// files on the page; then places a cube by tapping. Takes screenshots into OUTDIR.
//   NODE_PATH=$(npm root -g) node tap_page_check.js OUTDIR PHOTODIR
const { chromium, devices } = require('playwright');
const path = require('path'), fs = require('fs'), assert = require('assert');
const [out, dir] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const c = await b.newContext({ ...devices['iPhone 13'], defaultBrowserType: undefined });
  const p = await c.newPage(), errors = [];
  p.on('pageerror', e => errors.push(e.message));
  await p.goto('file://' + path.join(__dirname, 'tap-page.html'));
  const pic = n => p.screenshot({ path: path.join(out, n), fullPage: true });
  await pic('scan1.png');
  const line = async () => (await p.inputValue('#line')).split('; ').map(t => t.split(' ')).map(t => [t[0], { blue: 'B', red: 'R', green: 'G', orange: 'O' }[t[2]]]).sort();
  const cubes = JSON.parse(fs.readFileSync(path.join(dir, 'cubes.json'))), files = i => [0, 1, 2, 3, 4, 5].map(k => path.join(dir, `${i}-${k}.jpg`));
  let good = 0, all = 0, told = 0, warned = 0, wrong = 0;
  for (const [i, cube] of cubes.entries()) {
    const got = await p.evaluate(async urls => {
      const g = [], unsure = [];
      for (const [k, u] of urls.entries()) {
        const im = new Image(); im.src = u; await im.decode();
        const c = document.createElement('canvas'), w = c.width = im.width, h = c.height = im.height, x = c.getContext('2d'); x.drawImage(im, 0, 0);
        const d = x.getImageData(0, 0, w, h).data, f = scan.findFace(d, w, h); if (!f.sure) unsure.push(k); g.push(scan.grid(d, w, h, f.q));
      }
      return { ...scan.readCube(g), lost: unsure };
    }, files(i).map(f => 'data:image/jpeg;base64,' + fs.readFileSync(f).toString('base64')));
    if (cube.wrong) { wrong++; warned += (got.error || '').startsWith('Two photos'); continue; }
    all++;
    const ok = JSON.stringify((got.tiles || []).sort()) === JSON.stringify(cube.answer);
    good += ok; told += !ok && !!(got.error || got.lost.length || got.unsure.length);
    if (!ok || got.lost.length) console.log(i, ok, 'lost', got.lost, got.error || '', got.odd);
  }
  console.log(`${good} of ${all} cubes read right; ${told} of the others say so; a face twice: ${warned} of ${wrong} told`);
  await p.setInputFiles('#file', files(0));
  await p.waitForFunction(() => /found|can't|show/.test(document.getElementById('say').textContent));
  assert.deepStrictEqual(await line(), cubes[0].answer);
  await pic('scan2.png');
  await p.locator('#thumbs button').first().tap();
  await pic('scan3.png');
  await p.locator('#ok').tap();
  await p.locator('#edit').tap(); await p.locator('#clear').tap();
  const tap = s => p.locator(`rect[data-s="${s}"]`).last().tap();
  await tap('F12'); await tap('R12');
  assert((await p.textContent('#warn')).includes("can't both be right"));
  await p.locator('#clear').tap();
  for (const [col, spots] of [['B', 'B12 R14'], ['R', 'B14 R12'], ['G', 'L14 R54'], ['O', 'F12 D14']]) {
    await p.locator(`button[data-c="${col}"]`).tap();
    for (const s of spots.split(' ')) await tap(s);
  }
  assert(!(await p.locator('#done').isHidden()));
  await pic('scan4.png');
  assert(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  assert.deepStrictEqual(errors, []);
  console.log(await p.inputValue('#line'));
  await b.close();
})();
