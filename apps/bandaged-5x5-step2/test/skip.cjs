// The button straight to the next step of the guide (issue 30): from anywhere in a step, at once, to the start of the next one, in both ways; in step 6 to 6b and 6c, from there to the end.   (after the beginner 3x3 app's)
// It is a symbol right beside Next (issue 29). And does the line at the top fit, on every screen of every ready cube?
//   NODE_PATH=$(npm root -g) node test/skip.cjs [OUTDIR]      OUTDIR: for pictures
const path = require('path'), { devices } = require('playwright'), { open, ready, next } = require('./site.cjs'), out = process.argv[2];
const LOOKS = [['learn', '', devices['iPhone 13']], ['quick', '?he', devices['iPhone 13']], ['quick', '?android', { ...devices['Pixel 7'], viewport: { width: 360, height: 700 } }], ['learn', '?small', { ...devices['iPhone SE'], viewport: { width: 320, height: 568 } }], ['learn', '?wide', { viewport: { width: 844, height: 390 } }]];
(async () => {
  const site = await open(); let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  await Promise.all(LOOKS.map(async ([way, query, look]) => {
    const p = await site.page(query, look), name = `${way} ${query}`, shot = n => out && p.screenshot({ path: path.join(out, `skip-${way}${query.slice(1)}-${n}.png`) }), wrong = new Set(), seen = [];
    if (query === '?he') { await p.click('.crumb .lang'); await p.waitForTimeout(300); }
    await ready(p, 0); await p.waitForTimeout(200); await p.click(`[data-way=${way}]`); await next(p); await next(p);
    const state = () => p.evaluate(() => { const $ = i => document.getElementById(i), n = $($('next').hidden ? 'fast' : 'next').getBoundingClientRect(), s = $('skip').getBoundingClientRect(); return { at: JSON.parse(localStorage.getItem('bandaged-step2')).at, step: +(/^\D*(3|4|5|6[abc]?)(?=:)/.exec($('where').textContent) || [0, '2'])[1].replace('6a', '6').replace('b', '.2').replace('c', '.3'), title: $('title').textContent, list: $('lines').textContent, button: $('skip').hidden ? '' : $('skip').getAttribute('aria-label'), over: Math.min(s.width, s.height) < 40 || Math.abs(s.top - n.top) > 2 || Math.max(s.left - n.right, n.left - s.right) > 24 || Math.max(s.left - n.right, n.left - s.right) < 4 || [...$('bar').children].some(b => b.scrollWidth > b.clientWidth), place: Math.round(n.left), wide: document.documentElement.scrollWidth > innerWidth, bar: $('bar').getBoundingClientRect().bottom <= innerHeight + 1 }; });
    const says = s => /must look like this now|צריכה להיראות עכשיו/.test(s.list);
    for (let k = 0; k < 8; k++) {
      const was = await state(); if (!was.button) break; if (was.over || was.wide || !was.bar) wrong.add(`the bar is not right: ${JSON.stringify(was)}`); if (!/(skip to|לדלג ל)/i.test(was.button)) wrong.add('it has no name'); if (says(was)) wrong.add('it says how the cube must look without a jump');
      if (!k) await shot('before'); await p.click('#skip'); await p.waitForTimeout(150); const now = await state(), end = !now.button; seen.push(end ? 'end' : now.step);
      if (now.place !== was.place) wrong.add('Next moves'); if (!says(now)) wrong.add('it does not say how the cube must look'); if (!end && now.step <= was.step) wrong.add(`from ${was.step} to ${now.step}`);
      await shot(end ? 'end' : `to-${now.step}`); if (end) break;
      await p.click('#back'); await p.waitForTimeout(100); if ((await state()).step >= now.step) wrong.add('Back is not in the step before'); await next(p); if ((await state()).at !== now.at) wrong.add('not the start of the step');
      await next(p); await next(p); const on = await state(); await p.reload(); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(300); if ((await state()).at !== on.at) wrong.add('a reload loses the place');
    }
    const errors = p.errors.filter(e => !/voice\/he\/index\.json/.test(e));      // there are no Hebrew clips yet
    ok(seen.join() === '3,4,5,6,6.2,6.3,end' && !wrong.size && !errors.length, `${name}: to ${seen.join(', ')} ${[...wrong].join('; ')} ${errors}`);
    // every text that this line can have
    const cut = await p.evaluate(async () => {
      const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { script } = await load('guide.js'), { ready } = await load('bank.js'), { readPage } = await load('page.js'), { show } = await load('words.js'), w = document.getElementById('where'), { yellowLayer } = await load('cube.js');
      const { cases } = readPage(await (await fetch('../../guides/bandaged-5x5/index.html')).text()), names = new Map();
      for (const c of await (await fetch('cubes.json')).json()) if (yellowLayer(ready(c))) for (const s of script(ready(c), cases, 'learn', 'bank')) { const p = s.place; if (p) for (const t of [p.number && `Case ${p.number}`, p.dw !== undefined && `Face ${p.side + 1} of 4 · Dw ${p.dw + 1} of 4`]) if (t) names.set(`${p.colour} ${t}`, [p.colour, t]); }
      return [...names].filter(([, [colour, t]]) => { const e = document.createElement('b'); e.className = colour; e.textContent = show(colour); w.replaceChildren(e, ' ', show(t)); return w.scrollWidth > w.clientWidth; }).map(([n]) => n);
    });
    ok(!cut.length, `${name}: the line is cut: ${cut.length ? `${cut.length} times, ${cut.slice(0, 3).join(' | ')}` : 'never'}`);
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
