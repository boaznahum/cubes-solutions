// Pictures of the arrows of Step 1 (#265), one under the other: the page just before its first turn.   NODE_PATH=$(npm root -g) node test/look_arrows.cjs OUT.png
const { open } = require('./site.cjs');
(async () => {
  const site = await open(''), p = await site.page('', { viewport: { width: 1300, height: 700 }, deviceScaleFactor: 1 });
  await p.evaluate(async () => {
    const at = f => import(new URL('src/' + f, location.href).href), [{ Drawing }, { script, matters }, { Cube, SOLVED }, { readPage }, { needed }] = await Promise.all(['draw.js', 'guide.js', 'cube.js', 'page.js', 'view.js'].map(at)), rules = readPage(await (await fetch('../../guides/2x2x3/index.html')).text()).cases, got = {};
    for (let k = 1; k < 60; k++) { const f = 'UDFBRL', m = Array.from({ length: 12 }, (_, i) => f[(k * 7 + i * i * 5 + i * k) % 6] + ['', "'", '2'][(k + i * 3) % 3]).join(' '), l = script(new Cube(SOLVED).turn(m), rules, 'beginner'); l.forEach((s, i) => { const a = s.acts.find(a => a.arrows && !/^[xyz]/.test(a.arrows[0][1]))?.arrows; if (!a) return; const key = a[0][0] === 'layer' ? a[0].slice(0, 2).join() + s.stage : a[0].slice(0, 2).join(); got[key] ||= { s, a, faces: needed(l)[i] }; }); }
    document.body.replaceChildren(); document.body.style.cssText = 'margin:0;max-width:none;display:flex;flex-wrap:wrap;background:#fff';
    for (const [k, { s, a, faces }] of Object.entries(got).slice(0, 15)) { const b = document.createElement('div'), c = document.createElement('canvas'); c.style.cssText = 'width:250px;height:205px;display:block'; b.append(`${k} | ${s.title}`, c); document.body.append(b); const d = new Drawing(c); d.faces = faces; d.matters = matters(s) || null; d.show(s.cube, s.before); await d.grow(s.cube, s.before, a, 30); }
  });
  await p.waitForTimeout(300); await p.screenshot({ path: process.argv[2] }); await site.close(); process.exit(0);
})().catch(e => { console.error(e); process.exit(2); });
