// One section of the live 2x2 guide as a picture, on a phone and on a computer, to look at after a push.
// Also says how far the page sticks out sideways (it must be 0). From the id of its heading to the next heading:
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/2x2/live_section.cjs OUTDIR parity orient
const {chromium} = require('playwright');
const [out, from, to] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(process.env.HTTPS_PROXY ? {proxy: {server: process.env.HTTPS_PROXY}} : {});
  await Promise.all([390, 1200].map(async width => {
    const p = await b.newPage({viewport: {width, height: 900}});
    await p.goto('https://boaznahum.github.io/cubes-solutions/guides/2x2/', {waitUntil: 'networkidle'});
    const [top, end, wide] = await p.evaluate(ids => [
      ...ids.map(id => document.getElementById(id).getBoundingClientRect().top + scrollY),
      document.documentElement.scrollWidth - innerWidth], [from, to]);
    await p.screenshot({path: `${out}/${from}-${width}.png`, fullPage: true, clip: {x: 0, y: top - 10, width, height: end - top}});
    console.log(width, `${from}-${width}.png`, 'sticks out:', wide);
  }));
  await b.close();
})();
