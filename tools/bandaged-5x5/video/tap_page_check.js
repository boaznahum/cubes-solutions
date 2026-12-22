// Taps the example cube, one tile at a time, on tap-page.html as on a phone; checks the line it writes and the
// messages for mistakes, and takes screenshots. Then the photos: reads the cubes of tap_page_photos.py (PHOTODIR),
// one of them as a person does it (choosing the files and dragging the 14 points).
//   NODE_PATH=$(npm root -g) node tap_page_check.js OUTDIR PHOTODIR
const { chromium, devices } = require('playwright');
const path = require('path');
const assert = require('assert');
const fs = require('fs');
async function photos(p, dir, out) {
  const cubes = JSON.parse(fs.readFileSync(path.join(dir, 'cubes.json')));
  let good = 0, told = 0, found = 0, auto = 0, warned = 0, worst = [0, 0];
  for (const [i, c] of cubes.entries()) {
    const urls = [1, 2].map(k => 'data:image/png;base64,' + fs.readFileSync(path.join(dir, `${i}-${k}.png`)).toString('base64'));
    const [got, got2, own] = await p.evaluate(async ([urls, pts]) => { const l = await Promise.all(urls.map(async (u, k) => {
      const im = new Image(); im.src = u; await im.decode();
      const c = document.createElement('canvas'); c.width = im.width; c.height = im.height;
      const g = c.getContext('2d'); g.drawImage(im, 0, 0);
      return [g.getImageData(0, 0, c.width, c.height).data, c.width, c.height, pts[k]];
    })); const own = l.map(x => cubeFind(...x)); return [cubeRead(...l), own[0] && own[1] ? cubeRead(...l.map((x, k) => [...x.slice(0, 3), own[k]])) : null, own]; }, [urls, c.points]);
    if (got2) {
      found++; auto += JSON.stringify((got2.tiles || []).sort()) === JSON.stringify(c.answer);
      own.forEach((o, k) => o.forEach((q, n) => { const d = Math.hypot(q[0] - c.points[k][n][0], q[1] - c.points[k][n][1]); worst[n ? 1 : 0] = Math.max(worst[n ? 1 : 0], d); }));
    }
    if (c.wrong) { warned += !!(got.error || '').startsWith('Both photos'); continue; }
    const ok = JSON.stringify((got.tiles || []).sort()) === JSON.stringify(c.answer);
    good += ok; told += !ok && !!(got.error || got.unsure.length);
    if (!ok) console.log(i, got.error || JSON.stringify(got), JSON.stringify(c.answer));
  }
  console.log(`photos: ${good} of ${cubes.filter(c => !c.wrong).length} cubes read right; ${told} of the others say so`);
  console.log(`photo 2 shows a face twice: ${cubes.filter(c => c.wrong).length} cubes, ${warned} told`);
  console.log(`corners found by the page itself: ${found}; then read right: ${auto}; furthest off: near corner ${worst[0].toFixed()} px, others ${worst[1].toFixed()} px`);
  await p.locator('#clear').tap();
  for (const k of [0, 1]) {
    await p.setInputFiles('#file' + k, path.join(dir, `0-${k + 1}.png`));
    const v = p.locator('#view' + k); await v.scrollIntoViewIfNeeded();
    const { size, start } = await p.evaluate(async k => {
      const im = new Image(); im.src = URL.createObjectURL(document.getElementById('file' + k).files[0]); await im.decode();
      const c = document.createElement('canvas'), size = [c.width = im.width, c.height = im.height], g = c.getContext('2d'); g.drawImage(im, 0, 0);
      return { size, start: cubeFind(g.getImageData(0, 0, ...size).data, ...size) };
    }, k);
    if (k === 0) await p.screenshot({ path: path.join(out, 'scan1.png') });
    for (let n = 0; n < 7; n++) {
      await v.evaluate(e => e.scrollIntoView({ block: 'center', behavior: 'instant' }));
      const b = await v.boundingBox(), f = b.width / size[0], [a, z] = [start[n], cubes[0].points[k][n]].map(q => [b.x + q[0] * f, b.y + q[1] * f]);
      await p.mouse.move(...a); await p.mouse.down(); await p.mouse.move(...z, { steps: 3 });
      if (k === 0 && n === 6) await p.screenshot({ path: path.join(out, 'scan2.png') });
      await p.mouse.up();
    }
  }
  await p.locator('#read').tap();
  assert(!(await p.locator('#done').isHidden()), await p.textContent('#told'));
  const line = (await p.inputValue('#line')).split('; ').map(t => t.split(' ')).map(t => [t[0], { blue: 'B', red: 'R', green: 'G', orange: 'O' }[t[2]]]).sort();
  assert.deepStrictEqual(line, cubes[0].answer);
  await p.waitForTimeout(700);
  await p.screenshot({ path: path.join(out, 'scan3.png') });
}
(async () => {
  const out = process.argv[2], b = await chromium.launch();
  const c = await b.newContext({ ...devices['iPhone 13'], defaultBrowserType: undefined });
  const p = await c.newPage(), errors = [];
  p.on('pageerror', e => errors.push(e.message));
  await p.goto('file://' + path.join(__dirname, 'tap-page.html'));
  const say = () => p.textContent('#say'), tap = s => p.locator(`rect[data-s="${s}"]`).last().tap();
  await p.screenshot({ path: path.join(out, 'tap1.png') });
  const cube = [['B', 'B12 R14'], ['R', 'B14 R12'], ['G', 'L14 R54'], ['O', 'F12 D14']];
  for (const [col, spots] of cube) {
    await p.locator(`button[data-c="${col}"]`).tap();
    for (const s of spots.split(' ')) await tap(s);
    if (col === 'R') await p.screenshot({ path: path.join(out, 'tap2.png') });
  }
  assert(!(await p.locator('#done').isHidden()));
  const line = await p.inputValue('#line');
  await p.screenshot({ path: path.join(out, 'tap3.png'), fullPage: true });
  await tap('D14');                       // take one away: not ready any more
  assert(await p.locator('#done').isHidden());
  await p.locator('#clear').tap();        // two blue tiles left of centre: the cube has only one
  await tap('F12'); await tap('R12');
  assert((await say()).includes("can't both be right"));
  await p.locator('#example').tap();
  assert(!(await p.locator('#done').isHidden()));
  if (process.argv[3]) await photos(p, process.argv[3], out);
  assert(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  assert.deepStrictEqual(errors, []);
  console.log(line);
  await b.close();
})();
