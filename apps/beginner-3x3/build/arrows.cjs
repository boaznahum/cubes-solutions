// Pictures of the arrows on the app's cube, for Boaz to choose from: real steps of the app, with what would be drawn before their first turn.
//   NODE_PATH=$(npm root -g) node build/arrows.cjs OUTDIR [NAME]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../../..'), [out, only] = process.argv.slice(2);
// each picture: its columns; each: [text, the case (and its data-to / data-shows / shape), arrows]. 'shape' / 'rolls': worked out from the turns
const DOT = { case: 'cross-up', yellow: 0 }, ELL = { case: 'cross-up', yellow: 2, L: true }, LINE = { case: 'cross-up', yellow: 2, L: false };
const PICTURES = {
  places: [["Corners to their places", { case: 'places' }, [['round', 'UFL', 'UBR', 'UBL']]], ['No corner in its place', { case: 'places-none' }, [['round', 'UFL', 'UBR', 'UBL']]]],
  middle: [['Down to the right', { case: 'middle-in', to: 'FR' }, [['in', 1]]], ['Down to the left', { case: 'middle-in', to: 'FL' }, [['in', -1]]]],
  stuck: [['A stuck edge pops out', { case: 'middle-out' }, [['pop']]]],
  cross: [['1. Next shape: dot', DOT, 'shape'], ['2. Roll over: dot', DOT, 'rolls'], ['1. Next shape: L', ELL, 'shape'], ['2. Roll over: L', ELL, 'rolls'], ['1. Next shape: line', LINE, 'shape'], ['2. Roll over: line', LINE, 'rolls']],
  rolls: [['Dot: next an L', DOT, 'rolls'], ['L: next a line', ELL, 'rolls'], ['Line: next the cross', LINE, 'rolls']],
  twist: [['Yellow is on the right', { case: 'twist', shows: 'R' }, [['roll', 'UFR', 'R']]], ['Yellow is in front', { case: 'twist', shows: 'F' }, [['roll', 'UFR', 'F']]]],
};
const server = http.createServer((q, r) => { const f = path.join(root, q.url.split('?')[0]); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(200, { 'content-type': 'text/html' }); return r.end('<!doctype html>'); } r.writeHead(200, { 'content-type': f.endsWith('.js') ? 'text/javascript' : 'text/html' }); r.end(fs.readFileSync(f)); });
server.listen(0, async () => {
  const b = await chromium.launch();
  await Promise.all(Object.entries(PICTURES).filter(([n]) => !only || n === only).map(async ([n, cols]) => {
    const p = await b.newPage({ viewport: { width: 400 * Math.min(2, cols.length) + 20, height: 460 * Math.ceil(cols.length / 2) + 10 }, deviceScaleFactor: 2 }); p.on('pageerror', e => console.log('ERROR', e.message)); await p.goto(`http://localhost:${server.address().port}/`);
    const said = await p.evaluate(async cols => {
      const src = '/apps/beginner-3x3/src/', [{ Cube, SOLVED }, { Drawing }, { matters, script, held }, { drawn }, { readPage }, { simple }] = await Promise.all(['cube', 'draw', 'guide', 'arrows', 'page', 'simple'].map(m => import(`${src}${m}.js`)));
      const rules = simple(readPage(await (await fetch('/guides/beginner-3x3/index.html')).text()).cases), EDGES = ['UF', 'UR', 'UB', 'UL'], up = c => EDGES.filter(at => c.see(at, 'U') === c.see('U', 'U'));
      document.body.style.cssText = 'margin:10px;display:flex;flex-wrap:wrap;background:#fff;font:600 19px system-ui'; const texts = [];
      for (const [text, want, arrows] of cols) {
        let seed = 5, s = null; const rnd = k => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor(seed / 65536) % k; };
        const fits = s => { const r = s.rule, y = up(s.cube), opposite = y.length === 2 && EDGES.indexOf(y[1]) - EDGES.indexOf(y[0]) === 2; return r && r.case === want.case && s.sequence.length > 1 && !(s.at > 0) && s.turn.length && s.cube.see('U', 'U') === 'Y' && (!want.to || r.to === want.to) && (!want.shows || (r.shows || '').split(' ')[1] === want.shows) && (want.yellow === undefined || y.length === want.yellow && (!want.yellow || opposite === !want.L)); };
        for (let k = 0; k < 400 && !s; k++) { const c = new Cube(SOLVED).turn(Array.from({ length: 30 }, () => 'UDFBRL'[rnd(6)] + ['', "'", '2'][rnd(3)]).join(' ')); s = script(held(c), rules, 'beginner').find(fits); }
        if (!s) { texts.push(`${text}: NOT FOUND`); continue; }
        const then = up(s.cube.copy().turn(s.sequence.join(' '))), now = up(s.cube), side = { UF: 'F', UR: 'R', UB: 'B', UL: 'L' }, sq = { UF: 'U32', UR: 'U23', UB: 'U12', UL: 'U21' };
        const list = arrows === 'shape' ? [['glow', 'U22', ...then.map(at => sq[at])], ['dim', ...now.filter(at => !then.includes(at)).map(at => sq[at])]] : arrows === 'rolls' ? [...then.filter(at => !now.includes(at)).map(at => ['roll', at, side[at]]), ...now.filter(at => !then.includes(at)).map(at => ['drop', at, side[at]])] : arrows;
        const box = document.createElement('div'), c = document.createElement('canvas'), t = document.createElement('div'), m = document.createElement('div'); box.style.cssText = 'width:400px;height:460px;text-align:center'; c.style.width = '390px'; t.textContent = text; m.textContent = s.sequence.join(' '); m.style.color = '#777'; box.append(t, m, c); document.body.append(box);
        const d = new Drawing(c); d.matters = matters(s) || null; d.arrows = drawn(list); d.show(s.cube, s.acts.find(a => a.marks)?.marks || s.before); texts.push(`${text}: ${s.sequence.join(' ')} | ${JSON.stringify(list)}`);
      }
      return texts;
    }, cols);
    console.log(n + '\n  ' + said.join('\n  ')); await p.screenshot({ path: path.join(out, `arrows-${n}.png`) }); await p.close();
  }));
  await b.close(); server.close();
});
