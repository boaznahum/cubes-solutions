// See the bandaged 5x5 cheat sheet as it prints: A4, 15 mm margins (as tools/cheat-sheet-fit.js), page 1 as a PNG,
// to judge whether its pictures are big enough to read (written 2026-12-22, when the step 3 swaps got floating faces).
// Usage (from the repository root): NODE_PATH=$(npm root -g) node tools/bandaged-5x5/sheet-shot.js OUT.png [dpi] [A4|Letter] [page]
// Needs Playwright with Chromium, and pdftoppm (poppler-utils).
const { chromium } = require('playwright'); const path = require('path'); const os = require('os');
const { execSync } = require('child_process');
(async () => {
  const [out, dpi = '110', format = 'A4', pg = '1'] = process.argv.slice(2);
  const page = path.resolve(__dirname, '..', '..', 'guides', 'bandaged-5x5', 'cheat-sheet.html');
  const pdf = path.join(os.tmpdir(), 'bandaged-sheet.pdf');
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + page); await p.waitForTimeout(500);
  await p.pdf({ path: pdf, format, margin: { top: '15mm', bottom: '15mm', left: '15mm', right: '15mm' } });
  await b.close();
  execSync(`pdftoppm -png -r ${dpi} -f ${pg} -l ${pg} -singlefile ${pdf} ${path.resolve(out).replace(/\.png$/, '')}`);
})();
