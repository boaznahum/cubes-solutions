/* The cheat sheets' flat drawing of the four moves, colour and black-and-white side by side, in light and dark mode, to
   look at after a change of figures.py. (The figures of the guide's page: figures_look.cjs.)

   NODE_PATH=$(npm root -g) node tools/polaris-cube/moves_look.cjs OUT      writes OUT/moves-light.png and OUT/moves-dark.png */
const { chromium } = require('playwright'), path = require('path'), { pathToFileURL } = require('url');
const out = process.argv[2], page = path.join(__dirname, '../../guides/polaris-cube/cheat-sheet.html');
if (!out) { console.error('Say where to: node moves_look.cjs OUT'); process.exit(1); }
(async () => {
  const b = await chromium.launch();
  for (const colorScheme of ['light', 'dark']) {
    const p = await b.newPage({ viewport: { width: 1300, height: 680 }, colorScheme });
    await p.goto(pathToFileURL(page).href);
    await p.evaluate(async () => {
      const css = 'width:595px;max-width:none;';
      document.body.innerHTML = `<div style="display:flex"><img src="img/moves.svg" style="${css}"><img src="img/bw/moves.svg" style="${css}background:#fff"></div>`;
      await Promise.all([...document.images].map(i => i.decode()));
    });
    await p.screenshot({ path: path.join(out, `moves-${colorScheme}.png`) });
  }
  await b.close();
})();
