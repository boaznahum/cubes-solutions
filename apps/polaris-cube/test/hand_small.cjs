// The small cube beside the side in "Enter your cube" (#188): how wide it is seen, held for each side and while it turns to it; it never touches the edge of its picture.
//   NODE_PATH=$(npm root -g) node test/hand_small.cjs [live]
const { open } = require('./site.cjs'), LEAST = [[390, 664, 55, ''], [320, 568, 45, 'he'], [320, 568, 45, ''], [844, 390, 55, '']];
(async () => {
  const site = await open(process.argv[2]); let bad = 0;
  for (const [width, height, least, he] of LEAST) {
    const p = await site.page({ viewport: { width, height }, hasTouch: true }, { at: '' }); if (he) await p.click('#lang'); await p.click('#byHand');
    // the box of what is drawn, in points of the screen, and does it touch the edge
    const box = () => p.evaluate(() => { const c = document.querySelector('#hand canvas'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data, k = c.width / c.clientWidth; let a = 1e9, b = -1, t = 1e9, u = -1; for (let y = 0; y < c.height; y++) for (let x = 0; x < c.width; x++) if (d[(y * c.width + x) * 4 + 3] > 40) { a = Math.min(a, x); b = Math.max(b, x); t = Math.min(t, y); u = Math.max(u, y); } return { w: (b - a + 1) / k, h: (u - t + 1) / k, cut: a <= 0 || t <= 0 || b >= c.width - 1 || u >= c.height - 1, el: [c.clientWidth, c.clientHeight], face: document.querySelector('.face').clientWidth, out: document.documentElement.scrollWidth > innerWidth || document.querySelector('#hand .row').getBoundingClientRect().bottom + scrollY > innerHeight + 1, low: Math.round(document.querySelector('#hand .row').getBoundingClientRect().bottom + scrollY), high: innerHeight, wide: document.documentElement.scrollWidth }; });
    const seen = []; let cut = false, out = false, last;
    for (let n = 0; n < 6; n++) { if (n) await p.click(`.sides [data-key=side${n}]`); for (let i = 0; i < 12; i++) { const s = await box(); cut ||= s.w > 0 && s.cut; await p.waitForTimeout(150); } await p.waitForTimeout(1500); last = await box(); cut ||= last.cut; out ||= last.out; seen.push(last.w); }
    const ok = Math.min(...seen) >= least && !cut && !out; if (!ok) bad++; console.log(`${ok ? 'ok   ' : 'WRONG'} ${width}x${height}${he && ' he'}: the small cube is ${Math.round(Math.min(...seen))} wide (at least ${least}), its picture ${last.el.join('x')}, the side ${last.face}${cut ? ', CUT at the edge' : ''}${out ? ', the page is too large' : ''} (buttons end at ${last.low} of ${last.high}, width ${last.wide})`);
  }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
