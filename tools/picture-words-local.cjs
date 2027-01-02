// How large are the words inside the pictures (SVG) of a guide on a phone, 390 px wide, in the files here (before a push)? Nested scales are counted (the real size on the screen). Fails when a word is under MIN (#289).
//   NODE_PATH=$(npm root -g) node tools/picture-words-local.cjs bandaged-5x5 [MIN=9] [PAGE=index.html]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [guide, min = 9, file = 'index.html'] = process.argv.slice(2), dir = path.join(__dirname, '..', 'guides', guide);
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto('file://' + path.join(dir, file));
  const pics = await p.evaluate(() => [...document.querySelectorAll('img[src*=".svg"]')].map(i => { i.loading = 'eager'; return { src: i.getAttribute('src').split('?')[0], w: i.getBoundingClientRect().width }; }));
  const q = await b.newPage({ viewport: { width: 390, height: 844 } }); let bad = 0, all = 0, least = 99;
  for (const { src, w } of pics) {
    const svg = fs.readFileSync(path.join(dir, src), 'utf8').replace(/^<\?xml[^>]*>/, '');
    await q.setContent(`<body style="margin:0"><div style="width:${w}px">${svg}</div>`);
    const words = await q.evaluate(w => { const s = document.querySelector('svg'); s.style.width = w + 'px'; s.style.height = 'auto';
      return [...s.querySelectorAll('text, tspan')].filter(t => [...t.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())).map(t => { const m = t.getScreenCTM(); return [parseFloat(getComputedStyle(t).fontSize) * Math.hypot(m.a, m.b), t.textContent.trim()]; }); }, w);
    all += words.length; const small = words.filter(([f]) => f < min - 0.01); least = Math.min(least, ...words.map(x => x[0])); bad += small.length;
    if (small.length) console.log(`${src} (${Math.round(w)} wide): ${small.map(([f, t]) => `${t} ${f.toFixed(1)}`).join(' | ')}`);
  }
  console.log(`${guide}/${file}: ${all} words in ${pics.length} pictures, the least ${least.toFixed(1)} px, ${bad} under ${min}`);
  await b.close(); process.exitCode = bad ? 1 : 0;
})();
