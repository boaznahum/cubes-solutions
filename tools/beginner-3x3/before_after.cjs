// Before and after, to show a change of the 3x3 guide in a chat. Two ways to use it:
//
//     NODE_PATH=$(npm root -g) node tools/beginner-3x3/before_after.cjs OUT.png BEFORE.svg AFTER.svg [WIDTH]
//         two pictures side by side, "Now" and "Suggested", each as wide as a case picture is on the page (WIDTH as below)
//     NODE_PATH=$(npm root -g) node tools/beginner-3x3/before_after.cjs OUT.png --section yellow-cross [WIDTH]
//         one step of the guide's page, from its heading to the next step's (WIDTH 900; 390 = a phone)
const { chromium } = require('playwright'), path = require('path');
const PAGE = path.join(__dirname, '..', '..', 'guides', 'beginner-3x3', 'index.html');
const [out, a, b, w] = process.argv.slice(2);

(async () => {
  if (!out || !a || !b) throw new Error('see the top of this file');
  const browser = await chromium.launch(), section = a === '--section', width = +(w || 900);
  const p = await browser.newPage({ viewport: { width, height: 900 }, deviceScaleFactor: width < 500 ? 3 : 2 });
  if (section) {
    await p.goto('file://' + PAGE, { waitUntil: 'networkidle' });
    const [y, end] = await p.evaluate(id => {
      const all = [...document.querySelectorAll('h2')], k = all.findIndex(h => h.id === id), top = h => h.getBoundingClientRect().top + scrollY;
      if (k < 0) throw new Error('no such step: ' + id);
      return [top(all[k]), all[k + 1] ? top(all[k + 1]) : document.documentElement.scrollHeight];
    }, b);
    await p.screenshot({ path: out, fullPage: true, clip: { x: 0, y, width, height: end - y } });
  } else {
    const fs = require("fs"), each = await p.goto('file://' + PAGE).then(() => p.locator('.pair img').first().evaluate(i => i.getBoundingClientRect().width));
    const img = f => `<img width="${each}" src="data:image/svg+xml;base64,${fs.readFileSync(f).toString('base64')}">`;
    await p.setViewportSize({ width: Math.ceil(2 * each) + 80, height: 900 });
    await p.setContent(`<body style="font:600 16px system-ui;background:#fbfaf6;margin:14px"><table cellpadding="8"><tr><td>Now<td>Suggested<tr><td>${img(a)}<td>${img(b)}</table>`);
    await p.screenshot({ path: out, fullPage: true, clip: { x: 0, y: 0, width: Math.ceil(2 * each) + 80, height: Math.ceil(await p.evaluate(() => document.querySelector('table').getBoundingClientRect().bottom)) + 14 } });
    console.log(`each picture ${each} wide`);
  }
  await browser.close();
})();
