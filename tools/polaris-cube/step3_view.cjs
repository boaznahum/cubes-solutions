// The best point of view for the new Step 3 (#227): how many pixels of each leaf that matters are seen, for many views: the three leaves at Right (URF), the place at Front (DLF:L, DLF:F, DLF:D), the corner that the half turns round (ULB) and the left star. Not for a page.
//   NODE_PATH=$(npm root -g) node tools/polaris-cube/step3_view.cjs YAWS PITCHES      e.g.  -25,-20,-15 22,30,38      Run several at once with other yaws.
const { open } = require('../../apps/polaris-cube/test/site.cjs');
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: 1 }, { at: '#learn=moves&step=corners' }); await p.waitForFunction(() => app.steps.length);
  for (const yaw of process.argv[2].split(',').map(Number)) for (const pitch of process.argv[3].split(',').map(Number)) {
    const r = await p.evaluate(async view => {
      const [{ draw }, { solved, step, nameOf, cap }, { OPEN }, { pieceAt }] = await Promise.all(['render', 'cube', 'way', 'script'].map(f => import(`./src/${f}.js`))), cube = step(solved(), OPEN).next, el = document.createElement('canvas'); el.width = el.height = 300;
      const shot = grey => { const g = el.getContext('2d'); g.clearRect(0, 0, 300, 300); draw(el, cube.pose, { ...view, scale: 80, x: 150, y: 150, grey }); return g.getImageData(0, 0, 300, 300).data; }, all = shot(() => false), out = {};
      const seen = is => { const one = shot(is); let n = 0; for (let i = 0; i < one.length; i += 4) if (Math.abs(one[i] - all[i]) + Math.abs(one[i + 1] - all[i + 1]) + Math.abs(one[i + 2] - all[i + 2]) > 30) n++; return n; };
      for (const x of ['URF:U', 'URF:F', 'URF:R', 'DLF:L', 'DLF:F', 'DLF:D', 'ULB']) out[x] = seen(q => q === pieceAt(cube, x)); out.left = seen(q => q === 'star:L'); return out;
    }, { yaw, pitch });
    console.log(`${yaw} ${pitch}`.padEnd(8), 'least', String(Math.min(r['URF:U'], r['URF:F'], r['URF:R'], r['DLF:L'])).padStart(4), JSON.stringify(r).replace(/"/g, ''));
  }
  await site.close();
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
