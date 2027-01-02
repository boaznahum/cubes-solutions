// The QA's look at a slow phone: how long after a tap does each way to a cube open, with a processor so many times slower? (#303 was red once while many tests ran together.)
//   NODE_PATH=$(npm root -g) node tools/2x2x3/slow_start.cjs [1 6 20]      two numbers: the page is there after, the tap opened its page after (milliseconds). Nothing within 30 s: DEAD, exit 1
const { open } = require('../../apps/2x2x3/test/site.cjs'), rates = process.argv.slice(2).map(Number).filter(Boolean), WAYS = { scramble: '#mixMoves span', choose: '#list button', byHand: '#hand .face', mine: '#library', learn: '#tutorial .lesson' };      // as in #303 of comments.cjs
(async () => { const site = await open(''); let dead = 0;
  for (const rate of rates.length ? rates : [1, 6, 20]) for (const [id, sees] of Object.entries(WAYS)) { const p = await site.page(), c = await p.context().newCDPSession(p); await c.send('Emulation.setCPUThrottlingRate', { rate });
    const t = Date.now(); await p.reload({ waitUntil: 'commit' }); let there = 0, opened = 0;
    try { await p.waitForSelector('#' + id, { state: 'visible', timeout: 30000 }); there = Date.now() - t; await p.evaluate(i => document.getElementById(i).click(), id); await p.waitForSelector(sees, { state: 'visible', timeout: 30000 }); opened = Date.now() - t - there; } catch (e) { dead++; }
    console.log(`${rate}x ${id}: ${there} ${opened || 'DEAD'}${p.errors.length ? ' ERRORS ' + p.errors.join() : ''}`); await p.context().close(); }
  await site.close(); process.exit(dead ? 1 : 0); })();
