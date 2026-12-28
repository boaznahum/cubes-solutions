// Pictures and texts of some pages of the 3x3 app, for the suggestion of a play mode (#211).   NODE_PATH=$(npm root -g) node tools/beginner-3x3/app_test/play_mode/pictures.cjs OUTDIR [solved]      (solved: only that one, into solved.json)
// Ready cube 6, Beginner, voice off: pages 1 to 7 while they talk (Na.png) and at their end (Nb.png), the start of step 2, the solved cube; pages.json: title, sentences. A minute and a half.
const { devices } = require('playwright'), { open, ready } = require('../../../../apps/beginner-3x3/test/site.cjs'), fs = require('fs'), out = process.argv[2];
(async () => {
  fs.mkdirSync(out, { recursive: true }); const site = await open(), p = await site.page('', { ...devices['iPhone 13'], viewport: { width: 390, height: 664 }, deviceScaleFactor: 2 }), got = [];
  await ready(p, 5); await p.click('#sound'); await p.evaluate(() => { document.getElementById('pace').style.visibility = 'hidden'; }); await p.click('#next');
  const at = () => p.evaluate(() => JSON.parse(localStorage['beginner-3x3']).at), clip = await p.locator('#cubebox').boundingBox();
  const take = async name => { const i = await at(); await p.waitForTimeout(1900); await p.screenshot({ path: `${out}/${name}a.png`, clip }); await p.waitForFunction(i => JSON.parse(localStorage['beginner-3x3']).at !== i || document.getElementById('pause').title === 'Repeat', i, { timeout: 40000 }); const same = await at() === i;
    if (same) await p.screenshot({ path: `${out}/${name}b.png`, clip }); got.push({ name, same, text: await p.evaluate(() => ({ stage: document.getElementById('stage').innerText, where: document.getElementById('where').innerText, title: document.querySelector('#guide h2').innerText, said: document.getElementById('rolled').innerText })) }); fs.writeFileSync(`${out}/${process.argv[3] || 'pages'}.json`, JSON.stringify(got, null, 1)); return same; };
  if (process.argv[3] !== 'solved') { for (let k = 1; k < 8; k++) if (await take(k)) await p.click('#next'); await p.click('#skip'); await take('step2'); }
  for (let k = 0; k < 6; k++) { if (await p.locator('#skip').isDisabled()) break; await p.click('#skip'); await p.waitForTimeout(300); } await take('solved');
  await site.close();
})().catch(e => { console.error(e); process.exit(1); });
