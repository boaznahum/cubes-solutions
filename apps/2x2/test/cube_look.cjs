// The cube alone, big, to compare it with the photos and the guide's pictures.   NODE_PATH=$(npm root -g) node test/cube_look.cjs OUT.png [WIDTH of one cube]
// Light and dark: outlined pieces with grey ones, half a turn of the bottom and of the right side, orange and cyan outlines on every colour, the small picture.
const { open } = require('./site.cjs'), [out, width = 420] = process.argv.slice(2);
(async () => {
  const site = await open(''); const p = await site.page('', { viewport: { width: 5 * width + 60, height: 2.1 * width + 40 }, deviceScaleFactor: 1 });
  const ms = [];
  for (const dark of [false, true]) {
    await p.emulateMedia({ colorScheme: dark ? 'dark' : 'light' });
    ms.push(await p.evaluate(async ([dark, w]) => {
      const { Drawing } = await import('./src/draw.js'), { Cube, SOLVED } = await import('./src/cube.js');
      if (!dark) { document.body.replaceChildren(); document.body.style.cssText = 'margin:0;max-width:none;display:block'; }
      const row = document.createElement('div'); row.style.cssText = `display:flex;gap:10px;padding:5px;background:${dark ? '#16171a' : '#fff'}`; document.body.append(row);
      const put = (small, show) => { const c = document.createElement('canvas'); c.style.width = (small ? w / 2 : w) + 'px'; c.style.alignSelf = 'center'; row.append(c); const d = new Drawing(c, small); show(d); return d; };
      const solved = new Cube(SOLVED), mixed = new Cube(SOLVED).turn("R U F2 L' D B"), t = performance.now();
      put(false, d => { d.matters = n => ['OWY', 'BOW', 'BOY', 'GOW'].includes(n) || n.includes('W') && n.includes('O'); d.show(solved, [{ at: 'DFL', colour: 'orange' }]); });
      put(false, d => d.show(solved, [], { axis: 1, layers: [-.5], angle: 1.05 }));
      put(false, d => d.show(solved, [], { axis: 0, layers: [.5], angle: -.8 }));
      put(false, d => d.show(mixed, [{ at: 'UFR', colour: 'orange' }, { at: 'UFL', colour: 'cyan' }, { at: 'DBR', colour: 'orange' }, { at: 'DFL', colour: 'cyan' }]));
      put(true, d => d.show(mixed)); put(true, d => d.show(solved));
      return Math.round(performance.now() - t);
    }, [dark, +width]));
  }
  await p.screenshot({ path: out }); console.log(`${out}; ${ms} ms; ${p.errors.length ? 'ERRORS ' + p.errors.join('; ') : 'no errors'}`); await site.close(); process.exit(p.errors.length ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(1); });
