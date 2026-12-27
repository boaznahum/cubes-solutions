// The drawing of an older commit above the one of now, as big as on a phone: a scrambled Skewb, a page with grey, outlines and an arrow, the middle of a turn, outlines on their own colour. Also the time for a picture.
//   NODE_PATH=$(npm root -g) node test/real_look.cjs OLD-COMMIT OUT.png [dark]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process'), ROOT = path.join(__dirname, '../../..'), [old, out, dark] = process.argv.slice(2);
const TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.json': 'application/json' }, was = execFileSync('git', ['show', `${old}:apps/skewb/src/render.js`], { cwd: ROOT }); let then = true;
const server = http.createServer((q, a) => { const f = path.join(ROOT, q.url.split('?')[0]); fs.readFile(f, (e, d) => { if (then && f.endsWith('skewb/src/render.js')) d = was; a.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'text/plain' }); a.end(e ? '' : d); }); }).listen(0, async () => {
  const b = await chromium.launch(), shots = [], times = [];
  for (then of [true, false]) {
    const p = await (await b.newContext({ viewport: { width: 1590, height: 400 }, deviceScaleFactor: 2 })).newPage(); p.on('pageerror', e => console.log('WRONG', e.message)); p.on('console', m => m.type() === 'error' && console.log(m.text()));
    await p.goto(`http://localhost:${server.address().port}/apps/skewb/package.json`);
    times.push(await p.evaluate(async dark => {
      document.body.innerHTML = ''; document.body.style.cssText = `margin:0;background:${dark ? '#15171c' : '#fff'};color:${dark ? '#eee' : '#222'};display:grid;grid-template-columns:repeat(4,390px);gap:10px`;
      const load = f => import('/apps/skewb/src/' + f), [{ Drawing }, { Cube, SOLVED, spec }, { drawn }, R] = await Promise.all(['draw.js', 'cube.js', 'arrows.js', 'render.js'].map(load));
      const m = new Cube(SOLVED).turn("R L y R' side L' R y L"), add = (c, marks, turning, set = () => {}) => { const e = document.createElement('canvas'); e.style.width = '390px'; document.body.append(e); const d = new Drawing(e); set(d); d.show(c, marks, turning); };
      add(m, []); add(m, [{ at: 'DLB', colour: 'orange' }, { at: 'DRF', colour: 'cyan' }], null, d => { d.matters = n => n.includes('W'); d.arrows = drawn([['turn', 'R']]); }); add(m, [{ at: 'URF', colour: 'orange' }], { move: spec('R'), f: .4 }); add(new Cube(SOLVED), [{ at: 'R', colour: 'orange' }, { at: 'L', colour: 'orange' }, { at: 'URF', colour: 'orange' }, { at: 'F', colour: 'cyan' }]);
      const S = R.scene(), px = new Uint8Array(4), one = () => { S.start(900, 1100, 180, 450, 500); R.solid(S, id => SOLVED[id], [], { move: spec('R'), f: .4 }); R.floating(S, id => SOLVED[id], []); S.g.readPixels(0, 0, 1, 1, S.g.RGBA, S.g.UNSIGNED_BYTE, px); }; for (let i = 0; i < 5; i++) one(); const t = performance.now(); for (let i = 0; i < 40; i++) one(); return ((performance.now() - t) / 40).toFixed(1);
    }, !!dark)); shots.push((await p.screenshot()).toString('base64')); await p.context().close();
  }
  const q = await b.newPage({ viewport: { width: 1590, height: 810 }, deviceScaleFactor: 2 }); await q.setContent(`<style>body{margin:0;background:#999}img{width:1590px;display:block;margin-bottom:10px}</style>${shots.map(s => `<img src="data:image/png;base64,${s}">`).join('')}`); await q.screenshot({ path: out });
  console.log(`one picture without a graphics card: ${times[0]} ms before, ${times[1]} ms now`); await b.close(); server.close();
});
