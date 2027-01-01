// Pictures of the arrows on the app's cube, for Boaz to choose from: real steps of the app, with what would be drawn before their first turn.
//   NODE_PATH=$(npm root -g) node build/arrows.cjs OUTDIR [NAME]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..'), [out, only] = process.argv.slice(2);
// each picture: its columns: [text, the case, the arrows that it must have (the start of them)]
const PICTURES = {
  layer3: [['Above its centre', 'middle:U', 'layer,U,'], ['the other way', 'middle:U\'', 'layer,U\','], ['twice', 'middle:U2', 'layer,U2,']], layer2: [['Below its place: D', 'corners:D', 'layer,D,'], ["D'", "corners:D'", "layer,D',"], ['D2', 'corners:D2', 'layer,D2,']],
  layer4: [['The L to its hold', 'up:U', 'layer,U,UF'], ['The L, twice', 'up:U2', 'layer,U2,'], ['The right edge', 'sides:U', 'layer,U,UB'], ['Between the swaps', "sides:U'", "layer,U',UL"]],
  cross1: [['The place comes to the edge', 'cross:U', 'layer,U,UF'], ['Right', 'cross:R', 'layer,R,'], ['Left', "cross:L'", "layer,L',"], ['Half a turn', 'cross:F2', 'layer,F2,'], ['Back', 'cross:B', 'layer,B,'], ["Back, B'", "cross:B'", "layer,B',"], ['At the bottom: D', 'cross:D', 'layer,D,'], ['At the bottom: D2', 'cross:D2', 'layer,D2,']],
  whole: [['y', 'cross:y', 'layer,y'], ["y'", "cross:y'", "layer,y'"], ['y2', 'cross:y2', 'layer,y2'], ['x2', 'middle:x2', 'layer,x2']],
  corners: [['White faces the right', 'corner-in', 'rise,R'], ['White faces the front', 'corner-in', 'rise,F'], ['White faces down', 'corner-in', 'tip'], ['It is on top, turned', 'corner-out', 'down,UFR']], next6: [['The next corner', "twist:U'", "layer,U'"], ['twice', "twist:U',U'", "layer,U'"]],
  middle: [['Down to the right', 'middle-in', 'in,1'], ['Down to the left', 'middle-in', 'in,-1']], stuck: [['A stuck edge pops out', 'middle-out', 'pop']],
  cross: [['Dot: next an L', 'cross-up', 'roll,UF,F,roll,UR'], ['L: next a line', 'cross-up', 'roll,UR,R,drop'], ['Line: next the cross', 'cross-up', 'roll,UF,F,roll,UB']], swap: [['The swap', 'swap', 'swap']],
  places: [['Corners to their places', 'places', 'round'], ['No corner in its place', 'places-none', 'round']], twist: [['Yellow is on the right', 'twist', 'roll,UFR,R'], ['Yellow is in front', 'twist', 'roll,UFR,F']],
};
const server = http.createServer((q, r) => { const f = path.join(root, q.url.split('?')[0]); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(200, { 'content-type': 'text/html' }); return r.end('<!doctype html>'); } r.writeHead(200, { 'content-type': f.endsWith('.js') ? 'text/javascript' : 'text/html' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const b = await chromium.launch();
  await Promise.all(Object.entries(PICTURES).filter(([n]) => !only || n === only).map(async ([n, cols]) => {
    const p = await b.newPage({ viewport: { width: 400 * Math.min(2, cols.length) + 20, height: 460 * Math.ceil(cols.length / 2) + 10 }, deviceScaleFactor: 2 }); p.on('pageerror', e => console.log('ERROR', e.message)); await p.goto(`http://localhost:${server.address().port}/`);
    const said = await p.evaluate(async cols => {
      const src = '/apps/beginner-3x3/src/', [{ Cube, SOLVED }, { Drawing }, { matters, script, held }, { drawn }, { readPage }, { simple }] = await Promise.all(['cube', 'draw', 'guide', 'arrows', 'page', 'simple'].map(m => import(`${src}${m}.js`)));
      const rules = simple(readPage(await (await fetch('/guides/beginner-3x3/index.html')).text()).cases);
      document.body.style.cssText = 'margin:10px;display:flex;flex-wrap:wrap;background:#fff;font:600 19px system-ui'; const texts = [];
      for (const [text, name, want] of cols) {
        let seed = 5, s = null; const rnd = k => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % k; }, of = s => s.acts.find(a => a.arrows)?.arrows;
        for (let k = 0; k < 400 && !s; k++) { const c = new Cube(SOLVED).turn(Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' ')); s = script(held(c), rules, 'beginner').find(s => (name.includes(':') ? `${s.stage}:${s.turn}` === name : s.rule?.case === name) && of(s) && of(s).join().startsWith(want)); }
        if (!s) { texts.push(`${text}: NOT FOUND`); continue; }
        const list = of(s);
        const box = document.createElement('div'), c = document.createElement('canvas'), t = document.createElement('div'), m = document.createElement('div'); box.style.cssText = 'width:400px;height:460px;text-align:center'; c.style.width = '390px'; t.textContent = text; m.textContent = (s.sequence || s.turn).join(' '); m.style.color = '#777'; box.append(t, m, c); document.body.append(box);
        const d = new Drawing(c); d.matters = matters(s) || null; d.arrows = drawn(list); d.show(s.cube, s.acts.find(a => a.marks)?.marks || s.before); texts.push(`${text}: ${m.textContent} | ${JSON.stringify(list)}`);
      }
      return texts;
    }, cols);
    console.log(n + '\n  ' + said.join('\n  ')); await p.screenshot({ path: path.join(out, `arrows-${n}.png`) }); await p.close();
  }));
  await b.close(); server.close();
});
