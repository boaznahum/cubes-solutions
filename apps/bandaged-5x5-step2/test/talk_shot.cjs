// A picture of the guiding while the page talks, before any move: ">>" is in the place of Next (#74).   NODE_PATH=$(npm root -g) node test/talk_shot.cjs OUT.png [live]
const { devices } = require('playwright'), { open, ready } = require('./site.cjs'), [out, live] = process.argv.slice(2);
(async () => { const site = await open(live), p = await site.page('', devices['iPhone 13'], 1); await ready(p, 5); await p.waitForTimeout(900); await p.screenshot({ path: out }); await site.close(); })().catch(e => { console.error(e); process.exit(2); });
