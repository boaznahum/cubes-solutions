// Pictures of the pages that a reader of the live 2x2 app sees, from one link on, and their titles and sentences as text. For a check by eye (how-to-create-a-cube/CHECK-A-CUBE.md).
//   NODE_PATH=$(npm root -g) node tools/2x2/qa/live_pages.cjs DIR "ready=c08&step=2" [PAGES, 14] [WAIT in ms before each picture, 700; 4200: the arrows are there]
// Several links: start it once for each, side by side.
const { open, next } = require('../../../apps/2x2/test/site.cjs'), fs = require('fs');
const [dir, link, pages = 14, wait = 700] = process.argv.slice(2);
if (!link) { console.log('live_pages.cjs DIR LINK [PAGES] [WAIT]'); process.exit(2); }
(async () => {
  fs.mkdirSync(dir, { recursive: true });
  const { page, close } = await open('live'), p = await page('#' + link), name = link.replace(/\W+/g, '-');
  for (let n = 0; n < +pages; n++) {
    await p.waitForTimeout(+wait);
    await p.screenshot({ path: `${dir}/${name}-${String(n).padStart(2, '0')}.png` });
    const [title, said] = await p.evaluate(() => ['title', 'subtitle'].map(i => document.getElementById(i).textContent.trim()));
    console.log(`${n} ${title} | ${said}`);
    if (/^Solved!/.test(title)) break;
    await next(p);
  }
  console.log('errors:', p.errors.length ? p.errors : 'none'); await close();
})().catch(e => { console.error(e.message); process.exit(1); });
