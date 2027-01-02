// Does every guide's cheat sheet (cheat-sheet*.html) print on ONE page (or the number a sheet allows itself with
// <meta name="print-pages" content="2">: Boaz allowed two for the 5x5 black-and-white sheet, 2026-12-19), on A4 and on Letter, with the margins
// of the site's own pages? They are read from guides/assets/style.css: 15 mm, and 18 mm at the bottom, for the line with the address (#333: this tool had 15 mm there too, and Letter paper got a page too many).
// They are forced, so a sheet with smaller margins of its own must fit too: phones and Safari print with wide ones (Boaz, 2026-12-19).
// "iPhone": an iPhone lays the page out about 161 mm wide and prints that 1.2 times bigger, so less fits than on a
// computer's A4 (measured on Boaz's print preview of the bandaged 5x5 sheet, 2026-12-25: its last row fell on page 2 and
// the steps after a forced page break were lost).
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/cheat-sheet-fit.js [guide ...]
// Needs Playwright with Chromium, and pdfinfo (poppler-utils).
const {chromium} = require('playwright');
const fs = require('fs'), os = require('os'), path = require('path');
const {execSync} = require('child_process');
(async () => {
  const G = path.join(__dirname, '..', 'guides');
  const only = process.argv.slice(2).map(a => a.replace(/^(\.\/)?guides\//, '').replace(/\/$/, '')), sheets = d => fs.existsSync(path.join(G, d)) && fs.statSync(path.join(G, d)).isDirectory() ? fs.readdirSync(path.join(G, d)).filter(n => /^cheat-sheet.*\.html$/.test(n)).sort() : [];
  const none = only.filter(d => !sheets(d).length); if (none.length) { console.log(`STOPPED, nothing measured. No guide with a cheat sheet: ${none.join(', ')}. There are: ${fs.readdirSync(G).filter(d => sheets(d).length).join(', ')}`); process.exit(2); }
  const margin = (fs.readFileSync(path.join(G, 'assets/style.css'), 'utf8').match(/@page\s*\{\s*margin:\s*([^;}]+)/) || [])[1]; if (!margin) { console.log('STOPPED: guides/assets/style.css has no @page margin'); process.exit(2); }
  const b = await chromium.launch();
  let bad = 0, phone = 0;
  for (const d of fs.readdirSync(G).sort()) {
    const dir = path.join(G, d);
    if (!fs.statSync(dir).isDirectory() || (only.length && !only.includes(d))) continue;
    for (const name of sheets(d)) {
    const f = path.join(dir, name), tag = name === 'cheat-sheet.html' ? d : `${d}/${name}`;
    const allowed = +((fs.readFileSync(f, 'utf8').match(/<meta name="print-pages" content="(\d+)"/) || [])[1] || 1);
    const res = [];
    for (const fmt of ['A4', 'Letter', 'iPhone']) {
      const p = await b.newPage();
      await p.goto('file://' + f);
      await p.addStyleTag({content: `@page { margin: ${fmt === 'iPhone' ? 0 : margin.trim()} !important; }`});
      const out = path.join(os.tmpdir(), `cheat-${tag.replace('/', '-')}-${fmt}.pdf`);
      await p.pdf({path: out, printBackground: true, ...(fmt === 'iPhone' ? {width: '161mm', height: '230mm'} : {format: fmt})});
      const n = +execSync(`pdfinfo "${out}"`).toString().match(/Pages:\s+(\d+)/)[1];
      if (n > allowed) { bad++; if (fmt === 'iPhone') phone++; }
      res.push(`${fmt}: ${n} page${n > 1 ? 's' : ''}`);
      await p.close();
    }
    console.log(tag.padEnd(52), res.join('   '), allowed > 1 ? `(allowed: ${allowed})` : '');
    }
  }
  await b.close();
  console.log(bad ? `${bad} print(s) longer than allowed: cut text first (sources box, then explanations)` : 'all fit on one page (or the pages they allow)');
  if (phone) console.log(`${phone} of them only from an iPhone? Then put <body class="cheat phone-fit"> (guides/assets/style.css)`);
  process.exit(bad ? 1 : 0);
})();
