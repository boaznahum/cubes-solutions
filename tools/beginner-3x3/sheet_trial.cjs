// A trial of the colour cheat sheet with pictures that aren't in the guide yet: does it fit on one page, and how does it look?
// Usage: NODE_PATH=$(npm root -g) node tools/beginner-3x3/sheet_trial.cjs OUTDIR [IMG_DIR]
// IMG_DIR: the new pictures (real3d_guide.py --out DIR makes DIR/img); left out: flat ones from figures.py, in seconds.
// Writes OUTDIR/print.png (Letter) and OUTDIR/phone.png, and says how many pages A4, Letter and the iPhone need.
const { chromium } = require('playwright'); const fs = require('fs'), os = require('os'), path = require('path');
const { execFileSync } = require('child_process');
(async () => {
  const [out, img] = process.argv.slice(2).map(a => path.resolve(a));
  const root = path.join(__dirname, '..', '..'), dir = fs.mkdtempSync(path.join(os.tmpdir(), 'sheet-')), guide = path.join(dir, 'guides', 'beginner-3x3');
  for (const p of ['guides/assets', 'guides/beginner-3x3', 'tools/cheat-sheet-fit.js']) fs.cpSync(path.join(root, p), path.join(dir, p), { recursive: true });
  if (img) fs.cpSync(img, path.join(guide, 'img'), { recursive: true });
  else execFileSync('python3', ['-B', 'figures.py'], { cwd: guide });
  fs.mkdirSync(out, { recursive: true });
  try { console.log(execFileSync('node', [path.join(dir, 'tools', 'cheat-sheet-fit.js'), 'beginner-3x3']).toString()); } catch (e) { console.log(e.stdout.toString()); }
  const b = await chromium.launch(), page = 'file://' + path.join(guide, 'cheat-sheet.html');
  const p = await b.newPage(); await p.goto(page);
  await p.pdf({ path: path.join(dir, 'print.pdf'), format: 'Letter', printBackground: true });
  console.log('Letter with the page\'s own margins:', execFileSync('pdfinfo', [path.join(dir, 'print.pdf')]).toString().match(/Pages:\s+(\d+)/)[1], 'page(s)');
  execFileSync('pdftoppm', ['-r', '150', '-f', '1', '-singlefile', '-png', path.join(dir, 'print.pdf'), path.join(out, 'print')]);
  const q = await b.newPage({ viewport: { width: 390, height: 800 }, deviceScaleFactor: 2 }); await q.goto(page);
  await q.screenshot({ path: path.join(out, 'phone.png'), fullPage: true });
  await b.close(); fs.rmSync(dir, { recursive: true });
})();
