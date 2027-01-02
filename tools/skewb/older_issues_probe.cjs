/** The Skewb app by eye and by print, for older "All apps" issues: the first screen in one row (#39), the step buttons (#38),
 *  Back and Go on (#69), the version (#97, #127), "Is this your cube?" and "Save" (#50). It prints what it sees and judges nothing;
 *  the tests that judge are in apps/skewb/test/comments.cjs.
 *  Run:  NODE_PATH=$(npm root -g) node tools/skewb/older_issues_probe.cjs [OUTDIR for pictures] [address; left out: the live site] */
const path = require('path'), fs = require('fs');
const { open, ready, next } = require('../../apps/skewb/test/site.cjs');
const out = process.argv[2], PHOTOS = ['white', 'yellow', 'blue', 'green', 'red', 'orange'].map(k => path.join(__dirname, `photos/scrambled-${k}.jpg`));
(async () => {
  const s = await open(process.argv[3] || 'live'), look = { viewport: { width: 320, height: 568 }, hasTouch: true };
  const shot = (p, name) => out && (fs.mkdirSync(out, { recursive: true }), p.screenshot({ path: path.join(out, name + '.png') }));
  const p = await s.page('', look);
  console.log('first screen:', (await p.locator('body').innerText()).replace(/\n+/g, ' | '));
  console.log('#39 buttons (id: x, y):', await p.evaluate(() => ['camera', 'shot', 'scramble', 'choose', 'byHand', 'mine'].map(i => { const r = document.getElementById(i).getBoundingClientRect(); return `${i}: ${Math.round(r.x)}, ${Math.round(r.y)}`; }).join('; ')));
  console.log('#97 #127 version:', await p.locator('#version').innerText(), await p.locator('#version').boundingBox());
  await ready(p, 5);
  const at = () => p.evaluate(() => `${JSON.parse(localStorage.getItem('skewb')).at} ${document.getElementById('title').textContent} / ${document.getElementById('where').textContent}`);
  for (let i = 0; i < 14; i++) await next(p);
  for (const id of ['first', 'first', 'back']) { if (id === 'back') for (let i = 0; i < 3; i++) await next(p); const was = await at(); await p.click('#' + id); await p.waitForTimeout(500); console.log(`#38 #69 "${id}": ${was} -> ${await at()}`); }
  const q = await s.page('', look);
  await q.setInputFiles('#files', PHOTOS); await q.waitForSelector('#check:not([hidden])', { timeout: 60000 }); await shot(q, 'check');
  await q.click('#no'); await q.waitForTimeout(500); const on = await q.isVisible('#onward'); console.log('#69 Back to the photos; "Go on" there:', on);
  if (on) { await q.click('#onward'); await q.waitForTimeout(800); console.log('#69 forward again:', await q.isVisible('#check')); }
  await q.click('#save'); await shot(q, 'save'); await q.getByRole('button', { name: 'OK', exact: true }).click();
  console.log('#50 saved:', await q.evaluate(() => JSON.parse(localStorage.getItem('skewb-mine')).list.map(c => c.name).join()));
  console.log('errors:', [...p.errors, ...q.errors].join() || 'none'); await s.close();
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
