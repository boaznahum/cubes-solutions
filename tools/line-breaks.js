// Is every move sequence of a guide's page whole on one line? And is nothing wider than the screen?
//
//     NODE_PATH=$(npm root -g) node tools/line-breaks.js beginner-3x3 [WIDTH ...]      (widths 900, 390 and 320)
//
// The page's own switch for it: <main class="whole-moves">. Lists every <code> that breaks over two lines (not a file name with <wbr>), and what sticks out on the right. Exit 1 if there is any.
const { chromium } = require('playwright'), path = require('path');
const [name, ...widths] = process.argv.slice(2);

(async () => {
  const browser = await chromium.launch();
  let bad = 0;
  await Promise.all((widths.length ? widths.map(Number) : [900, 390, 320]).map(async width => {
    const p = await browser.newPage({ viewport: { width, height: 800 } });
    await p.goto('file://' + path.join(__dirname, '..', 'guides', name, 'index.html'), { waitUntil: 'networkidle' });
    const { broken, wide, all } = await p.evaluate(() => {
      const codes = [...document.querySelectorAll('main code')].filter(c => !c.querySelector('wbr')), w = document.documentElement.clientWidth;
      return { all: codes.length,
        broken: codes.filter(c => new Set([...c.getClientRects()].map(r => Math.round(r.top))).size > 1).map(c => c.textContent),
        wide: [...document.querySelectorAll('main *')].filter(e => !e.closest('svg') && e.getBoundingClientRect().right > w + 0.5).map(e => e.tagName + ': ' + e.textContent.trim().slice(0, 50)) };
    });
    bad += broken.length + wide.length;
    console.log([`${width} wide: ${broken.length} of ${all} sequences break, ${wide.length} things stick out`, ...broken.map(t => '  breaks: ' + t), ...wide.map(t => '  sticks out: ' + t)].join('\n'));
  }));
  await browser.close();
  process.exit(bad ? 1 : 0);
})();
