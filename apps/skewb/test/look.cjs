// Pictures of the drawing alone, for the eye:   node test/look.cjs OUT.png      (every row: the start, in the middle of a move, arrows)
const BIG = +(process.argv[3] || 300);
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '../../..'), TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png' };
const server = http.createServer((q, a) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { a.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'text/plain' }); a.end(e ? '' : d); }); }).listen(0, async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: BIG * 4 + 30, height: BIG * 4.2 } }); p.on('pageerror', e => console.log('ERROR', e.message)); p.on('console', m => m.type() === 'error' && console.log(m.text()));
  await p.goto(`http://localhost:${server.address().port}/apps/skewb/package.json`);
  await p.evaluate(async BIG => {
    document.body.innerHTML = ''; document.body.style.cssText = `margin:0;background:#fff;display:grid;grid-template-columns:repeat(4,${BIG}px);gap:6px`;
    const { Drawing } = await import('/apps/skewb/src/draw.js'), { Cube, SOLVED, spec } = await import('/apps/skewb/src/cube.js'), { drawn } = await import('/apps/skewb/src/arrows.js');
    const s = new Cube(SOLVED), m = s.copy().turn("R L y R' side L' R y L"), add = (c, marks, turning, arrows) => { const e = document.createElement('canvas'); e.style.width = BIG + 'px'; document.body.append(e); const d = new Drawing(e); if (arrows) d.arrows = drawn(arrows); d.show(c, marks, turning); return d; };
    add(s, []); add(m, [{ at: 'DRF', colour: 'orange' }, { at: 'B', colour: 'cyan' }]); add(m, [{ at: 'URF', colour: 'orange' }], { move: spec('R'), f: .4 }); add(m, [], { move: spec('L'), f: .5 });
    for (const x of ['R', "R'", 'L', "L'"]) add(s, [], null, [['turn', x]]);
    for (const x of ['y', "y'", 'y2', 'side']) add(s, [], null, [['hands', x]]);
    add(s, [], null, [['centre', 'B', 'U'], ['centre', 'U', 'F']]); const d = add(m, [{ at: 'DLB', colour: 'orange' }, { at: 'DRF', colour: 'cyan' }]); d.matters = n => n.includes('W'); d.show(...d.last);
    const e = document.createElement('canvas'); e.style.width = '200px'; document.body.append(e); new Drawing(e, true).show(m);
  }, BIG);
  await p.screenshot({ path: process.argv[2] }); await b.close(); server.close();
});
