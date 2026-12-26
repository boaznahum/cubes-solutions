// The drawn cube in big: ready cubes with outlines, a turning layer and pale squares; and how long one picture takes (#78).   NODE_PATH=$(npm root -g) node test/drawn_shots.cjs OUT.png [live] [plain]      plain: as on a phone without WebGL
const { chromium } = require('playwright'), { open } = require('./site.cjs'), [out, ...how] = process.argv.slice(2);
(async () => {
  const site = await open(how.includes('live') ? 'live' : undefined), p = await site.page('', { viewport: { width: 390, height: 700 }, deviceScaleFactor: +(process.env.DPR || 3) }), { shots, ms } = await p.evaluate(async plain => {
    if (plain) { const get = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (kind, ...more) { return /webgl/.test(kind) ? null : get.call(this, kind, ...more); }; }
    const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing } = await load('draw.js'), { script } = await load('guide.js'), { ready } = await load('bank.js'), { readPage, readLater } = await load('page.js'), { spec } = await load('cube.js');
    const text = async f => (await fetch('../../guides/' + f)).text(), html = await text('bandaged-5x5/index.html'), { cases } = readPage(html), later = readLater(html, JSON.parse(await text('bandaged-5x5/algs.json')), await text('beginner-3x3/index.html')), bank = await (await fetch('cubes.json')).json();
    const e = document.createElement('canvas'); e.className = 'cube'; e.style.width = '360px'; document.body.prepend(e); await document.fonts.ready; const d = new Drawing(e), shots = [], shot = () => shots.push(e.toDataURL());
    const find = (name, test) => script(ready(bank.find(c => c.name === name)), cases, 'learn', 'bank', later).find(test), turn = a => { const [axis, layers, k] = spec(a.move); return { axis, layers, angle: (k === 3 ? -1 : k) * Math.PI / 5 }; };
    const two = find('All three colours: green, blue and grey', s => s.sequence && s.together !== undefined && s.marks.length || s.tile), one = two || find('The hardest', s => s.sequence);
    const a = one.acts.find(a => a.move); d.show(one.cube, a.along || one.before || one.marks); shot(); d.show(one.cube, a.along || one.marks, turn(a)); shot();
    const s = find('Step 5: nearly every case', s => s.place?.stage === 'middle' && s.sequence?.length > 2), b = s.acts.find(a => a.move); d.pale = s.pale; d.show(s.cube, b.along); shot();
    const six = find('Step 6: a short one', s => s.place?.part === 6 && s.sequence?.length > 2 && s.acts.some(a => a.along?.length)), c = six.acts.find(a => a.move); d.pale = six.pale || null; d.show(six.cube, c.along); shot();
    const t = performance.now(); for (let k = 0; k < 20; k++) d.show(one.cube, one.marks, turn(a)); e.getContext('2d').getImageData(0, 0, 1, 1); return { shots, ms: (performance.now() - t) / 20 };
  }, how.includes('plain'));
  console.log(`one picture: ${ms.toFixed(1)} ms`); if (p.errors.length) console.log(p.errors.join('\n'));
  const b = await chromium.launch(), q = await b.newPage({ viewport: { width: 2300, height: 640 } }); await q.setContent(`<body style="margin:0;background:#fbfaf6;display:flex;width:max-content">${shots.map(s => `<img style="height:570px" src="${s}">`).join('')}`); await q.waitForTimeout(300); await q.locator('body').screenshot({ path: out }); await b.close(); await site.close(); process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
