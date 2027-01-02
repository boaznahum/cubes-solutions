// Every sentence of the guiding on every screen, in both languages: does it fit into its place, and do the moves and the line at the top fit too? All pages of all ready cubes, both ways.   NODE_PATH=$(npm root -g) node test/texts.cjs
const { open } = require('./site.cjs');
(async () => {
  const app = await open(); let bad = 0;
  await Promise.all([[390, 664], [375, 553], [360, 640], [320, 568], [667, 375], [1280, 800]].flatMap(size => ['en', 'he'].map(async lang => {
    const [w, h] = size, p = await app.page(w, h); if (lang === 'he') await p.click('#lang'); await p.click('#choose'); await p.locator('#list button').first().click(); await p.waitForSelector('#guide:not([hidden])');
    const [n, wrong] = await p.evaluate(async lang => {
      const load = m => import(`./src/${m}.js`), [{ engine }, { homes, page }, { solvedFrom, GUIDE }, { CELLS }, { byColours }, { reader }] = await Promise.all(['engine', 'guide', 'solved', 'cube', 'hand', 'assemble'].map(load)), json = async f => (await fetch(f)).json(), $ = id => document.getElementById(id);
      const solved = solvedFrom(await json(GUIDE + 'cube.json')), H = byColours(solved, reader(solved)), E = engine(solved), wrong = new Set(), seen = new Set(), tall = (e, what) => { const l = e.children, d = Math.round(l[l.length - 1].getBoundingClientRect().bottom - l[0].getBoundingClientRect().top - e.clientHeight); if (d > 0) wrong.add(`${what}: ${d} too high: ${e.textContent}`); };
      $('pause').click(); $('count').textContent = '144/158'; for (const id of ['tools', 'head']) { const r = $(id).getBoundingClientRect(); if ($(id).scrollWidth > $(id).clientWidth + 1 || r.left < 0 || r.right > innerWidth) wrong.add(`#${id} is too wide`); } { const v = $('version').getBoundingClientRect(), l = $('lostBtn').getBoundingClientRect(); if (v.left < l.right && l.left < v.right) wrong.add('the version lies under "I\'m lost"'); }
      for (const { colours } of await json('cubes.json')) for (const way of ['beginner', 'advanced']) for (const part of E.solve(H.cubeOf(Object.fromEntries(CELLS.map((id, n) => [id, colours[n]]))), way)) {
        const { title, lines, then } = page(part, lang), key = JSON.stringify([title, lines, then, part.moves.length]); if (seen.has(key)) continue; seen.add(key);
        $('title').textContent = title; if ($('title').offsetHeight > 1.7 * parseFloat(getComputedStyle($('title')).fontSize)) wrong.add('two lines: ' + title); { const n = homes(part, part.before, E), h = $('homes'), row = $('titled').getBoundingClientRect(); h.hidden = n === null; h.textContent = lang === 'he' ? '4 מתוך 4 בבית' : '4 of 4 home'; for (const e of n === null ? [$('title')] : [$('title'), h]) { const b = document.createRange(); b.selectNodeContents(e); const c = b.getBoundingClientRect(); if (c.left < row.left - 1 || c.right > row.right + 1) wrong.add(`the row of the title is too wide: ${title}, by ${Math.round(Math.max(row.left - c.left, c.right - row.right))}`); } }
        for (const l of [lines, then]) { $('told').replaceChildren(...l.map(([name, t]) => { const e = document.createElement('p'), b = document.createElement('b'); b.textContent = name && name + ': '; e.append(b, t); return e; })); tall($('told'), 'text'); }
        $('row').className = part.moves.length > 10 ? 'many' : ''; $('row').replaceChildren(...part.moves.map(m => Object.assign(document.createElement('span'), { textContent: m }))); if ($('row').scrollWidth > $('row').clientWidth) wrong.add(`moves too wide: ${part.moves.join(' ')}`);
      }
      return [seen.size, [...wrong]];
    }, lang);
    if (wrong.length) bad++; console.log(`${wrong.length ? 'WRONG' : 'ok   '} ${w} x ${h} ${lang}: ${n} pages${wrong.map(t => '\n   ' + t).join('')}`);
  })).map(j => j.catch(e => { bad++; console.log('WRONG', e.message.slice(0, 500)); })));
  await app.close(); process.exit(bad ? 1 : 0);
})();
