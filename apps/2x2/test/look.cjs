// Pictures of the page, to look at.   NODE_PATH=$(npm root -g) node test/look.cjs OUTDIR [he] [WIDTHxHEIGHT]
// The first screen, the list, a scramble, and the guiding of ready cubes: one picture for each kind of page.
const { devices } = require('playwright'), path = require('path'), { open, ready, next } = require('./site.cjs'), [out, ...more] = process.argv.slice(2), he = more.includes('he'), size = /(\d+)x(\d+)/.exec(more.join(' '));
(async () => {
  const site = await open(''), look = size ? { viewport: { width: +size[1], height: +size[2] } } : { ...devices['iPhone 13'], deviceScaleFactor: 1 }; let k = 0;
  const p = await site.page('', look), shot = n => p.screenshot({ path: path.join(out, `${String(++k).padStart(2, '0')}-${n}.png`) });
  if (he) await p.click('#lang');
  await shot('first'); await p.click('#scramble'); await p.waitForTimeout(300); await shot('scramble'); await p.click('#mixBack'); await p.click('#choose'); await p.waitForSelector('#list button'); await p.waitForTimeout(300); await shot('list'); await p.click('#bankBack');
  // the cubes at the same time, each on a page of its own; a kind of page that one has shown, the others leave out
  const seen = new Set(), pages = await Promise.all([0, 5, 6, 9].map(async n => {
    const p = await site.page('', look); if (he) await p.click('#lang'); await ready(p, n); await p.click('#sound'); await p.click('[data-pace=fast]');
    for (let i = 0; i < 90; i++) {
      const kind = await p.evaluate(() => { const t = id => document.getElementById(id).textContent.trim(); return `${/\d/.exec(t('where')) || 0} ${document.getElementById('title').className === 'big' ? t('title').split(/\s+/).length > 1 ? 'row' : 'turn' : t('title').replace(/^\S+-\S+/, 'the')}`; });
      if (!seen.has(kind)) { seen.add(kind); await p.waitForFunction(() => /Repeat|שוב/.test(document.getElementById('pause').getAttribute('aria-label')) && (!document.getElementById('next').disabled || document.getElementById('title').textContent.endsWith('!')), null, { timeout: 60000 }); await p.screenshot({ path: path.join(out, `${10 + seen.size}-${n}-${kind.replace(/[^\wא-ת]+/g, '-')}.png`) }); }
      if (kind.endsWith('!')) break; await next(p);
    }
    return p;
  })); for (const q of pages) p.errors.push(...q.errors); k += seen.size;
  console.log(`${k} pictures; ${p.errors.length ? 'ERRORS ' + p.errors.join('; ') : 'no errors'}`); await site.close(); process.exit(p.errors.length ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(1); });
