const { chromium } = require('playwright');
(async () => {
  const [,, url, out, scheme, width, sel] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({viewport:{width:+width,height:800}, deviceScaleFactor:1, colorScheme: scheme});
  await p.goto(url); await p.waitForTimeout(500);
  if (sel) { const el = await p.$(sel); await el.scrollIntoViewIfNeeded(); const y = await el.evaluate(e=>e.getBoundingClientRect().top+window.scrollY);
    await p.screenshot({path: out, clip:{x:0,y:y-10,width:+width,height:2600}, fullPage:true}); }
  else await p.screenshot({path: out, fullPage: true});
  await b.close();
})();
