// Step 3, which corner gets the leaves and which one has them, so that the reader sees both as well as possible (Boaz, 30 December 2026: "I want both target and source visible as much")? Every "turn, twist of the target, turn back", with how many pixels of the leaf, of its place and of the two corners are seen from the app's point of view (or another one). Not for a page.
//   NODE_PATH=$(npm root -g) node tools/polaris-cube/step3_seen.cjs [YAW PITCH]
const { open } = require('../../apps/polaris-cube/test/site.cjs');
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 1 }, { at: '#learn=moves&step=corners' }); await p.waitForFunction(() => app.steps.length);
  const r = await p.evaluate(async other => {
    const [{ draw }, { solved, step, CORNERS, nameOf }, { OPEN }, { leafPlace }, { GUIDE }, { pieceAt }] = await Promise.all(['render', 'cube', 'way', 'see', 'guide', 'script'].map(f => import(`./src/${f}.js`))), view = other || GUIDE.view, cube = step(solved(), OPEN).next, el = document.createElement('canvas'); el.width = el.height = 300;
    const shot = grey => { const g = el.getContext('2d'); g.clearRect(0, 0, 300, 300); draw(el, cube.pose, { ...view, scale: 80, x: 150, y: 150, grey }); return g.getImageData(0, 0, 300, 300).data; }, all = shot(() => false), names = CORNERS.map(nameOf);
    const seen = is => { const one = shot(is); let n = 0; for (let i = 0; i < one.length; i += 4) if (Math.abs(one[i] - all[i]) + Math.abs(one[i + 1] - all[i + 1]) + Math.abs(one[i + 2] - all[i + 2]) > 30) n++; return n; }, leaf = {}, corner = {}, rows = [];
    for (const c of names) { corner[c] = seen(q => q === pieceAt(cube, c) || q.startsWith('leaf') && leafPlace(cube, q).startsWith(c)); for (const f of c) leaf[`${c}:${f}`] = seen(q => q === pieceAt(cube, `${c}:${f}`)); }
    for (const x of names) for (const t of names) if ([...x].filter(f => t.includes(f)).length === 2) for (const up of ['', "'"]) for (const by of ['', "'"]) {
      const end = [[x + up, 'turn'], [t.toLowerCase() + by, 'twist'], [x + (up ? '' : "'"), 'turn']].reduce((c, [what, kind]) => step(c, { kind, what }).next, cube);
      for (const f of t) { const q = pieceAt(end, `${t}:${f}`), from = leafPlace(cube, q); if (!from.startsWith(t)) rows.push({ target: `${t}:${f}`, source: from, round: x + up, twist: t.toLowerCase() + by, leaf: leaf[from], place: leaf[`${t}:${f}`], corners: [corner[t], corner[from.slice(0, 3)]] }); }
    }
    return { leaf, corner, rows };
  }, process.argv[3] ? { yaw: +process.argv[2], pitch: +process.argv[3] } : null);
  console.log('corners', JSON.stringify(r.corner)); console.log('leaves ', JSON.stringify(r.leaf));
  for (const x of r.rows.sort((a, b) => Math.min(b.leaf, b.place) - Math.min(a.leaf, a.place)).slice(0, 14)) console.log(`${x.source} (${x.leaf}) -> ${x.target} (${x.place})   round ${x.round}, twist ${x.twist}   corners ${x.corners.join(' and ')}`);
  await site.close();
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
