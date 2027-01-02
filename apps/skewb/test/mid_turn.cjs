// Pictures in the middle of turns while a place is outlined in cyan (#280): three moments of each of the first N such turns, a row for each turn.
//   NODE_PATH=$(npm root -g) node test/mid_turn.cjs OUT.png [ready Skewb: c05] [N: 3]
const { chromium } = require('playwright'), path = require('path'), { serve } = require('../../shared/test/cubes.cjs'), [, , OUT, ID = 'c05', N = '3'] = process.argv;
(async () => {
  const s = await serve(path.join(__dirname, '../../..')), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1100, height: 400 * +N } }); p.on('pageerror', e => console.log('WRONG', e.message));
  await p.goto(`http://localhost:${s.address().port}/apps/skewb/cubes.json`);
  const names = await p.evaluate(async ([ID, N]) => {
    const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), [{ Drawing, carried }, { script, matters }, { readPage }, { ready }, { inTurn, placeOf, spec, squares, whole }] = await Promise.all(['draw.js', 'guide.js', 'page.js', 'bank.js', 'cube.js'].map(load));
    const { cases } = readPage(await (await fetch('/guides/skewb/index.html')).text()), c = (await (await fetch('cubes.json')).json()).find(c => c.id === ID), steps = script(ready(c), cases, 'beginner'), out = [];
    document.body.innerHTML = '';
    for (const s of steps) { let cube = s.cube.copy(), marks = s.before; for (const m of s.turn) {
      const cyan = marks.filter(x => x.colour === 'cyan'); if (cyan.length && !whole(m) && out.length < N) {
        const row = document.body.appendChild(document.createElement('div')); row.style = 'display:flex'; out.push(`${s.title}: ${m}, cyan at ${cyan.map(x => x.at)}`);
        for (const f of [.2, .5, .8]) { const el = row.appendChild(document.createElement('canvas')); el.style = 'width:350px;height:357px'; const d = new Drawing(el); d.matters = matters(s); const next = cube.copy().turn(m); d.show(cube, marks.map(x => (x.colour === 'orange' ? x : { ...x, still: true, leaves: inTurn(spec(m), placeOf(squares(x.at)[0])) })), { move: spec(m), f, part: f, next, then: carried(marks, m), more: () => false }); }
      } cube = cube.copy().turn(m); marks = carried(marks, m); } }
    return out;
  }, [ID, +N]);
  console.log(names.join('\n')); await p.screenshot({ path: OUT }); await b.close(); s.close();
})();
