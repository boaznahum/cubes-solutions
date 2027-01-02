/* For the review of the Polaris app: its speed button, tapped through all its levels, at 390 wide in English and 320 in Hebrew.
   Prints each level with its lit bars and the page's errors, and writes speed-390.png and speed-320he.png.
   Run:  NODE_PATH=$(npm root -g) node tools/polaris-cube/speed_look.cjs OUTDIR [REPO]
   REPO: another checkout to look at (a worktree of the commit under review); default: this one. */
const path = require('path'), {devices} = require('playwright');
const out = process.argv[2], repo = path.resolve(process.argv[3] || path.join(__dirname, '../..'));
if (!out) { console.error('usage: node speed_look.cjs OUTDIR [REPO]'); process.exit(1); }
const {open} = require(path.join(repo, 'apps/polaris-cube/test/site.cjs'));
(async () => {
  const site = await open();
  for (const [name, look, he] of [['390', devices['iPhone 13'], false], ['320he', {...devices['iPhone 13'], viewport: {width: 320, height: 568}}, true]]) {
    const p = await site.page(look, {at: ''}); if (he) await p.click('#lang');
    await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(2).click(); await p.waitForSelector('#guide:not([hidden])');
    const seen = [];
    for (let i = 0; i < 5; i++) {
      seen.push(await p.evaluate(() => { const b = document.getElementById('speed'); return b.lastChild.textContent + ' ' + b.querySelectorAll('b.on').length + '/' + b.querySelectorAll('b').length; }));
      if (i === 2) await p.screenshot({path: path.join(out, 'speed-' + name + '.png')});
      await p.click('#speed');
    }
    console.log(name, seen.join(' | '), 'errors:', p.errors);
  }
  await site.close();
})();
