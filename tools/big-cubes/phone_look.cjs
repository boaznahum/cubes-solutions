// The big cubes page (or the list of guides) on a phone, 375 wide, as pictures to look at; says what sticks out.
//
//     NODE_PATH=$(npm root -g) node tools/big-cubes/phone_look.cjs OUTFOLDER [ADDRESS] [ID ...]
//
// ADDRESS: a file of guides/ (big-cubes/index.html without one) or https://... ; ID: only the screen at that heading; without: the whole page in four parts.
const { chromium } = require('playwright'), path = require('path');
const [out, address = 'big-cubes/index.html', ...ids] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 375, height: 700 } });
  await p.goto(/^https?:/.test(address) ? address : 'file://' + path.join(__dirname, '..', '..', 'guides', address));
  console.log('title:', await p.title(), '| sticks out:', await p.evaluate(() => [...document.querySelectorAll('main *')].filter(e => e.getBoundingClientRect().right > 376).map(e => e.tagName + ' ' + e.textContent.slice(0, 50))));
  for (const id of ids) { await p.locator('#' + id).evaluate(e => e.scrollIntoView()); await p.screenshot({ path: path.join(out, id + '.png') }); }
  const h = await p.evaluate(() => document.documentElement.scrollHeight);
  for (let i = 0; !ids.length && i < 4; i++) await p.screenshot({ path: path.join(out, `part${i + 1}.png`), fullPage: true, clip: { x: 0, y: i * h / 4, width: 375, height: h / 4 } });
  await b.close();
})();
