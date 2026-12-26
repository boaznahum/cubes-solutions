// Screenshot one part of a page at phone width (390), from one heading to another, for "Now" and "Suggested" pictures.
// Run from the repository root:
//   NODE_PATH=$(npm root -g) node tools/skewb/part-shot.js OUT.png FROM_ID TO_ID [guides/skewb/index.html]
// The page can be the live one too: give its https address.
// The part starts at #FROM_ID and ends just above #TO_ID. Prints the page's overflow, if anything is wider than the phone.
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const [out, from, to, file = 'guides/skewb/index.html'] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
  await p.goto(/^https:/.test(file) ? file : 'file://' + path.resolve(file), { waitUntil: 'load' });
  const r = await p.evaluate(([a, z]) => {
    const top = id => document.getElementById(id).getBoundingClientRect().top + scrollY;
    const wide = [...document.querySelectorAll('main *')].filter(e => e.scrollWidth > e.clientWidth + 1 && e.clientWidth && getComputedStyle(e).display !== 'inline').map(e => e.tagName + ' ' + e.textContent.trim().slice(0, 30));
    return { y: top(a), h: top(z) - top(a), wide };
  }, [from, to]);
  await p.screenshot({ path: out, fullPage: true, clip: { x: 0, y: r.y, width: 390, height: r.h } });
  if (r.wide.length) console.log('wider than the phone:', r.wide);
  await b.close();
})();
