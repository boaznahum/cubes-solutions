// Opens the page with the clips (clips.html as index.html, beside the clips) on a phone size: no sideways scroll, every clip loads; makes a picture of it.
//   python3 -m http.server 8765 in the folder of the clips, then: node clips_look.cjs PICTURE.png
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto('http://localhost:8765/'); await p.waitForTimeout(800);
  console.log(await p.evaluate(() => ['sideways scroll: ' + (document.documentElement.scrollWidth - innerWidth), ...[...document.querySelectorAll('video')].map(v => v.duration + ' s ' + (v.error?.message || 'ok'))]));
  await p.screenshot({ path: process.argv[2] }); await b.close();
})();
