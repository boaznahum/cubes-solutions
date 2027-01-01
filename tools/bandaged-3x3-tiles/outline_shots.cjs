// The outlines of a page of the app, before, in the middle of and after each turn, to look at (#280):   NODE_PATH=$(npm root -g) node tools/bandaged-3x3-tiles/outline_shots.cjs OUT.png KIND[:SUB] ...      KIND: point, seek, picture, circle, home; SUB: 2.3.1
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../apps/shared/test/cubes.cjs');
(async () => {
  const [out, ...kinds] = process.argv.slice(2), s = await serve(path.join(__dirname, '../..')), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1500, height: 900 } }); p.on('pageerror', e => console.log(e.message));
  await p.goto(`http://localhost:${s.address().port}/apps/bandaged-3x3-tiles/`);
  await p.evaluate(async kinds => {
    const load = f => import(new URL('src/' + f, location.href).href), [{ Drawing }, { engine }, { marks, dimmed }, { cubeAt }, { spec, quarters, CELLS, Cube }, { solvedFrom, GUIDE }, { lookIs }] = await Promise.all(['draw.js', 'engine.js', 'guide.js', 'parts.js', 'cube.js', 'solved.js', 'render.js'].map(load)), json = f => fetch(f).then(r => r.json());
    lookIs(await json(GUIDE + 'look.json')); const solved = solvedFrom(await json(GUIDE + 'cube.json')), E = engine(solved), bank = await json('cubes.json'), { byColours } = await load('hand.js'), { reader } = await load('assemble.js'), read = { ...reader(solved), ...byColours(solved, reader(solved)) }, pages = bank.flatMap(c => E.solve(read.cubeOf(Object.fromEntries(CELLS.map((id, i) => [id, c.colours[i]]))), 'beginner'));
    document.body.innerHTML = ''; document.body.style.cssText = 'margin:8px;max-width:none;background:#fff;color:#000';
    for (const k of kinds) {
      const [kind, sub] = k.split(':'), q = pages.filter(q => q.kind === kind && (!sub || q.sub === sub) && q.moves.length).sort((a, b) => a.moves.length - b.moves.length)[0]; if (!q) { document.body.append(`none: ${k}`); continue; }
      const h = document.createElement('div'); h.textContent = `${k} ${q.sub} ${q.pair || q.side || ''} ${q.from || q.at || ''} > ${q.to || ''}: ${q.moves.join(' ')}`; document.body.append(h); const row = document.createElement('div'); row.style.cssText = 'display:flex;flex-wrap:wrap'; document.body.append(row);
      const put = (n, t) => { const c = document.createElement('canvas'); c.style.cssText = 'width:180px;height:184px;display:block'; row.append(c); const cube = cubeAt(q, n), m = t && q.moves[n], [axis, layers] = m ? spec(m) : []; new Drawing(c).show(dimmed(q, cube, E), marks(q, cube, E, n), t ? { axis, layers, angle: quarters(m) * Math.PI / 2 * t } : undefined); };
      for (let n = 0; n <= q.moves.length; n++) { put(n); if (n < q.moves.length) put(n, .4); }
    }
  }, kinds);
  await p.screenshot({ path: out, fullPage: true }); await b.close(); s.close();
})();
