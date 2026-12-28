// The cube of the app beside the guide's sample, to compare the look (issue 186).   NODE_PATH=$(npm root -g) node test/look_beside.cjs SAMPLE.png OUT.png
// SAMPLE.png: tools/beginner-3x3/review/look-sample.png of the guide. Left the guide's drawing, right the app's of the same case; then a turn, and a page on a phone, light and dark.
const { open, ready, next } = require('./site.cjs'), { readFileSync } = require('fs'), { devices } = require('playwright'), [sample, out] = process.argv.slice(2);
(async () => {
  const site = await open(''), shots = [];
  for (const colorScheme of ['light', 'dark']) { const p = await site.page('', { ...devices['iPhone 13'], colorScheme }); await ready(p, 0); for (let i = 0; i < 4; i++) await next(p); await p.waitForTimeout(1500); shots.push((await p.screenshot()).toString('base64')); }
  const p = await site.page('', { viewport: { width: 1240, height: 1000 }, deviceScaleFactor: 2 });
  await p.evaluate(async ([sample, shots]) => {
    const { Drawing } = await import('./src/draw.js'), { Cube, SOLVED } = await import('./src/cube.js');
    document.body.replaceChildren(); document.body.style.cssText = 'margin:0;padding:12px;max-width:none;display:grid;grid-template-columns:400px 400px 400px;gap:10px;background:#fff;color:#222;font:15px system-ui'; const cell = t => { const d = document.createElement('div'); d.textContent = t; document.body.append(d); return d; };
    const guide = async (t, x, y, w, h) => { const i = new Image(); i.src = 'data:image/png;base64,' + sample; await i.decode(); const c = document.createElement('canvas'); c.width = w; c.height = h; c.style.cssText = 'display:block;width:' + w * .74 + 'px'; c.getContext('2d').drawImage(i, x, y, w, h, 0, 0, w, h); cell(t).append(c); };
    const app = (t, show) => { const c = document.createElement('canvas'); c.style.cssText = 'display:block;width:400px'; cell(t).append(c); show(new Drawing(c)); };
    await guide('Guide: edge to the right, before', 90, 2700, 360, 420);
    app('App: the same case', d => { d.matters = n => !n.includes('Y'); d.show(new Cube(SOLVED).turn("F' U' F U R U R' U'"), [{ at: 'UF', colour: 'orange' }]); });
    app('App: a layer on its way', d => d.show(new Cube(SOLVED), [], { axis: 1, layers: [1], angle: -.6 }));
    await guide('Guide: back right, before', 80, 3260, 480, 460);
    app('App: the same case', d => { d.matters = n => n.length === 2 && n.includes('W'); d.show(new Cube(SOLVED).turn("z2 U' R U"), [{ at: 'BR', colour: 'orange' }]); });
    const d = cell('App: on a phone, light and dark'); for (const s of shots) { const i = new Image(); i.src = 'data:image/png;base64,' + s; await i.decode(); i.style.cssText = 'width:195px;margin-right:5px'; d.append(i); if (i === d.querySelector('img')) d.insertBefore(document.createElement('br'), i); }
  }, [readFileSync(sample).toString('base64'), shots]);
  await p.screenshot({ path: out }); console.log(out, p.errors.join('; ') || 'no errors'); await site.close(); process.exit(p.errors.length ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(1); });
