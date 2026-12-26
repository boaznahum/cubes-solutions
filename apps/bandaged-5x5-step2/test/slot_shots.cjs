// Pictures of a row of moves while it is played, with its orange and cyan outlines (#75): before each turn, and in the middle of it.   NODE_PATH=$(npm root -g) node test/slot_shots.cjs OUT.png CUBE STEP...
//   CUBE: the number of the ready cube; STEP: 1 to 6, one line for each: its first row of more than two moves with a cyan outline
const { chromium } = require('playwright'), { open } = require('./site.cjs'), [out, n, ...parts] = process.argv.slice(2);
(async () => {
  const site = await open(), p = await site.page('', { viewport: { width: 390, height: 700 } }), rows = await p.evaluate(async ([n, parts]) => {
    const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing } = await load('draw.js'), { script } = await load('guide.js'), { ready } = await load('bank.js'), { readPage, readLater } = await load('page.js'), { spec, moved } = await load('cube.js');
    const text = async f => (await fetch('../../guides/' + f)).text(), html = await text('bandaged-5x5/index.html'), { cases } = readPage(html), later = readLater(html, JSON.parse(await text('bandaged-5x5/algs.json')), await text('beginner-3x3/index.html'));
    const steps = script(ready((await (await fetch('cubes.json')).json())[n]), cases, 'quick', 'bank', later), e = document.createElement('canvas'); e.className = 'cube'; e.style.width = '340px'; document.body.prepend(e); await document.fonts.ready; const d = new Drawing(e), rows = [];
    for (const part of parts) {
      const s = steps.find(s => (s.place?.part || s.part || 2) === +part && s.turn.length > 2 && s.acts.some(a => a.move && a.along?.some(m => m.colour === 'cyan'))); if (!s) { rows.push([`step ${part}: none`]); continue; }
      const l = [`step ${part}: ${s.title}`]; let c = s.cube.copy(); const shot = () => l.push(e.toDataURL());
      for (const a of s.acts.filter(a => a.move)) { const [axis, layers, k] = spec(a.move); d.show(c, a.along); shot(); d.show(c, a.along, { axis, layers, angle: (k === 3 ? -1 : k) * Math.PI / 4 }); shot(); c = c.copy().turn(a.move); } d.show(c, s.marks); shot(); rows.push(l);
    }
    return rows;
  }, [+n, parts]);
  const b = await chromium.launch(), q = await b.newPage({ viewport: { width: 2000, height: 900 } }); await q.setContent(`<body style="margin:0;background:#fff;font:20px sans-serif;width:max-content">${rows.map(([t, ...l]) => `<p style="margin:4px">${t}</p>${l.map(s => `<img style="height:190px" src="${s}">`).join('')}`).join('')}`); await q.waitForTimeout(300); await q.locator('body').screenshot({ path: out }); await b.close(); await site.close(); process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
