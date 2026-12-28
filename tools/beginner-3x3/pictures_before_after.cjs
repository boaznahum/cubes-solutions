// Many pictures of the 3x3 guide on one sheet: before on the left, after on the right, to look at a change or to show it to the QA.
// (before_after.cjs shows one picture, or the page.)
//
//     git archive HEAD guides/beginner-3x3/img | tar x -C SCRATCH          # the pictures before the change
//     NODE_PATH=$(npm root -g) node tools/beginner-3x3/pictures_before_after.cjs OUT.png SCRATCH/guides/beginner-3x3/img WIDTH NAME ...
//
// WIDTH: of each picture, e.g. 560. NAME: without .svg, e.g. cross-front-1. "-" in place of the folder: only today's pictures.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const NOW = path.join(__dirname, '..', '..', 'guides', 'beginner-3x3', 'img');
const [out, before, width, ...names] = process.argv.slice(2);

(async () => {
  if (!names.length) throw new Error('see the top of this file');
  const dirs = before === '-' ? [NOW] : [before, NOW], browser = await chromium.launch();
  const p = await browser.newPage({ viewport: { width: dirs.length * (+width + 10) + 40, height: 800 }, deviceScaleFactor: 1.5 });
  const cell = (d, n) => `<td><img width="${width}" src="data:image/svg+xml;base64,${fs.readFileSync(path.join(d, n + '.svg')).toString('base64')}">`;
  await p.setContent(`<body style="margin:8px;background:#fbfaf6;font:600 18px system-ui"><table>${dirs.length > 1 ? '<tr><td>Before<td>After' : ''}`
    + names.map(n => '<tr>' + dirs.map(d => cell(d, n)).join('')).join('') + '</table>');
  await p.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
  await p.screenshot({ path: out, fullPage: true });
  await browser.close();
})();
