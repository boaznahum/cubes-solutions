// Pictures of step 1 (#26): the photo page with a scrambled cube, and the first screens of the guiding. On a phone.
//   NODE_PATH=$(npm root -g) node test/step1_shots.cjs OUT.png [he] [small]
const { devices, chromium } = require('playwright'), { open, photosOf, scrambled, shown, kept } = require('./site.cjs'), [, , out, ...how] = process.argv, he = how.includes('he');
(async () => {
  const site = await open(''), shots = [], p = await site.page('', how.includes('small') ? { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } } : devices['iPhone 13']), shot = async () => { await p.waitForTimeout(250); shots.push((await p.screenshot()).toString('base64')); };
  if (he) { await p.click('.crumb .lang'); await p.waitForTimeout(300); } await shot();
  const s = await shown(p, await photosOf(p, (await scrambled(p)).faces)); console.log(JSON.stringify(s)); await p.locator('#yes').scrollIntoViewIfNeeded(); await shot();
  await p.click('#yes'); await p.waitForSelector('#guide:not([hidden])');
  // each step when it is over: Next while it speaks jumps to its end
  const want = [0, 1, 2, 3, 4], more = [/corner$|^הפינה/, /^[A-Z]w['2]? [A-Z]w/, /Step 1 is done|שלב 1 הסתיים/, /^(Step 2|שלב 2)$/];
  for (let k = 0; k < 200 && more.length; k++) {
    const at = (await kept(p)).at, title = await p.textContent('#title');
    if (want.includes(at) || more[0].test(title)) { if (!want.includes(at)) more.shift(); await p.evaluate(() => { const b = document.getElementById('pause'); if (!b.disabled) b.click(); }); await shot(); }
    await p.evaluate(async was => { const $ = id => document.getElementById(id), now = () => JSON.parse(localStorage.getItem('bandaged-step2')).at; for (let k = 0; now() === was && k < 300; k++) { if (!$('next').disabled) $('next').click(); else if (!$('pause').disabled) $('pause').click(); await new Promise(r => setTimeout(r, 15)); } }, at);
  }
  if (p.errors.length) console.log(p.errors.join('\n'));
  const b = await chromium.launch(), q = await b.newPage({ viewport: { width: 2100, height: 1400 } }); await q.setContent(`<body style="margin:0;display:grid;grid-template-columns:repeat(6,auto);gap:6px;background:#888;width:max-content">${shots.map(x => `<img style="height:640px" src="data:image/png;base64,${x}">`).join('')}`);
  await q.waitForTimeout(300); await q.locator('body').screenshot({ path: out }); await b.close(); await site.close();
})().catch(e => { console.error(e); process.exit(1); });
