// The big cube with the arrow of each named move, whole and half grown: ten pictures, the whole puzzle and all corners at once too.     NODE_PATH=$(npm root -g) node test/axis_look.cjs OUT.png
const { open } = require('./site.cjs');
(async () => {
  const s = await open(''), p = await s.page({ viewport: { width: 1500, height: 820 }, deviceScaleFactor: 1, hasTouch: true }, { at: '' }); await p.click('#choose'); await p.click('#list button:nth-child(1)');
  await p.evaluate(async () => {
    const at = location.href.replace(/[^/]*$/, ''), files = performance.getEntriesByType('resource').map(r => r.name), get = n => import(files.find(f => f.includes(`/src/${n}.js`)) || `${at}src/${n}.js`), [{ Drawing, VIEW }, { arrows }, { camera }, { step }] = await Promise.all(['draw', 'arrows', 'render', 'cube'].map(get));
    const cube = app.steps.find(x => x.cube.open).cube, box = document.createElement('div'); box.style.cssText = 'position:fixed;inset:0;z-index:99;background:#fff;display:flex;flex-wrap:wrap'; document.body.append(box);
    for (const what of ['URF', "ULF'", 'ULB', 'DLF', "urf'", 'dlf', 'hold UR', 'hold UB', 'hold FD', 'all -60']) { const c = document.createElement('canvas'), [kind, way] = what.split(' '), m = way ? { kind, what: +way || way } : { kind: what[0] < 'a' ? 'turn' : 'twist', what }; c.style.cssText = 'width:300px;height:400px'; box.append(c); const d = new Drawing(c); d.faces = ['R', 'D', 'B']; const goes = new Set(step(cube, m).moving); d.stays = q => !goes.has(q); await d.grow(cube, [], m, 1); d.show(cube); }
  }); await p.screenshot({ path: process.argv[2] }); console.log(p.errors.join('; ') || 'ok'); await s.close();
})().catch(e => { console.error(e.stack); process.exit(1); });
