// Pictures of the app with the hidden faces in other places: a trial, for Boaz to choose (#217). The places come from tools/polaris-cube/shadow_places.py.
//   NODE_PATH=$(npm root -g) node test/shadow_try.cjs OUT_PREFIX LINK [390x664] [name ...]
const { open } = require('./site.cjs'), [out, link, size = '390x664', ...names] = process.argv.slice(2), [w, h] = size.split('x').map(Number);
// a face: [direction on the screen in degrees, how far, size, its name: x, y from its middle, align]
const TRY = {
  today: null,
  near: { R: [9.9, 1.9, 1, .34, 1.3, 'center'], B: [141.2, 3.0, 1, -.3, -1.24, 'center'], D: [-90, 1.88, 1, .95, -.45, 'center'] },
  behind: { R: [9.9, 1.9, 1, .34, 1.3, 'center'], B: [115, 2.46, 1, -1.05, .5, 'right'], D: [-90, 1.88, 1, .95, -.45, 'center'] },
  smaller: { R: [12, 1.9, 1, .34, 1.3, 'center'], B: [126, 2.42, .8, -.35, -1.04, 'center'], D: [-90, 1.88, 1, .95, -.45, 'center'] },
};
(async () => {
  const site = await open('');
  for (const name of names.length ? names : Object.keys(TRY)) {
    const p = await site.page({ viewport: { width: w, height: h }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }, { at: '' });
    const s = await p.evaluate(async t => {
      if (!t) return 'as it is';
      const { PLACE, NAME } = await import(new URL('src/flat.js', location.href.split(/[?#]/)[0]).href), { camera } = await import(new URL('src/render.js', location.href.split(/[?#]/)[0]).href), { Drawing, VIEW } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), cam = camera(VIEW.yaw, VIEW.pitch), P = Drawing.prototype, { size } = P;
      const mid = {}; for (const [f, [g, d, k, x, y, a]] of Object.entries(t)) { const u = [Math.cos(g * Math.PI / 180) * d, Math.sin(g * Math.PI / 180) * d]; mid[f] = u; PLACE[f].at = [0, 1, 2].map(i => cam[i] * u[0] + cam[3 + i] * u[1]); PLACE[f].size = k; NAME[f].splice(1, 3, x, y, a); }
      // the box of everything: the puzzle and the three faces; the largest scale that keeps clear of the buttons
      const span = { R: [1, 2], B: [0, 1], D: [0, 2] }, pts = [], half = i => [cam[i], cam[3 + i]]; for (let a = 0; a < 360; a += 10) pts.push([1.62 * Math.cos(a / 57.3), 1.62 * Math.sin(a / 57.3)]);
      for (const f in t) for (let a = -1; a <= 1; a += .25) for (let b = -1; b <= 1; b += .25) { const [i, j] = span[f].map(half), k = t[f][2]; pts.push([mid[f][0] + k * (a * i[0] + b * j[0]), mid[f][1] + k * (a * i[1] + b * j[1])]); }
      for (const [f, [, , , x, y, al]] of Object.entries(t)) { const w = .42, m = al === 'center' ? 0 : al === 'right' ? -w : w; for (const dx of [-w, 0, w]) for (const dy of [-.16, .16]) pts.push([mid[f][0] + x + m + dx, mid[f][1] + y + dy]); }      // the names too
      const lo = [0, 1].map(i => Math.min(...pts.map(q => q[i]))), hi = [0, 1].map(i => Math.max(...pts.map(q => q[i])));
      const FRONT = [1.38, -1.46]; pts.push([FRONT[0] + .4, FRONT[1]]);
      P.front = function () { const g = this.g, z = this.words * 1.1; g.save(); g.font = `700 ${z}px system-ui, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#6b6a66'; g.fillText('front', this.x + FRONT[0] * this.s, this.y - FRONT[1] * this.s); g.restore(); };      // beside the cube, below the front side
      P.size = function () { size.call(this); if (this.small) return; const e = this.el, W = e.width, H = e.height, k = W / e.clientWidth, r = e.getBoundingClientRect(), B = [...document.querySelectorAll('#pace, #movesBtn, #tips button')].filter(b => b.offsetParent).map(b => b.getBoundingClientRect()).map(q => [(q.left - r.left) * k, (q.top - r.top) * k, (q.right - r.left) * k, (q.bottom - r.top) * k]), pad = 4 * k;
        const key = [W, H, B].join(); if (this.fitKey !== key) { this.fitKey = key; let s = Math.min((W - 2 * pad) / (hi[0] - lo[0]), (H - 2 * pad) / (hi[1] - lo[1])), got = null; for (; !got && s > 10; s *= .99) for (let i = 0; i <= 12 && !got; i++) for (let j = 0; j <= 12 && !got; j++) { const x0 = pad - lo[0] * s, x1 = W - pad - hi[0] * s, y0 = pad + hi[1] * s, y1 = H - pad + lo[1] * s, x = (x0 + x1) / 2 + (x1 - x0) / 2 * (i % 2 ? -1 : 1) * Math.ceil(i / 2) / 6, y = (y0 + y1) / 2 + (y1 - y0) / 2 * (j % 2 ? -1 : 1) * Math.ceil(j / 2) / 6; if (!pts.some(([a, b]) => B.some(q => x + a * s > q[0] - pad && x + a * s < q[2] + pad && y - b * s > q[1] - pad && y - b * s < q[3] + pad))) got = { s, x, y }; } this.fit = got; }
        Object.assign(this, this.fit); };
      return 'tried';
    }, TRY[name]);
    await p.evaluate(l => { location.hash = l; }, link); await p.waitForSelector('#guide:not([hidden])', { timeout: 30000 }).catch(() => {});
    await p.evaluate(() => { Object.assign(app.PACE, { sentence: 50, longest: 80, flash: 0, wholeTurn: 50, turn: 50 }); app.drawing.again?.(); }); await p.waitForTimeout(3500);
    console.log(name, s, await p.evaluate(() => (app.drawing.s / (app.drawing.el.width / app.drawing.el.clientWidth)).toFixed(1)), p.errors.join()); await p.screenshot({ path: `${out}-${name}.png` }); await p.context().close();
  }
  await site.close(); process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
