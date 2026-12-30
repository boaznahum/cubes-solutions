// The puzzle with a number on each of its 8 corners, to talk with Boaz about which corner is meant (30 December 2026). Not for a page.
//   NODE_PATH=$(npm root -g) node tools/polaris-cube/corner_names.cjs OUT.png
const { open } = require('../../apps/polaris-cube/test/site.cjs');
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 3, hasTouch: true }, { at: '#learn=moves&step=corners' }); await p.waitForFunction(() => app.steps.length); await p.waitForTimeout(1200);
  await p.evaluate(async () => {
    const root = location.href.split(/[?#]/)[0] + 'src/', [{ step, solved, corner }] = await Promise.all(['cube'].map(f => import(`${root}${f}.js`))), d = app.drawing, cube = step(solved(), { kind: 'all', what: 60 }).next;
    document.getElementById('pause')?.click(); for (const id of ['pace', 'movesBtn', 'map']) { const e = document.getElementById(id); if (e) e.style.visibility = 'hidden'; }
    Object.assign(d, { fine: 1, matters: null, stays: undefined, arrows: [], only: [], faces: [], page: 'names', boxes: () => [] }); d.show(cube, []); d.fit = { ...d.fit, s: d.fit.s * .84 }; d.forward = undefined; d.show(cube, []); const g = d.g, s = d.s, badge = (x, y, t, hidden) => { g.save(); g.beginPath(); g.arc(x, y, .19 * s, 0, 7); g.fillStyle = hidden ? '#e9e7e1' : '#fff'; g.fill(); g.lineWidth = .035 * s; g.strokeStyle = '#1b1b1b'; if (hidden) g.setLineDash([.07 * s, .06 * s]); g.stroke(); g.fillStyle = '#1b1b1b'; g.font = `700 ${.27 * s}px system-ui, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(t, x, y + .02 * s); g.restore(); };
    for (const [t, place, far] of [['1', 'ULF', .8], ['2', 'URF', .72], ['3', 'DLF', .72], ['4', 'DRF', .8], ['5', 'ULB', .8], ['6', 'URB', .93], ['7', 'DLB', .93]]) badge(...d.at(corner(place).map(v => v * far)), t);
    const [X, Y] = [d.x + 1.68 * s, d.y + .35 * s]; badge(X, Y, '8', true); g.save(); g.fillStyle = '#55524b'; g.font = `600 ${.17 * s}px system-ui, sans-serif`; g.textAlign = 'center'; g.fillText('hidden,', X, Y + .38 * s); g.fillText('behind 4', X, Y + .57 * s); g.restore();
  });
  const b = await p.locator('#cube').boundingBox(); await p.screenshot({ path: process.argv[2], clip: { x: 0, y: b.y - 4, width: 390, height: b.height + 8 } }); if (p.errors.length) console.log(p.errors.join('; ')); await site.close();
})().catch(e => { console.error(e.message); process.exit(1); });
