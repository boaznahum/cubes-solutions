// Draw all the pictures of a guide's page on one image, with their file names, to look them over quickly.
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/contact-sheet.js OUTDIR [guide-folder ...]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const out = path.resolve(process.argv[2]), root = path.resolve('guides');
  const names = process.argv.slice(3).length ? process.argv.slice(3) : fs.readdirSync(root).filter(d => fs.existsSync(`${root}/${d}/index.html`));
  const browser = await chromium.launch();
  await Promise.all(names.map(async n => {
    const html = fs.readFileSync(`${root}/${n}/index.html`, 'utf8');
    const pics = [...new Set([...html.matchAll(/<img[^>]*src="(img\/[^"?]+)/g)].map(m => m[1]))];
    for (let k = 0; k * 24 < pics.length; k++) {
      const file = `${root}/${n}/.contact-${k}.html`;
      fs.writeFileSync(file, `<body style="margin:8px;font:15px sans-serif;display:grid;grid-template-columns:repeat(4,1fr);gap:8px">` +
        pics.slice(k * 24, k * 24 + 24).map(p => `<div style="border:1px solid #bbb;padding:4px"><b>${p.slice(4)}</b><br><img src="${p}" style="width:100%;max-height:330px;object-fit:contain"></div>`).join(''));
      const page = await browser.newPage({ viewport: { width: 1500, height: 900 } });
      await page.goto('file://' + file, { waitUntil: 'load' });
      await page.screenshot({ path: `${out}/${n}-${k}.png`, fullPage: true });
      await page.close();
      fs.unlinkSync(file);
    }
  }));
  await browser.close();
})();
