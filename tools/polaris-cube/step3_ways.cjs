// Pictures for Boaz to choose from: which corner gets the leaves in Step 3 (F), which one has them (T), and which one the turn goes round. The leaf's way is read from the moves, not written here. Not for a page.
//   NODE_PATH=$(npm root -g) node tools/polaris-cube/step3_ways.cjs OUTDIR      -> A.png B.png C.png; C is the best seen of all: step3_seen.cjs
const { open } = require('../../apps/polaris-cube/test/site.cjs'), path = require('path');
const WAYS = { A: { F: 'DLF', T: 'ULB', round: 'DLB', moves: ['DLB', "dlf'", "DLB'"], leaf: 'ULB:L' }, B: { F: 'ULF', T: 'URB', round: 'ULB', moves: ['ULB', "ulf'", "ULB'"], leaf: 'URB:U' }, C: { F: 'DLF', T: 'URF', round: 'DRF', moves: ["DRF'", 'dlf', 'DRF'], leaf: 'URF:F' } };
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 2, hasTouch: true }, { at: '#ready=p02&step=3' }); p.setDefaultTimeout(50000); await p.waitForFunction(() => app.steps.length); await p.waitForTimeout(1500);
  for (const [name, w] of Object.entries(WAYS)) {
    const to = await p.evaluate(async w => {
      const root = location.href.split(/[?#]/)[0] + 'src/', [{ step, solved }, { leafPlace }, { arrows }, { camera }, { VIEW }] = await Promise.all(['cube', 'see', 'arrows', 'render', 'draw'].map(f => import(`${root}${f}.js`))), kind = m => (m[0] === m[0].toUpperCase() ? 'turn' : 'twist');
      const cube = step(solved(), { kind: 'all', what: 60 }).next, leaf = Object.keys(cube.pose).find(q => q.startsWith('leaf') && leafPlace(cube, q) === w.leaf), end = w.moves.reduce((c, what) => step(c, { kind: kind(what), what }).next, cube), to = leafPlace(end, leaf), there = Object.keys(cube.pose).find(q => q.startsWith('leaf') && leafPlace(cube, q) === to), d = app.drawing, own = [w.F, w.T];
      document.getElementById('pause')?.click(); for (const k of ['text', 'say', 'subtitle', 'rolled']) { const e = document.getElementById(k); if (e) e.style.visibility = 'hidden'; } for (const id of ['pace', 'movesBtn', 'lostBtn', 'map']) { const e = document.getElementById(id); if (e) e.style.visibility = 'hidden'; }
      d.fine = 1; d.matters = null; d.leaves = true; d.faces = ['R', 'B', 'D']; d.stays = q => !(q.startsWith('leaf') && own.includes(leafPlace(cube, q).slice(0, 3)) || own.some(c => q === `corner:${c}`));
      d.arrows = [...d.flown([[leaf, there]], cube), ...arrows({ kind: 'turn', what: w.round }, camera(VIEW.yaw, VIEW.pitch).slice(6)).map(pts => ({ pts, axis: pts.axis, far: pts.far }))]; d.show(cube, [{ piece: leaf, colour: 'orange' }, { place: to, colour: 'cyan' }, { place: w.F, label: 'F' }, { place: w.T, label: 'T' }]); return to;
    }, w);
    console.log(name, `${w.leaf} -> ${to}`, to.startsWith(w.F) ? 'ok' : 'WRONG'); const b = await p.locator('#cube').boundingBox(); await p.screenshot({ path: path.join(process.argv[2], `${name}.png`), clip: { x: 0, y: b.y - 4, width: 390, height: b.height + 8 } });
  }
  if (p.errors.length) console.log(p.errors.join('; ')); await site.close();
})().catch(e => { console.error(e.message); process.exit(1); });
