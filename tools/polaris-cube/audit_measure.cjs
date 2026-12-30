// The auditor's measures of the Polaris guide that no other program makes, at five window sizes:
//   tall: pictures higher than the window; near: two "↑ Contents" links nearer than a third of a screen; far: more than 2.2 screens apart;
//   between: a link between a sentence that ends in a colon and its picture; then contents lines that differ from their headings,
//   headings whose section before them doesn't end with the link, double ids and links to nowhere.
// Run:  NODE_PATH=$(npm root -g) node tools/polaris-cube/audit_measure.cjs      It only prints; a person reads it.
const { chromium } = require('playwright'), path = require('path');
const PAGE = 'file://' + path.join(__dirname, '../../guides/polaris-cube/index.html');
(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[390, 844], [1280, 720], [1366, 650], [320, 568], [1920, 1080]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto(PAGE);
    await p.evaluate(async () => { const all = [...document.images]; await Promise.all(all.map(i => { i.loading = 'eager'; return i.decode().catch(() => 0); })); });
    const r = await p.evaluate(([w, h]) => {
      const out = { over: document.documentElement.scrollWidth - w, tall: [], near: [], far: [], between: [] }, cut = e => (e?.textContent || '').trim();
      [...document.querySelectorAll('main figure')].forEach((f, i) => { const im = f.querySelector('img'), r = im.getBoundingClientRect();
        if (r.height > h - 40) out.tall.push([i + 1, im.currentSrc.split('/').pop().split('?')[0], Math.round(r.height), Math.round(f.getBoundingClientRect().height)]); });
      let prev = null;
      [...document.querySelectorAll('p.back')].forEach(l => { const y = l.getBoundingClientRect().top + scrollY, pe = l.previousElementSibling, ne = l.nextElementSibling;
        if (prev !== null && y - prev < h / 3) out.near.push([Math.round(y - prev), cut(pe).slice(0, 50)]);
        if (prev !== null && y - prev > 2.2 * h) out.far.push([Math.round(y - prev), cut(pe).slice(0, 50)]);
        prev = y;
        if (pe && ne && ne.tagName === 'FIGURE' && pe.tagName !== 'FIGURE' && /:\s*$/.test(cut(pe))) out.between.push(cut(pe).slice(-60)); });
      return out; }, [w, h]);
    console.log(w + 'x' + h, JSON.stringify(r));
    await p.close();
  }
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await p.goto(PAGE);
  console.log('contents differ:', JSON.stringify(await p.evaluate(() => [...document.querySelectorAll('.toc a')].map(a => [a.textContent.trim(), document.querySelector(a.getAttribute('href'))?.textContent.trim() || 'MISSING']).filter(([a, h]) => a !== h))));
  console.log('section before it has no link at its end:', JSON.stringify(await p.evaluate(() => [...document.querySelectorAll('main h2, main h3')].filter(h => h.id !== 'contents-title' && h.previousElementSibling && !h.previousElementSibling.classList.contains('back') && !/^(NAV|H2)$/.test(h.previousElementSibling.tagName)).map(h => h.textContent.trim()))));
  console.log('ids:', JSON.stringify(await p.evaluate(() => { const all = [...document.querySelectorAll('[id]')].map(e => e.id); return { double: all.filter((x, i) => all.indexOf(x) !== i), nowhere: [...document.querySelectorAll('a[href^="#"]')].map(a => a.getAttribute('href')).filter(h => !document.querySelector(h)) }; })));
  await b.close();
})();
