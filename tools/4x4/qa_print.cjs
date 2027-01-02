// The QA's real print of cheat sheets, on A4 and on Letter, with the margins that the page itself sets (style.css: 18 mm at the bottom,
// for the line with the address). tools/cheat-sheet-fit.js puts 15 mm there, so a sheet can pass it and still print on two pages.
// Run:  node tools/4x4/qa_print.cjs OUT_FOLDER [ROOT] [GUIDE ...]      (without GUIDE: 4x4; "all": every guide; some seconds)
// It writes GUIDE-SHEET-FORMAT.pdf (then: pdftoppm -r 110 -png FILE.pdf NAME) and stops with 1 when one has more than one page.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const [out, where, ...names] = process.argv.slice(2), root = path.resolve(where || path.join(__dirname, '../..')), G = path.join(root, 'guides');
const guides = names[0] === 'all' ? fs.readdirSync(G).filter(d => fs.existsSync(path.join(G, d, 'cheat-sheet.html'))) : names.length ? names : ['4x4'];
(async () => {
  const b = await chromium.launch(); let bad = 0;
  await Promise.all(guides.map(async d => {
    for (const s of fs.readdirSync(path.join(G, d)).filter(n => /^cheat-sheet.*\.html$/.test(n))) for (const format of ['A4', 'Letter']) {
      const p = await b.newPage(), file = path.join(out, `${d}-${s.replace('.html', '')}-${format}.pdf`);
      await p.goto('file://' + path.join(G, d, s)); await p.pdf({ path: file, format, printBackground: true });
      const allowed = +((fs.readFileSync(path.join(G, d, s), 'utf8').match(/name="print-pages" content="(\d+)"/) || [])[1] || 1);
      const pages = (fs.readFileSync(file, 'latin1').match(/\/Type\s*\/Page[^s]/g) || []).length; await p.close();
      if (pages > allowed) bad++;
      if (pages > allowed || guides.length < 4) console.log(d, s, format, pages, pages > allowed ? `PAGES, allowed ${allowed}` : 'page');
    }
  }));
  await b.close(); console.log(bad ? bad + ' prints too long' : 'all right'); process.exit(bad ? 1 : 0);
})();
