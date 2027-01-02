// Pictures of the release notes in the menu of the Polaris app, on a 320 px phone, English and Hebrew: does the new line stay one line?
//   NODE_PATH=$(npm root -g) node tools/polaris-cube/notes_look.cjs OUTDIR      -> notes_en.png, notes_he.png
const { open } = require('../../apps/polaris-cube/test/site.cjs'), path = require('path'), out = process.argv[2];
if (!out) { console.error('OUTDIR is missing'); process.exit(2); }
(async () => {
  const s = await open('');
  for (const lang of ['en', 'he']) { const p = await s.page({ viewport: { width: 320, height: 568 }, deviceScaleFactor: 1, hasTouch: true }, { at: '' }); if (lang === 'he') await p.click('#lang'); await p.click('#menuBtn'); await p.click('[data-part=notes]'); await p.waitForTimeout(500); await p.screenshot({ path: path.join(out, `notes_${lang}.png`) }); }
  await s.close();
})().catch(e => { console.error(e.message); process.exit(1); });
