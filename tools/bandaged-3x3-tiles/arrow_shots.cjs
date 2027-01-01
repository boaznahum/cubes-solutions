// Every arrow before the moves, once for each way of a corner (#265), each turn of the whole cube (#260) and each first turn, to look at:   NODE_PATH=$(npm root -g) node tools/bandaged-3x3-tiles/arrow_shots.cjs OUT.png [WIDTH]
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../apps/shared/test/cubes.cjs');
(async () => {
  const [out, wide = '270'] = process.argv.slice(2), s = await serve(path.join(__dirname, '../..')), b = await chromium.launch(), p = await b.newPage({ viewport: { width: +wide * 5 + 20, height: 900 } }); p.on('pageerror', e => console.log(e.message));
  await p.goto(`http://localhost:${s.address().port}/apps/bandaged-3x3-tiles/`);
  console.log(await p.evaluate(async wide => {
    const load = f => import(new URL('src/' + f, location.href).href), [{ Drawing }, { engine }, { marks, dimmed, flight }, { turning }, { LESSONS, lesson }, { CELLS }, { solvedFrom, GUIDE }, { lookIs }] = await Promise.all(['draw.js', 'engine.js', 'guide.js', 'arrows.js', 'lesson.js', 'cube.js', 'solved.js', 'render.js'].map(load)), json = f => fetch(f).then(r => r.json());
    lookIs(await json(GUIDE + 'look.json')); const solved = solvedFrom(await json(GUIDE + 'cube.json')), E = engine(solved), bank = await json('cubes.json'), { byColours } = await load('hand.js'), { reader } = await load('assemble.js'), read = { ...reader(solved), ...byColours(solved, reader(solved)) }, cubes = bank.map(c => read.cubeOf(Object.fromEntries(CELLS.map((id, i) => [id, c.colours[i]]))));
    document.body.innerHTML = ''; document.body.style.cssText = 'margin:8px;max-width:none;background:#fff;color:#000;display:flex;flex-wrap:wrap'; const seen = new Set();
    const put = (q, arrows, text) => { if (seen.has(text)) return; seen.add(text); const d = document.createElement('div'), c = document.createElement('canvas'); d.textContent = text; c.style.cssText = `width:${wide}px;height:${wide * 1.02}px;display:block`; d.append(c); document.body.append(d); const w = new Drawing(c); w.arrows = arrows; w.show(dimmed(q, q.before, E, -1), marks(q, q.before, E, 0)); };
    for (const q of [...cubes.flatMap(c => [...E.solve(c, 'beginner'), ...E.solve(c, 'advanced')]), ...LESSONS.flatMap(n => lesson(n, E, solved))]) {
      const l = flight(q, E); if (l.length) put(q, l, q.pair ? `${q.from} to ${q.to}` : q.says ? `lesson ${q.lesson} ${q.id}` : q.kind); if (q.kind === 'hold') put(q, turning(q.moves[0]), q.moves.join(' '));
    }
    return seen.size + ' pictures';
  }, +wide));
  await p.screenshot({ path: out, fullPage: true }); await b.close(); s.close();
})();
