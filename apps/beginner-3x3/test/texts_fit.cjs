// Every sentence that the voice says and every title, of many cubes, both ways, every start colour and both languages: does it fit its box (three rows; one row for a title) with the voice on?   NODE_PATH=$(npm root -g) node test/texts_fit.cjs [live]
// All texts at once, without playing (test/lines_cut.cjs goes through the pages). A title may go into the empty margin, as long as it is on the screen. Exit 1: a text is too long.
const { devices } = require('playwright'), { open, ready } = require('./site.cjs');
const texts = async () => {
  const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Cube, SOLVED, CELLS } = await load('cube.js'), { held, script } = await load('guide.js'), { readPage } = await load('page.js'), { simple } = await load('simple.js'), { startOf } = await load('colours.js');
  const { cases } = readPage(await (await fetch('../../guides/beginner-3x3/index.html')).text()), list = [], say = new Set(), titles = new Set(); let seed = 11; const rnd = n => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % n; };
  for (let n = 0; n < 60; n++) list.push(new Cube(SOLVED).turn(Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' ')));
  for (const c of await (await fetch('cubes.json')).json()) { const ids = [...CELLS].sort(); list.push(new Cube(Object.fromEntries(ids.map((id, i) => [id, c.colours[i]])))); }
  for (const cube of list) for (const [way, rules] of [['beginner', simple(cases)], ['advanced', cases]]) for (const base of 'WYBRGO') if (way === 'advanced' || base === startOf(cube, way)) for (const s of script(held(cube, base), rules, way, { base })) { if (!s.sequence) titles.add(s.title); for (const a of s.acts) { const t = typeof a === 'string' ? a : a.say; if (t) say.add(t); } }
  return { say: [...say], titles: [...titles] };
};
(async () => {
  const site = await open(process.argv[2]), first = await site.page(), all = await first.evaluate(texts); let bad = 0; console.log(`${all.say.length} sentences, ${all.titles.length} titles`);
  for (const [width, height] of [[320, 568], [360, 640], [375, 667], [390, 664]]) for (const lang of ['en', 'he']) {
    const p = await site.page('', { ...devices['iPhone 13'], viewport: { width, height }, deviceScaleFactor: 1 }); if (lang === 'he') { await p.click('#lang'); await p.waitForTimeout(300); } await ready(p, 5); await p.evaluate(() => document.fonts.ready);
    const l = await p.evaluate(async all => {
      const { T: fn } = await import(new URL('src/words.js', location.href.split(/[?#]/)[0]).href), $ = id => document.getElementById(id);      // the page's own words, in its language
      const box = $('subtitle').cloneNode(), h = $('title').cloneNode(); box.style.height = 'auto'; $('subtitle').after(box); $('title').after(h); h.className = ''; h.style.fontSize = ''; const high = $('subtitle').clientHeight, out = []; let longest = 0;
      for (const t of all.say) { box.textContent = fn(t); longest = Math.max(longest, box.scrollHeight / parseFloat(getComputedStyle(box).lineHeight)); if (box.scrollHeight > high + 1) out.push(`${Math.round(box.scrollHeight / parseFloat(getComputedStyle(box).lineHeight))} rows: ${box.textContent}`); }
      for (const t of all.titles) { h.textContent = fn(t); const range = document.createRange(); range.selectNodeContents(h); const r = range.getBoundingClientRect(); if (r.right > innerWidth || r.left < 0) out.push(`title: ${h.textContent}`); }
      return { out, sample: $('subtitle') && fn(all.say[0]), longest };
    }, all);
    bad += l.out.length; console.log(`${width} x ${height} ${lang}: ${l.out.length ? '' : 'all fit'} (the longest has ${l.longest.toFixed(1)} rows; one of them: ${l.sample})`); for (const t of l.out) console.log(`  WRONG ${t}`); await p.context().close();
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
