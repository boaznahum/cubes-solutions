// Every sentence of the guiding on every screen, in both languages: does it fit into its place, and do the moves and the line at the top fit too? All pages of all ready cubes, both ways.   NODE_PATH=$(npm root -g) node test/texts.cjs
const { open } = require('./site.cjs');
(async () => {
  const app = await open(); let bad = 0;
  await Promise.all([[390, 664], [375, 553], [360, 640], [320, 568], [667, 375], [1280, 800]].flatMap(size => ['en', 'he'].map(async lang => {
    const [w, h] = size, p = await app.page(w, h); if (lang === 'he') await p.click('#lang'); await p.click('#choose'); await p.locator('#list button').first().click(); await p.waitForSelector('#guide:not([hidden])');
    const [n, wrong] = await p.evaluate(async lang => {
      const load = m => import(`./src/${m}.js`), [{ engine }, { page }, { solvedFrom, GUIDE }, { CELLS }, { byColours }, { reader }] = await Promise.all(['engine', 'guide', 'solved', 'cube', 'hand', 'assemble'].map(load)), json = async f => (await fetch(f)).json(), $ = id => document.getElementById(id);
      const solved = solvedFrom(await json(GUIDE + 'cube.json')), H = byColours(solved, reader(solved)), E = engine(solved), wrong = new Set(), seen = new Set(), tall = (e, what) => { const d = e.scrollHeight - e.clientHeight; if (d > 0) wrong.add(`${what}: ${d} too high: ${e.textContent}`); };
      $('count').textContent = '144/158'; if ($('tools').scrollWidth > $('tools').clientWidth) wrong.add('the line at the top is too wide');
      for (const { colours } of await json('cubes.json')) for (const way of ['beginner', 'advanced']) for (const part of E.solve(H.cubeOf(Object.fromEntries(CELLS.map((id, n) => [id, colours[n]]))), way)) {
        const { title, lines, then } = page(part, lang), key = JSON.stringify([title, lines, then, part.moves.length]); if (seen.has(key)) continue; seen.add(key);
        $('title').textContent = title; if ($('title').offsetHeight > 1.7 * parseFloat(getComputedStyle($('title')).fontSize)) wrong.add('two lines: ' + title);
        for (const l of [lines, then]) { $('told').replaceChildren(...l.map(([name, t]) => { const e = document.createElement('p'), b = document.createElement('b'); b.textContent = name && name + ': '; e.append(b, t); return e; })); tall($('told'), 'text'); }
        $('moves').className = part.moves.length > 10 ? 'many' : ''; $('moves').replaceChildren(...part.moves.map(m => Object.assign(document.createElement('span'), { textContent: m }))); if ($('moves').scrollWidth > $('moves').clientWidth) wrong.add(`moves too wide: ${part.moves.join(' ')}`);
      }
      return [seen.size, [...wrong]];
    }, lang);
    if (wrong.length) bad++; console.log(`${wrong.length ? 'WRONG' : 'ok   '} ${w} x ${h} ${lang}: ${n} pages${wrong.map(t => '\n   ' + t).join('')}`);
  })).map(j => j.catch(e => { bad++; console.log('WRONG', e.message.slice(0, 500)); })));
  await app.close(); process.exit(bad ? 1 : 0);
})();
