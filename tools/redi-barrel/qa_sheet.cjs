// Do the cheat sheets print on one page with the site's own margins (style.css: 18 mm at the bottom, tools/cheat-sheet-fit.js
// forces 15 mm there and so lets a sheet through that is two pages on Letter)?   Run from the repository root:
//     node tools/redi-barrel/qa_sheet.cjs [GUIDE ...]        // default redi-barrel; fails when a sheet has more pages than it allows
const {chromium} = require('playwright'), fs = require('fs'), os = require('os'), path = require('path'), {execFileSync} = require('child_process');
(async () => {
  const guides = process.argv.slice(2).length ? process.argv.slice(2) : ['redi-barrel'], b = await chromium.launch(); let bad = 0;
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'sheet-'));
  for (const g of guides) {
    const dir = path.join(__dirname, '../../guides', g);
    for (const n of fs.readdirSync(dir).filter(x => /^cheat-sheet.*\.html$/.test(x))) for (const format of ['A4', 'Letter']) {
      const f = path.join(dir, n), allowed = +((fs.readFileSync(f, 'utf8').match(/<meta name="print-pages" content="(\d+)"/) || [])[1] || 1);
      const p = await b.newPage(), out = path.join(tmp, 'x.pdf'); await p.goto('file://' + f); await p.pdf({path: out, format, printBackground: true}); await p.close();
      const k = +execFileSync('pdfinfo', [out]).toString().match(/Pages:\s+(\d+)/)[1]; if (k > allowed) bad++;
      console.log(k > allowed ? 'BAD' : 'ok ', g, n, format, k, 'page(s), allowed', allowed);
    }
  }
  await b.close(); fs.rmSync(tmp, {recursive: true}); process.exit(bad ? 1 : 0);
})();
