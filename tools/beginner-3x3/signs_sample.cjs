// A sample of two wishes, drawn on the app's own screen and not built in it: small signs on the pieces as in the Polaris app (#266), and the button of a help lesson (#267).
// Step 5 of a ready cube, three phones side by side (PHONES). Which corner is right is worked out from the cube on the screen.
//   NODE_PATH=$(npm root -g) node tools/beginner-3x3/signs_sample.cjs OUT.png [step]
const { open } = require('../../apps/beginner-3x3/test/site.cjs'), fs = require('fs'), path = require('path'), [out, step = '5'] = process.argv.slice(2);
if (!out) { console.error('node tools/beginner-3x3/signs_sample.cjs OUT.png [step]'); process.exit(2); }
const badge = fs.readFileSync(path.join(__dirname, '../../apps/polaris-cube/src/flat.js'), 'utf8').match(/export function badge\([\s\S]*?\n}/)[0].replace('export ', ''), W = 390, H = 664;
// which pieces (null: as it is now), the size of a sign (1: a piece; the first sample had .2), the words above
const PHONES = [['all pieces', .13, 'A: all pieces, smaller'], ['last layer', .13, 'B: last layer, smaller'], ['last layer', .1, 'C: last layer, half the size']];
const signs = async ({ badge, which, size }) => {
  const at = f => import(new URL(f, location.href.split('#')[0]).href), { Drawing: { prototype: D } } = await at('src/draw.js'), { PLACES, PLACE, SPIN, square, squares } = await at('src/cube.js'), draw = new Function(`${badge}; return badge;`)(), { show } = D;
  window.signs = {};
  D.show = function (...a) {
    show.apply(this, a); const [cube, , turning] = a; if (this.small || turning) return;
    for (const p of PLACES) {
      const face = ['U', 'F', 'R'].find(f => p.includes(f)); if (!face || which === 'last layer' && face !== 'U') continue;
      const id = square(p, face), n = SPIN[id], want = squares(p).map(x => cube.colours[x[0] + '22']).sort().join(), has = squares(p).map(x => cube.colours[x]).sort().join();
      const kind = p.length < 3 || face !== 'U' ? 'safe' : want === has ? 'yes' : 'no'; window.signs[p] = kind;
      draw(this.g, this.at(PLACE[id].map((v, i) => (n[i] ? n[i] * 1.5 : v))), kind, this.s * size);
    }
  };
  const b = document.createElement('button'); b.textContent = 'Read the moves'; Object.assign(b.style, { position: 'fixed', right: '16px', top: '484px', width: '64px', minHeight: '50px', padding: '0', fontSize: '.8rem', lineHeight: '1.2', color: 'var(--accent)' }); document.body.append(b);
};
(async () => {
  const site = await open(), look = { viewport: { width: W, height: H }, deviceScaleFactor: 2, hasTouch: true, isMobile: true };
  const shot = async ([which, size]) => {
    const p = await site.page('', look); await p.evaluate(() => localStorage.setItem('beginner-3x3-sound', JSON.stringify({ time: Date.now(), on: false }))); await p.goto('about:blank'); await p.goto(site.url);
    if (which) await p.evaluate(signs, { badge, which, size });
    await p.evaluate(h => { location.hash = h; }, `ready=c06&step=${step}`); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(6000);
    if (which) console.log(which, await p.evaluate(() => JSON.stringify(window.signs)), p.errors); return (await p.screenshot()).toString('base64');
  };
  const list = await Promise.all(PHONES.map(shot)), q = await site.page('', { viewport: { width: 3 * W + 80, height: H + 70 }, deviceScaleFactor: 2 });
  await q.setContent(`<body style="margin:0;padding:10px 20px;background:#dfe3e8;display:flex;gap:20px;font:600 20px system-ui,sans-serif;color:#161614">${list.map((x, i) => `<div><p style="margin:6px 0 10px">${PHONES[i][2]}</p><img width=${W} style="border-radius:12px" src="data:image/png;base64,${x}"></div>`).join('')}`);
  await q.waitForTimeout(300); await q.screenshot({ path: out }); await site.close();
})().catch(e => { console.error(e); process.exit(1); });
