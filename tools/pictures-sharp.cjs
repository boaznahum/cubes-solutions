// Is every picture of a guide sharp ("Sharp on a phone", how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md, section 4)? Measured on the page as it is shown:
// the points of the pixel file for each point of its width, 3 on a phone (390 wide) and 2 on a computer (1280 x 800), also for the
// pixel pictures inside an SVG; and no picture taller than the screen of a computer.
//
//     NODE_PATH=$(npm root -g) node tools/pictures-sharp.cjs beginner-3x3 [other-guide ...]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const VIEWS = [['phone', 390, 844, 3], ['computer', 1280, 800, 2]], root = path.join(__dirname, '..', 'guides');

(async () => {
  const browser = await chromium.launch();
  let wrong = 0;
  for (const guide of process.argv.slice(2)) for (const file of fs.readdirSync(path.join(root, guide)).filter(f => f.endsWith('.html')))
    for (const [view, width, height, need] of VIEWS) {
      const page = await browser.newPage({ viewport: { width, height } });
      await page.goto('file://' + path.join(root, guide, file));
      const found = await page.evaluate(async () => {
        const size = src => new Promise(ok => { const i = new Image(); i.onload = () => ok(i.naturalWidth); i.onerror = () => ok(0); i.src = src; });
        const out = [];
        for (const img of document.images) {
          img.loading = 'eager';
          await img.decode().catch(() => {});
          const box = img.getBoundingClientRect(), file = decodeURIComponent(new URL(img.currentSrc).pathname), name = file.split('/').pop();
          if (box.width) out.push({ file, name, shown: box.width, high: box.height, own: name.endsWith('.svg') ? 0 : img.naturalWidth });
        }
        return out;
      });
      const bad = [];
      let least = Infinity, count = 0;
      for (const { file: picture, name, shown, high, own } of found) {
        const parts = [];
        if (own) parts.push(own / shown);
        else if (name.endsWith('.svg')) {
          const svg = fs.readFileSync(picture, 'utf8'), box = +svg.match(/viewBox="[-\d.]+ [-\d.]+ ([\d.]+)/)[1];
          for (const m of svg.matchAll(/<image[^>]*?width="([\d.]+)"[^>]*?href="(data:image[^"]+)"/g))
            parts.push(await page.evaluate(src => new Promise(ok => { const i = new Image(); i.onload = () => ok(i.naturalWidth); i.src = src; }), m[2]) / (m[1] * shown / box));
        }
        count += parts.length;
        const min = Math.min(...parts);
        least = Math.min(least, min);
        if (min < need - 0.02) bad.push(`${name} ${min.toFixed(2)}`);
        if (view === 'computer' && high > height) bad.push(`${name} is ${Math.round(high)} high`);
      }
      wrong += bad.length;
      console.log(`${guide}/${file}, ${view}: ${count} pixel pictures${count ? `, the least ${least.toFixed(2)} (needs ${need})` : ""}${bad.length ? '; TOO LITTLE: ' + bad.join(', ') : ''}`);
      await page.close();
    }
  await browser.close();
  process.exitCode = wrong ? 1 : 0;
})();
