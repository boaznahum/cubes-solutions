// Is every picture of a guide sharp? (HOW-TO-MAKE-A-GUIDE.md, section 4, "Sharp on a phone")
//   NODE_PATH=$(npm root -g) node tools/picture-points.js 2x2          a list of what is too small or too tall
//   NODE_PATH=$(npm root -g) node tools/picture-points.js 2x2 --all    every picture
// It opens the guide's pages (index, both cheat sheets) as on a phone (390 wide) and on a computer (1200 x 800),
// and divides the points of each pixel picture by the width at which it is shown: 3 on a phone, 2 on a computer.
// It looks inside SVG files too, at the pixel pictures in them. Drawn SVGs are always sharp.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const [guide, flag] = process.argv.slice(2);
if (!guide) { console.error('usage: node tools/picture-points.js GUIDE [--all]'); process.exit(2); }
const dir = path.resolve(__dirname, '../guides', guide);
const SCREENS = [['phone', 390, 844, 3], ['computer', 1200, 800, 2]];

(async () => {
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  let bad = 0, seen = 0;
  for (const [name, width, height, need] of SCREENS) {
    for (const file of ['index.html', 'cheat-sheet.html', 'cheat-sheet-bw.html'].filter(f => fs.existsSync(path.join(dir, f)))) {
      const page = await browser.newPage({ viewport: { width, height } });
      await page.goto('file://' + path.join(dir, file), { waitUntil: 'load' });
      const shown = await page.evaluate(async () => {
        const out = [];
        for (const img of document.images) {
          img.loading = 'eager';
          await img.decode().catch(() => {});
          const r = img.getBoundingClientRect();
          out.push({ src: img.currentSrc.split('?')[0], w: r.width, h: r.height, points: img.naturalWidth });
        }
        return out;
      });
      for (const p of shown) {
        if (!p.w) continue;
        let parts = [{ points: p.points, w: p.w }];
        if (p.src.endsWith('.svg')) {
          const text = fs.readFileSync(decodeURIComponent(p.src.replace('file://', '')), 'utf8');
          parts = await page.evaluate(async ({ text, w }) => {
            const svg = new DOMParser().parseFromString(text, 'image/svg+xml').documentElement;
            document.body.append(svg);
            svg.style.cssText = `position:absolute;left:0;top:0;max-width:none;height:auto;width:${w}px`;
            const res = [];
            for (const im of svg.querySelectorAll('image')) {
              const i = new Image();
              i.src = im.getAttribute('href') || im.getAttribute('xlink:href');
              await i.decode();
              res.push({ points: i.naturalWidth, w: im.getBoundingClientRect().width });
            }
            svg.remove();
            return res;
          }, { text, w: p.w });
        }
        const worst = parts.sort((a, b) => a.points / a.w - b.points / b.w)[0];
        const factor = worst ? worst.points / worst.w : null;
        const faults = [];
        if (factor !== null && factor < need - 0.005) faults.push('TOO FEW POINTS');
        if (name === 'computer' && p.h > height) faults.push('TALLER THAN THE SCREEN');
        seen++;
        bad += faults.length > 0;
        if (faults.length || flag === '--all') {
          console.log([name, file, path.basename(p.src), `shown ${Math.round(p.w)} x ${Math.round(p.h)}`,
            worst ? `pixel picture ${worst.points} points for ${Math.round(worst.w)} = ${factor.toFixed(2)}` : 'drawn', ...faults].join(' | '));
        }
      }
      await page.close();
    }
  }
  await browser.close();
  console.log(`${seen} pictures measured, ${bad} with a fault`);
  process.exit(bad ? 1 : 0);
})();
