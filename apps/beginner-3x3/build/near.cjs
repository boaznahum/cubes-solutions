// Pictures for Boaz to choose from (#258, #268): the hidden faces nearer to the cube, or only the one that matters. The app itself isn't changed: src/render.js and src/draw.js get other numbers on their way to the page.
//   NODE_PATH=$(npm root -g) node build/near.cjs OUT.png
const { open } = require('../test/site.cjs'), fs = require('fs'), path = require('path'), ROOM = [358, 503];      // the room for the cube on a phone of 390 x 844
/** far: how far out the faces float; faces: which of them; units: the room that the picture needs, [wide, high, where the middle is from the top]. */
const WAYS = [
  ['1. As it is now', 2.75, 'LBD', [10.44, 10.65, 4.74]], ['2. Nearer', 2.3, 'LBD', [9.7, 9.95, 4.4]],
  ['3. Only the face that matters', 2.55, 'D', [5.7, 9.05, 3.25]], ['4. None, when none matters', 2.75, '', [5.7, 6.5, 3.25]],
];
(async () => {
  const site = await open(), b = []; let first = 0;
  for (const [text, far, faces, [w, h, top]] of WAYS) {
    const p = await site.page('?x=' + far, { viewport: { width: 390, height: 600 }, deviceScaleFactor: 2 }), s = Math.min(ROOM[0] / w, ROOM[1] / h); first ||= s;
    const other = (file, ...to) => p.route(`**/src/${file}`, r => { let t = fs.readFileSync(path.join(__dirname, '../src', file), 'utf8'); for (const [a, c] of to) { if (!t.includes(a)) throw new Error(`${file}: no "${a}"`); t = t.replace(a, c); } r.fulfill({ contentType: 'text/javascript', body: t }); });
    await other('render.js', ['OUT = 2.75', `OUT = ${far}`], ['hidden = id =>', `hidden = id => '${faces}'.includes(id[0]) &&`], ['of [[-1, 0, 0], [0, 0, -1], [0, -1, 0]]', `of [[-1, 0, 0], [0, 0, -1], [0, -1, 0]].filter((_, i) => '${faces}'.includes('LBD'[i]))`]);
    await other('draw.js', ['this.names([[', `this.names(${faces.length === 3} ? [[`], ['.map(([t, p]) => [T(t), p])', ".map(([t, p]) => [T(t), p]) : []"], ['h = w * (this.small ? 1.12 : 1.02)', `h = w * ${h / w}`], ['/ (this.small ? 5.5 : 10.44)', `/ ${w}`], ['this.oy = this.el.height * (this.small ? .5 : .445)', `this.oy = this.el.height * ${top / h}`]);
    await p.reload(); await p.evaluate(async ([text, wide, size]) => {
      const I = f => import(new URL('src/' + f, location.href.split('?')[0]).href), { Drawing } = await I('draw.js'), { Cube, SOLVED } = await I('cube.js'), { drawn } = await I('arrows.js'), { script, held, matters } = await I('guide.js'), { readPage } = await I('page.js'), { simple } = await I('simple.js');
      const rules = simple(readPage(await (await fetch('../../guides/beginner-3x3/index.html')).text()).cases), s = script(held(new Cube(SOLVED).turn("R U F' D2 L B' U2 R' F D L2 B U' R2 F2 D' L U B2")), rules, 'beginner').find(s => s.acts.some(a => a.arrows?.[0][0] === 'rise'));
      document.body.innerHTML = ''; document.body.style.cssText = 'margin:0;padding:12px 16px;text-align:center;font:600 20px system-ui'; const c = document.createElement('canvas'), t = document.createElement('div'), l = document.createElement('div'); t.textContent = text; l.textContent = `cube ${size}%`; l.style.cssText = 'font:400 16px system-ui;color:#666;margin-bottom:8px'; c.style.width = wide + 'px'; document.body.append(t, l, c);
      const d = new Drawing(c); d.matters = matters(s) || null; d.arrows = drawn(s.acts.find(a => a.arrows).arrows); d.show(s.cube, s.acts.find(a => a.marks)?.marks || s.before);
    }, [text, w * s, Math.round(s / first * 100)]); await p.waitForTimeout(300); b.push((await p.screenshot()).toString('base64')); if (p.errors.length) console.log(text, p.errors);
  }
  const p = await site.page('', { viewport: { width: 1560, height: 600 }, deviceScaleFactor: 1.5 }); await p.setContent(`<body style="margin:0;display:flex">${b.map(x => `<img width=390 src="data:image/png;base64,${x}">`).join('')}`); await p.waitForTimeout(300); await p.screenshot({ path: process.argv[2] }); await site.close();
})().catch(e => { console.error(e.message); process.exit(1); });
