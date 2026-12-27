// The six real photos (#174) on the live site: do they lead to the true cube, and in how many seconds, also on a phone four times slower than this computer?
//   NODE_PATH=$(npm root -g) node tools/2x2/qa/photos_live.cjs
const path = require('path'), { chromium, devices } = require('playwright'), app = path.join(__dirname, '../../../apps/2x2/'), dir = app + 'test/sets/plain-table/';
(async () => {
  const { CELLS } = await import(app + 'src/cube.js'), { oneName } = await import(app + 'src/assemble.js'), b = await chromium.launch(), truth = oneName(require(dir + 'truth.json').squares); let bad = 0;
  for (const slow of [1, 4]) {
    const p = await (await b.newContext(devices['iPhone 13'])).newPage(), errors = []; p.on('pageerror', e => errors.push(e.message)); p.setDefaultTimeout(45000);
    await p.goto('https://boaznahum.github.io/cubes-solutions/apps/2x2/', { waitUntil: 'networkidle' }); await (await p.context().newCDPSession(p)).send('Emulation.setCPUThrottlingRate', { rate: slow });
    const t = Date.now(); await p.setInputFiles('#files', [1, 2, 3, 4, 5, 6].map(k => `${dir}${k}.jpg`)); await p.waitForSelector('#check:not([hidden])');
    const s = ((Date.now() - t) / 1000).toFixed(1), packed = await p.evaluate(() => decodeURIComponent(location.hash).replace('#check=', '')), o = {}; [...CELLS].sort().forEach((id, i) => { o[id] = packed[i]; });
    const ok = oneName(o) === truth && !errors.length; bad += !ok; console.log(`${ok ? 'ok   ' : 'WRONG'} ${await p.textContent('#version')}, ${slow} times slower: ${s} s, ${ok ? 'the true cube' : packed} ${errors}`);
  }
  await b.close(); process.exit(bad ? 1 : 0);
})();
