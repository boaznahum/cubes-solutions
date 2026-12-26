// Press every player of the Skewb page to its end, at phone width: no error, no letter y for a whole-puzzle turn,
// no line of moves that breaks in the middle, and the last caption shown.
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/skewb/player-test.js
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 844 } });
  const errors = [];
  p.on('pageerror', e => errors.push(String(e)));
  await p.goto('file://' + path.resolve('guides/skewb/index.html'), { waitUntil: 'load' });
  for (const box of await p.$$('.player')) {
    const name = await box.getAttribute('data-anim');
    const n = await box.$$eval('.pl-seq span', s => s.length);
    for (let i = 0; i < n; i++) {
      await box.$eval('button[title="One move forward"]', x => x.click());
      await p.waitForTimeout(950);
    }
    const lines = await box.$$eval('.pl-seq div', d => d.map(x => ({
      text: x.textContent.trim(), rows: new Set([...x.children].map(s => s.offsetTop)).size })));
    console.log(name, lines.map(l => l.text), '|', await box.$eval('.pl-cap', x => x.textContent));
    for (const l of lines) {
      if (/\by2?\b/.test(l.text)) errors.push(name + ': a letter y');
      if (l.rows > 1) errors.push(name + ': the line breaks: ' + l.text);
    }
  }
  await b.close();
  console.log(errors.length ? errors : 'ok');
  process.exit(errors.length ? 1 : 0);
})();
