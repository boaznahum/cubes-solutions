// The app on the site, with one cube, as a reader sees it: what each mode says first, and the title of the next step. No photos: the cube is put where the page keeps its last cube.
//   NODE_PATH=$(npm root -g) node tools/beginner-3x3/app_test/live.cjs "MOVES" [PICTURE.png] [URL]        MOVES: from a solved cube
const { chromium, devices } = require('playwright'), path = require('path');
const [moves, picture, url = 'https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/'] = process.argv.slice(2), src = path.join(__dirname, '../../../apps/beginner-3x3/src');
(async () => {
  const { Cube, SOLVED } = await import(src + '/cube.js'), { startOf } = await import(src + '/colours.js'), cube = new Cube(SOLVED).turn(moves);
  const b = await chromium.launch(process.env.HTTPS_PROXY && /^https/.test(url) ? { proxy: { server: process.env.HTTPS_PROXY } } : {}); let bad = 0;
  for (const way of ['beginner', 'advanced']) {
    const p = await (await b.newContext(devices['iPhone 13'])).newPage(); p.on('pageerror', e => { bad++; console.log('ERROR', e.message); });
    await p.goto(url); await p.evaluate(t => localStorage.setItem('beginner-3x3', t), JSON.stringify({ parts: [{ colours: cube.colours, open: null, cut: 0, way, base: startOf(cube, way) }], from: 'photos', at: 0, look: '', sound: false }));
    await p.reload(); await p.click('#resume'); await p.waitForSelector('#guide:not([hidden])');
    const says = new Set(); for (let k = 0; k < 300; k++) { says.add(await p.textContent('#subtitle')); if (!(await p.locator('#next').isDisabled())) break; await p.waitForTimeout(50); }
    await p.click('#next'); await p.waitForTimeout(400);
    console.log(`${way}: ${[...says].filter(Boolean).join(' ')}\n   then: ${await p.textContent('#where')}`);
    if (picture && way === 'advanced') await p.screenshot({ path: picture });
  }
  await b.close(); process.exit(bad ? 1 : 0);
})();
