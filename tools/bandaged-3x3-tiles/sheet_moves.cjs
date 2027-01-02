// Cheat sheets of the Bicube, as printed (A4, and from an iPhone, 161 mm wide) and on a phone: is there a clear gap between the moves of two neighbouring cubes of step 1?
// Side by side without a gap they read as one sequence (1 January 2027).   NODE_PATH=$(npm root -g) node tools/bandaged-3x3-tiles/sheet_moves.cjs
const { chromium } = require('playwright'), path = require('path'), NEED = 6;
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const sheet of ['cheat-sheet', 'cheat-sheet-bw']) for (const [view, width, media] of [['print', 680, 'print'], ['iPhone print', 608, 'print'], ['phone', 390, 'screen'], ['computer', 1280, 'screen']]) {
    const p = await b.newPage({ viewport: { width, height: 900 } });
    await p.emulateMedia({ media });
    await p.goto('file://' + path.join(__dirname, '../../guides/bandaged-3x3-tiles', sheet + '.html'));
    const [least, where] = await p.evaluate(() => {
      const all = [...document.querySelectorAll('.cubes code')].flatMap(c => { const r = document.createRange(); r.selectNodeContents(c); return [...r.getClientRects()].map(q => ({ q, c })); });
      let least = Infinity, where = '';
      for (const a of all) for (const z of all) if (a.c !== z.c && z.q.left > a.q.left && a.q.top < z.q.bottom && z.q.top < a.q.bottom && z.q.left - a.q.right < least) { least = z.q.left - a.q.right; where = a.c.textContent + ' | ' + z.c.textContent; }
      return [least, where];
    });
    if (least < NEED) bad++;
    console.log(least < NEED ? 'WRONG' : 'ok   ', sheet, view, least.toFixed(1) + ' px,', where);
  }
  await b.close(); process.exit(bad ? 1 : 0);
})();
