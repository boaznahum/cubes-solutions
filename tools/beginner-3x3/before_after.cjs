// Before and after, to show a change of the 3x3 guide in a chat. Three ways to use it:
//
//     NODE_PATH=$(npm root -g) node tools/beginner-3x3/before_after.cjs OUT.png BEFORE.svg AFTER.svg [WIDTH]
//         two pictures side by side, "Now" and "Suggested", each as wide as a case picture is on the page (WIDTH as below)
//     NODE_PATH=$(npm root -g) node tools/beginner-3x3/before_after.cjs OUT.png --section yellow-cross [WIDTH]
//         one step of the guide's page, from its heading to the next step's (WIDTH 900; 390 = a phone)
//     NODE_PATH=$(npm root -g) node tools/beginner-3x3/before_after.cjs OUT.png --pages OTHER.html [WIDTH]
//         the starts of the steps in STARTS, OTHER.html (the page of another checkout, e.g. main) left, this one right
const { chromium } = require('playwright'), path = require('path');
const PAGE = path.join(__dirname, '..', '..', 'guides', 'beginner-3x3', 'index.html');
const STARTS = [['corners', 'White stays on top.'], ['middle', 'Turn the cube over'], ['yellow-cross-4b-the-cross-s', 'Last, if the left and front']];   // heading, the paragraph it goes to
const [out, a, b, w] = process.argv.slice(2);

(async () => {
  if (!out || !a || !b) throw new Error('see the top of this file');
  const browser = await chromium.launch(), section = a === '--section', width = +(w || 900);
  const p = await browser.newPage({ viewport: { width, height: 900 }, deviceScaleFactor: width < 500 ? 3 : 2 });
  if (a === '--pages') {
    const rows = STARTS.map(() => []), side = width < 500 ? 10 : 45;
    for (const page of [path.resolve(b), PAGE]) {
      await p.setViewportSize({ width, height: 900 });
      await p.goto('file://' + page, { waitUntil: 'networkidle' });
      for (const [k, [id, words]] of STARTS.entries()) {
        const [y, end] = await p.evaluate(([id, words]) => {
          const h = document.getElementById(id), last = [...document.querySelectorAll('main p')].find(x => x.textContent.startsWith(words));
          return [h.getBoundingClientRect().top + scrollY, last.getBoundingClientRect().bottom + scrollY + 12];
        }, [id, words]);
        rows[k].push((await p.screenshot({ fullPage: true, clip: { x: side, y, width: width - 2 * side, height: end - y } })).toString('base64'));
      }
    }
    const each = width - 2 * side, all = 2 * each + 60;
    await p.setViewportSize({ width: all, height: 900 });
    await p.setContent(`<style>body{margin:0;background:#fbfaf6}table{border-collapse:collapse;width:${all}px}td,th{vertical-align:top;padding:12px 14px;border-bottom:3px solid #888}
      td+td,th+th{border-left:3px solid #888}th{font:700 ${width < 500 ? 24 : 34}px system-ui;text-align:left}img{display:block;width:${each}px}</style>
      <table><tr><th>Now<th>Suggested${rows.map(r => '<tr>' + r.map(i => `<td><img src="data:image/png;base64,${i}">`).join('')).join('')}</table>`);
    await p.locator('table').screenshot({ path: out });
  } else if (section) {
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
