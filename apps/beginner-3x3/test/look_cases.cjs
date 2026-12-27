// The cases that the shape of the cube can break, big and as on a phone, light and dark (issue 186).   NODE_PATH=$(npm root -g) node test/look_cases.cjs OUT.png
// A white piece in an outline on the light page, outlines on orange squares, arrows over the round edge pieces.
const { open } = require('./site.cjs'), [out] = process.argv.slice(2);
(async () => {
  const site = await open(''), p = await site.page('', { viewport: { width: 1660, height: 1000 }, deviceScaleFactor: 2 });
  for (const dark of [false, true]) {
    await p.emulateMedia({ colorScheme: dark ? 'dark' : 'light' });
    await p.evaluate(async dark => {
      const { Drawing } = await import('./src/draw.js'), { drawn } = await import('./src/arrows.js'), { Cube, SOLVED } = await import('./src/cube.js');
      if (!dark) { document.body.replaceChildren(); document.body.style.cssText = 'margin:0;max-width:none;display:block'; }
      const row = document.createElement('div'); row.style.cssText = `display:grid;grid-template-columns:repeat(4,400px);gap:10px;padding:10px;font:15px system-ui;background:${dark ? '#1b1b19;color:#eee' : '#fcfaf6;color:#222'}`; document.body.append(row);
      const put = (t, turns, marks, arrows = [], matters) => { const d = document.createElement('div'), c = document.createElement('canvas'); d.textContent = t; c.style.cssText = 'display:block;width:400px'; d.append(c); row.append(d); const x = new Drawing(c); x.matters = matters; x.arrows = drawn(arrows); x.show(new Cube(SOLVED).turn(turns), marks); };
      const o = (...l) => l.map(at => ({ at, colour: 'orange' })), white = "z2 U";
      put('White in an outline', white, o('UF', 'UFR', 'UL')); put('Orange in an outline', "y'", o('UF', 'FR', 'UFL').concat({ at: 'DFR', colour: 'cyan' }));
      put('Down to the right, round the top', '', o('UF'), [['in', 1], ['round', 'UFR', 'UBL', 'UFL']]); put('A swap, and a stuck edge', '', [], [['swap', 'UL', 'UF'], ['pop']]);
    }, dark);
  }
  await p.screenshot({ path: out, fullPage: true }); console.log(out, p.errors.join('; ') || 'no errors'); await site.close(); process.exit(p.errors.length ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(1); });
