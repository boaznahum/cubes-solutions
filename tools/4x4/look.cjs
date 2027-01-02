// Pictures of the 4x4 guide as on a phone (390 wide) or a computer, to look at before a push.
//   NODE_PATH=$(npm root -g) node tools/4x4/look.cjs OUT.png [--dark] NAME.svg ...        pictures of guides/4x4/img/, each in the width it has on the page
//   NODE_PATH=$(npm root -g) node tools/4x4/look.cjs OUT.png [--dark] page ID [WIDTH]     the page from this heading on, one and a half screens
const { chromium } = require('playwright'), path = require('path');
let [out, ...names] = process.argv.slice(2); const dark = names[0] === '--dark'; if (dark) names.shift();
(async () => {
  const b = await chromium.launch(), guide = 'file://' + path.join(__dirname, '../../guides/4x4/'), width = names[0] === 'page' ? +(names[2] || 390) : 1180;
  const p = await b.newPage({ viewport: { width, height: names[0] === 'page' ? 1266 : 800 }, colorScheme: dark ? 'dark' : 'light' });
  await p.goto(guide + 'index.html');
  if (names[0] === 'page') { await p.locator('#' + names[1]).evaluate(e => e.scrollIntoView()); await p.waitForTimeout(300); await p.screenshot({ path: out }); }
  else {
    await p.evaluate(list => { document.body.innerHTML = '<div style="display:flex;flex-wrap:wrap;gap:20px;padding:10px">' + list.map(([n, w]) => `<img src="img/${n}" style="width:${w}px;align-self:flex-start">`).join('') + '</div>'; }, names.map(n => [n, n.includes('-wide') ? 720 : 358]));
    await p.waitForTimeout(500); await p.screenshot({ path: out, fullPage: true });
  }
  await b.close();
})();
