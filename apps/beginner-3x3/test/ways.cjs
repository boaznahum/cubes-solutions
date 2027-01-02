// The four ways to a cube in one row (Boaz, issue 40): pictures of the first screen, empty and with photos, and a computer. comments.cjs 40 measures the row.
//   NODE_PATH=$(npm root -g) node test/ways.cjs OUTDIR [six photos]
const path = require('path'), { devices } = require('playwright'), { open } = require('./site.cjs'), [out, ...photos] = process.argv.slice(2);
(async () => {
  const site = await open();
  await Promise.all([['390', 'en', devices['iPhone 13']], ['390', 'he', devices['iPhone 13']], ['320', 'en', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }], ['320', 'he', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }], ['dark', 'en', { ...devices['iPhone 13'], colorScheme: 'dark' }], ['computer', 'en', { viewport: { width: 700, height: 664 } }]].map(async ([name, lang, look]) => {
    const p = await site.page('', look); if (lang === 'he') { await p.click('#lang'); await p.waitForTimeout(300); }
    if (photos.length && name === '390') { await p.setInputFiles('#files', photos.slice(0, 5)); await p.waitForFunction(() => document.querySelectorAll('#thumbs > div > button').length === 5, null, { timeout: 60000 }); await p.waitForTimeout(500); }
    await p.screenshot({ path: path.join(out, `ways-${name}-${lang}.png`) }); console.log(name, lang, await p.evaluate(() => [...document.querySelectorAll('#ways > *')].map(e => `${e.innerText.trim()} ${Math.round(e.getBoundingClientRect().width)}x${Math.round(e.getBoundingClientRect().height)} text ${Math.round(e.querySelector('span').getBoundingClientRect().width)}`).join(' | ')), p.errors.join());
  }));
  await site.close();
})().catch(e => { console.error(e); process.exit(2); });
