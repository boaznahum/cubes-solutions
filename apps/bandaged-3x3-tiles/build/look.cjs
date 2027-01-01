// Screenshots of chosen pages, to look at beside the guide's pictures.
//   NODE_PATH=$(npm root -g) node build/look.cjs OUTFOLDER
// Each job: [width, height, which ready cube, pages (page * 100 + turns made), name, way: b beginner, a advanced]
const { open } = require('../test/site.cjs'), fs = require('fs'), path = require('path');
(async () => {
  const out = process.argv[2]; if (!out) throw Error('which folder?'); fs.mkdirSync(out, { recursive: true });
  const app = await open(), bank = JSON.parse(fs.readFileSync(path.join(__dirname, '../cubes.json'))), c = f => bank.find(f).colours;
  const jobs = [[390, 664, c(b => b.from === 'DFR'), [0, 2, 300, 302, 400, 407, 502, 800, 900], 'g', 'b'], [320, 568, c(b => b.kind === 'orange'), [0, 100, 200, 300, 301], 's', 'b'],
    [390, 664, c(b => b.kind === 'long'), [100, 200, 300, 400], 'l', 'b'], [390, 664, c(b => b.from === 'DFR'), [100, 200, 204, 300], 'a', 'a']];
  await Promise.all(jobs.map(async ([w, h, col, ats, n, way]) => {
    const p = await app.page(w, h);
    for (const a of ats) {
      await p.evaluate(([c, a, y]) => { location.hash = `cube=${c}.${a}.${y}`; location.reload(); }, [col, a, way]);
      await p.waitForTimeout(400); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(500);
      await p.screenshot({ path: path.join(out, `${n}${String(a).padStart(3, '0')}.png`) });
    }
  }));
  await app.close();
})();
