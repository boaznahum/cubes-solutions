// Is every move sequence of a guide's page whole on one line? And is nothing wider than the screen?
//
//     NODE_PATH=$(npm root -g) node tools/line-breaks.js beginner-3x3 [WIDTH ...]      (widths 900, 390 and 320)
//
// Also the guide's cheat sheets that have the page's own switch for it: <main class="whole-moves">. Lists every <code> that breaks over two lines (not a file name with <wbr>, not at a <br> of the page, not one that is longer than a whole line), and what sticks out on the right. Exit 1 if there is any.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const [name, ...widths] = process.argv.slice(2), dir = path.join(__dirname, '..', 'guides', name);
const pages = ['index.html', 'cheat-sheet.html', 'cheat-sheet-bw.html'].filter((f, i) => !i || fs.existsSync(path.join(dir, f)) && /<main class="[^"]*whole-moves/.test(fs.readFileSync(path.join(dir, f), 'utf8')));

(async () => {
  const browser = await chromium.launch();
  let bad = 0;
  await Promise.all(pages.flatMap(f => (widths.length ? widths.map(Number) : [900, 390, 320]).map(w => [f, w])).map(async ([file, width]) => {
    const p = await browser.newPage({ viewport: { width, height: 800 } });
    await p.goto('file://' + path.join(dir, file), { waitUntil: 'networkidle' });
    const { broken, wide, all } = await p.evaluate(() => {
      const codes = [...document.querySelectorAll('main code')].filter(c => !c.querySelector('wbr')), w = document.documentElement.clientWidth;
      const lines = c => new Set([...c.getClientRects()].map(r => Math.round(r.top))).size;
      const tooLong = c => { const box = c.closest('li, p, td, figcaption, main').getBoundingClientRect().width, old = c.style.whiteSpace; c.style.whiteSpace = 'nowrap'; const w = c.getBoundingClientRect().width; c.style.whiteSpace = old; return w > box; };
      return { all: codes.length,
        broken: codes.filter(c => lines(c) > 1 + c.querySelectorAll('br').length && !tooLong(c)).map(c => c.textContent),
        wide: [...document.querySelectorAll('main *')].filter(e => !e.closest('svg') && e.getBoundingClientRect().right > w + 0.5).map(e => e.tagName + ': ' + e.textContent.trim().slice(0, 50)) };
    });
    bad += broken.length + wide.length;
    console.log([`${file}, ${width} wide: ${broken.length} of ${all} sequences break, ${wide.length} things stick out`, ...broken.map(t => '  breaks: ' + t), ...wide.map(t => '  sticks out: ' + t)].join('\n'));
  }));
  await browser.close();
  process.exit(bad ? 1 : 0);
})();
