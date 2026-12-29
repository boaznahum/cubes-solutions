// Previews of the logo at the top of a guide's page and cheat sheets, for Boaz to choose the size (#215). Changes nothing on the pages.
//     NODE_PATH=$(npm root -g) node tools/logo/preview.cjs OUTDIR beginner-3x3 [SIZE ...]      (the size on the screen in px; default 56 40)
// For each size: OUTDIR/SIZE-phone.png (page, both sheets, 390 px wide), SIZE-computer.png (page, 1000 px), SIZE-paper.png (both sheets on A4, the top half).
// On paper: 7 mm at 56 px, smaller in proportion. Sizes under 56 px stand at the first line of the title, not at its middle.
const { chromium } = require('playwright'), path = require('path'), { execFileSync } = require('child_process'), fs = require('fs');
const [out, guide, ...sizes] = process.argv.slice(2), page = f => 'file://' + path.resolve(__dirname, '../../guides', guide, f + '.html');
const style = s => s >= 56 ? '/**/' : `.title { align-items: flex-start !important; gap: 10px !important; } main .title .logo { width: ${s}px !important; height: ${s}px !important; }
  @media print { .title { align-items: center !important; gap: 5px !important; } main .title .logo { width: ${s / 8}mm !important; height: ${s / 8}mm !important; } }`;
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const open = async (f, s, viewport, deviceScaleFactor) => { const p = await b.newPage({ viewport, deviceScaleFactor }); await p.goto(page(f)); await p.addStyleTag({ content: style(s) }); await p.waitForTimeout(300); return p; };
  const join = async (name, pictures, width) => {      // side by side, white between them
    const q = await b.newPage({ viewport: { width: pictures.length * (width + 24) + 24, height: 200 }, deviceScaleFactor: 2 });
    await q.setContent(`<body style="margin:0;background:#bbb"><div style="display:flex;gap:24px;padding:24px;width:max-content">${pictures.map(x => `<img width="${width}" src="data:image/png;base64,${x.toString('base64')}">`).join('')}</div>`);
    await q.waitForTimeout(200); await q.locator('div').screenshot({ path: path.join(out, name) });
  };
  await Promise.all((sizes.length ? sizes.map(Number) : [56, 40]).map(async s => {
    const phone = await Promise.all(['index', 'cheat-sheet', 'cheat-sheet-bw'].map(async f => (await open(f, s, { width: 390, height: 700 }, 2)).screenshot()));
    await join(`${s}-phone.png`, phone, 390);
    await join(`${s}-computer.png`, [await (await open('index', s, { width: 1000, height: 600 }, 2)).screenshot()], 1000);
    const paper = await Promise.all(['cheat-sheet', 'cheat-sheet-bw'].map(async f => {
      const pdf = path.join(out, `${s}-${f}.pdf`); await (await open(f, s, { width: 1000, height: 800 }, 1)).pdf({ path: pdf, format: 'A4', printBackground: false });
      execFileSync('pdftoppm', ['-q', '-r', '200', '-f', '1', '-l', '1', '-H', '1100', '-png', '-singlefile', pdf, pdf.slice(0, -4)]);
      const png = fs.readFileSync(pdf.slice(0, -4) + '.png'); fs.unlinkSync(pdf); fs.unlinkSync(pdf.slice(0, -4) + '.png'); return png;
    }));
    await join(`${s}-paper.png`, paper, 794);
  }));
  await b.close();
})();
