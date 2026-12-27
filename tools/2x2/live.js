// The live 2x2 pages (the preview, or the guide): does each page and each of its pictures load, on a phone and on a computer?
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/2x2/live.js OUTDIR [preview/2x2 | guides/2x2]
const {chromium} = require('playwright');
const [out, where = 'preview/2x2'] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(process.env.HTTPS_PROXY ? {proxy: {server: process.env.HTTPS_PROXY}} : {});
  await Promise.all(['', 'cheat-sheet.html', 'cheat-sheet-bw.html'].flatMap(page => [390, 1200].map(async width => {
    const p = await b.newPage({viewport: {width, height: 900}});
    const r = await p.goto(`https://boaznahum.github.io/cubes-solutions/${where}/${page}`, {waitUntil: 'networkidle'});
    const [n, bad] = await p.evaluate(() => [document.images.length, [...document.images].filter(i => !i.naturalWidth).map(i => i.currentSrc)]);
    console.log(r.status(), width, page || 'index.html', `${n} pictures, not loaded: ${bad.length}`, ...bad);
    await p.screenshot({path: `${out}/live-${width}-${page || 'index.html'}.png`});
  })));
  await b.close();
})();
