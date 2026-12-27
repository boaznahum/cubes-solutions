// Do the realistic pictures show the same stickers as the drawn ones? Draws each picture of two folders in the same size and compares the
// middle of every coloured area of the drawn one: which of the seven colours is it here, and which there?
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/2x2/qa/same_colours.cjs DRAWN_IMG_DIR REALISTIC_IMG_DIR
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const [a, b] = process.argv.slice(2).map(d => path.resolve(d));
(async () => {
  const br = await chromium.launch(), p = await br.newPage();
  await p.setContent('<body></body>');
  let bad = 0, all = 0;
  for (const f of fs.readdirSync(a).filter(f => f.endsWith('.svg') && f !== 'icon.svg')) {
    const [vw, vh] = fs.readFileSync(path.join(a, f), 'utf8').match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/).slice(1).map(Number);
    const src = [a, b].map(d => 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(d, f)).toString('base64'));
    const r = await p.evaluate(async ([src, vw, vh]) => {
      const name = (r, g, b) => {
        const mx = Math.max(r, g, b), mn = Math.min(r, g, b), s = mx ? (mx - mn) / mx : 0;
        if (mx < 70) return 'black';
        if (s < 0.2) return 'pale';
        const h = 60 * (mx === r ? ((g - b) / (mx - mn) + 6) % 6 : mx === g ? (b - r) / (mx - mn) + 2 : (r - g) / (mx - mn) + 4);
        return h < 13 || h > 340 ? 'red' : h < 38 ? 'orange' : h < 70 ? 'yellow' : h < 175 ? 'green' : h < 260 ? 'blue' : '?';
      };
      const im = await Promise.all(src.map(s => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = s; })));
      const w = 2 * vw, h = 2 * vh, size = im.map(i => i.naturalWidth + 'x' + i.naturalHeight);
      const d = im.map(i => { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); x.fillStyle = '#fcfbf7'; x.fillRect(0, 0, w, h); x.drawImage(i, 0, 0, w, h); return x.getImageData(0, 0, w, h).data; });
      const at = (k, x, y) => { const i = 4 * (y * w + x); return name(d[k][i], d[k][i + 1], d[k][i + 2]); };
      const out = [], R = 6; let n = 0;
      for (let y = R; y < h - R; y += 6) for (let x = R; x < w - R; x += 6) {
        const c = at(0, x, y);
        if (['black', 'pale', '?'].includes(c)) continue;
        let flat = true;
        for (let u = -R; u <= R && flat; u += 3) for (let v = -R; v <= R; v += 3) if (at(0, x + u, y + v) !== c) { flat = false; break; }
        if (!flat) continue;
        n++; const e = at(1, x, y); if (e !== c) out.push(`${x},${y} ${c}->${e}`);
      }
      return {size, n, out};
    }, [src, vw, vh]);
    all += r.n; bad += r.out.length;
    if (r.size[0] !== r.size[1]) console.log(f, 'size', ...r.size);
    if (r.out.length) console.log(f, `${r.out.length} of ${r.n} differ:`, r.out.slice(0, 6).join('  '));
  }
  console.log(`${all} points compared, ${bad} differ`);
  await br.close();
})();
