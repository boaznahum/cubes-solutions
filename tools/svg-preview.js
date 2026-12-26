// Render SVG pictures side by side into one PNG, to preview figure changes before publishing.
// Run: NODE_PATH=$(npm root -g) node tools/svg-preview.js out.png a.svg [b.svg ...]
// Four pictures per row (COLS=n to change), on white, on a 1000 px wide page.
const {chromium} = require('playwright');
const fs = require('fs'), os = require('os'), path = require('path');
(async () => {
  const [out, ...files] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1000, height: 400}});
  const html = `<body style="margin:8px;background:#fff;display:grid;grid-template-columns:repeat(${process.env.COLS || 4},1fr);gap:8px">` +
    files.map(f => `<img src="file://${path.resolve(f)}" style="width:100%;border:1px solid #ccc">`).join('') + '</body>';
  const tmp = path.join(os.tmpdir(), `svg-preview-${process.pid}.html`);
  fs.writeFileSync(tmp, html);
  await p.goto('file://' + tmp); await p.waitForTimeout(300);
  await p.screenshot({path: out, fullPage: true}); await b.close();
})();
