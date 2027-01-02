// How long do six photos take, in a browser made slower as an older phone? The real photos of a cube without black edges (test/sets/plain-table).   NODE_PATH=$(npm root -g) node test/photo_time.cjs [live] [TIMES SLOWER, 4 if left out]
const path = require('path'), { open } = require('./site.cjs'), args = process.argv.slice(2), slow = +(args.find(a => /^\d+$/.test(a)) || 4);
(async () => {
  const site = await open(args.includes('live') ? 'live' : ''), l = [1, 2, 3, 4, 5, 6].map(k => path.join(__dirname, `sets/plain-table/${k}.jpg`));
  for (const rate of [1, slow]) {
    const p = await site.page(), c = await p.context().newCDPSession(p); await c.send('Emulation.setCPUThrottlingRate', { rate });
    const t = Date.now(); await p.setInputFiles('#files', l); await p.waitForSelector('#check:not([hidden])', { timeout: 200000 });
    console.log(`${rate} times slower: ${((Date.now() - t) / 1000).toFixed(1)} s from the six photos to "Is this your cube?"`);
  }
  await site.close();
})().catch(e => { console.error(e.message); process.exit(1); });
