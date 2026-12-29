// Where is the version number (#128)?   NODE_PATH=$(npm root -g) node test/version_look.cjs OUTDIR [three] [NUMBER]     The first line on four screens and four widths, both languages, also with a longer NUMBER:
// pictures of the first screen and the guiding (OUTDIR/WIDTH-LANGUAGE-SCREEN.png; "three": as sharp as an iPhone), and the free room between its texts, in px. Exit 1: two texts touch, or one is outside the screen.
const { open, ready } = require('./site.cjs'), { devices } = require('playwright'), fs = require('fs'), path = require('path'), [folder, sharp, number] = process.argv.slice(2), three = sharp === 'three';
(async () => {
  fs.mkdirSync(folder, { recursive: true }); const { page, close } = await open(); let bad = 0;
  for (const [width, height] of [[390, 664], [375, 667], [360, 640], [320, 568]]) for (const he of [0, 1]) {
    const p = await page('', { ...devices['iPhone 13'], viewport: { width, height }, deviceScaleFactor: three ? 3 : 1 }); if (he) { await p.click('#lang'); await p.waitForTimeout(400); } if (number) await p.evaluate(x => { document.getElementById('version').textContent = x; }, number);
    const look = async (name, picture) => { if (picture) await p.screenshot({ path: path.join(folder, `${width}-${he ? 'he' : 'en'}-${name}.png`) });
      const line = await p.evaluate(width => { const r = document.createRange(), all = []; for (const x of document.querySelectorAll('.crumb a, .crumb button, #version')) { r.selectNodeContents(x); const q = r.getBoundingClientRect(); if (q.width) all.push([x.id || 'guide', Math.round(q.left), Math.round(q.right), Math.round(q.top)]); } return all.sort((a, b) => a[1] - b[1]).map((x, i, l) => x.join(' ') + (i && x[1] - l[i - 1][2] < 2 ? ' TOO NEAR' : '') + (x[1] < 0 || x[2] > width ? ' OUTSIDE' : '')).join(' | '); }, width);      // not innerWidth: a phone zooms out when a line is too wide
      const wrong = !line.includes('version') || /TOO NEAR|OUTSIDE/.test(line); bad += wrong; console.log(wrong ? 'WRONG' : 'ok   ', width, he ? 'he' : 'en', name.padEnd(9), line); };
    await look('first', true); await p.click('#mine'); await p.waitForSelector('#library:not([hidden])'); await look('cubes'); await p.click('#mineBack'); await ready(p, 5); await p.waitForTimeout(500); await look('guiding', true);
    await p.click('#lostBtn'); await p.waitForSelector('#lost:not([hidden])'); await look('lost'); await p.close();
  }
  await close(); console.log(bad ? `WRONG: ${bad} lines` : 'all right'); process.exit(bad ? 1 : 0);
})();
