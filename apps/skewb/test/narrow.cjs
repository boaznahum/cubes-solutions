// On a phone 320 px wide, with the voice on (#178): is every sentence whole in its box, and every title in one line, English and Hebrew?   NODE_PATH=$(npm root -g) node test/narrow.cjs [width, 320] [height, 568] [picture.png]
const { open, ready } = require('./site.cjs'), [w = 320, h = 568, out] = process.argv.slice(2);
(async () => {
  const site = await open('', false), { sentences } = await import('../build/sentences.mjs'), { he } = await import('../src/he.js'); let bad = 0; const C = { W: 'White', Y: 'Yellow', B: 'Blue', G: 'Green', R: 'Red', O: 'Orange' };
  for (const lang of ['en', 'he']) {
    const p = await site.page('', { viewport: { width: +w, height: +h }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }); if (lang === 'he') await p.click('#lang'); await ready(p, 5); await p.evaluate(() => document.getElementById('rolled').classList.remove('off'));
    const texts = sentences().map(t => (lang === 'he' ? he(t) : t)), long = await p.evaluate(l => { const s = document.getElementById('subtitle'), box = document.getElementById('rolled'); return l.map(t => { s.textContent = t; const g = document.createRange(); g.selectNodeContents(s); return [t, Math.round(g.getBoundingClientRect().bottom - box.getBoundingClientRect().bottom)]; }).filter(x => x[1] > 2); }, texts);
    const titles = Object.values(C).slice(1).flatMap(a => Object.values(C).slice(1).filter(b => b !== a).map(b => `White-${a.toLowerCase()}-${b.toLowerCase()} corner`)).map(t => (lang === 'he' ? he(t) : t)), cut = await p.evaluate(l => { const e = document.getElementById('title'); return l.filter(t => { e.textContent = t; return e.scrollWidth > e.clientWidth + 1; }); }, titles);
    if (out && lang === 'en') { await p.evaluate(([t, s]) => { document.getElementById('title').textContent = t; document.getElementById('subtitle').textContent = s; }, ['White-green-orange corner', [...texts].sort((a, b) => b.length - a.length)[0]]); await p.screenshot({ path: out }); }
    bad += long.length + cut.length; console.log(long.length + cut.length ? 'WRONG' : 'ok   ', `${lang}, ${w} x ${h}: ${long.length} of ${texts.length} sentences too long, ${cut.length} of ${titles.length} titles cut`, long.slice(0, 5), cut.slice(0, 3)); await p.context().close();
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message.slice(0, 900)); process.exit(2); });
