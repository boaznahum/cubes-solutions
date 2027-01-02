// All pictures of the big cubes guide on sheets, to look at: the wide ones on one, the phone ones on another.
//
//     NODE_PATH=$(npm root -g) node tools/big-cubes/pictures_look.cjs OUTFOLDER [IMGFOLDER] [NAME ...]      NAME: only pictures whose name has this in it
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [out, dir = path.join(__dirname, '../../guides/big-cubes/img'), ...only] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(), all = fs.readdirSync(dir).filter(f => f.endsWith('.svg') && (!only.length || only.some(o => f.includes(o))));
  for (const [name, width, list] of [['wide', 900, all.filter(f => f.endsWith('-wide.svg'))], ['phone', 1500, all.filter(f => !f.endsWith('-wide.svg') && f !== 'icon.svg')]]) {
    const p = await b.newPage({ viewport: { width, height: 800 } }), file = path.join(out, name + '.html');
    fs.writeFileSync(file, `<body style="margin:8px;font:13px sans-serif;background:#fff;${name === 'phone' ? 'display:grid;grid-template-columns:repeat(6,1fr);gap:8px' : ''}">` + list.map(f => `<div style="break-inside:avoid;border-bottom:1px solid #bbb"><b>${f}</b><br><img src="file://${path.resolve(dir, f)}" style="width:${name === 'phone' ? '100%' : 'auto;max-width:880px'}"></div>`).join(''));
    await p.goto('file://' + file); await p.screenshot({ path: path.join(out, name + '.png'), fullPage: true }); fs.unlinkSync(file);
  }
  await b.close();
})();
