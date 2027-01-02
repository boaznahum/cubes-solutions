// How long after the tap on "Start" (a scrambled cube) the guiding is there, when the list of ready cubes comes late; ms.   NODE_PATH=$(npm root -g) node tools/2x2/app_slow_start.cjs [live] [seconds that cubes.json takes, 3]
const { open } = require('../../apps/2x2/test/site.cjs'), late = 1000 * (+process.argv.slice(2).find(a => a !== 'live') || 3);
(async () => {
  const s = await open(process.argv.includes('live') ? 'live' : '');
  for (const wait of [0, late]) for (const rest of [0, late + 1000]) {      // rest: the reader looks at the page so long before the tap
    const p = await s.page('', undefined, p => p.route('**/cubes.json', async r => { await new Promise(f => setTimeout(f, wait)); await r.continue(); })); await p.waitForTimeout(rest); await p.click('#scramble');
    const ms = await p.evaluate(() => new Promise(f => { const t = performance.now(), g = document.getElementById('guide'); document.getElementById('mixGo').click(); (function look() { g.hidden ? setTimeout(look, 5) : f(Math.round(performance.now() - t)); })(); }));
    console.log(`cubes.json takes ${wait} ms more, tap after ${rest} ms: the guiding is there after ${ms} ms`); await p.context().close();
  } await s.close();
})();
