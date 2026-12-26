// Reads one whole cube from six real photos (JPG or PNG) with the tap page's own code: which faces it found, and the 8 tiles.
//   NODE_PATH=$(npm root -g) node tap_page_six.js photo1.jpg ... photo6.jpg
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const files = process.argv.slice(2), b = await chromium.launch(), p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'tap-page.html'));
  const got = await p.evaluate(async urls => {
    const g = [], faces = [];
    for (const u of urls) {
      const im = new Image(); im.src = u; await im.decode();
      const w = Math.min(900, im.width), h = Math.round(im.height * w / im.width), c = document.createElement('canvas'); c.width = w; c.height = h;
      const x = c.getContext('2d'); x.drawImage(im, 0, 0, w, h);
      const d = x.getImageData(0, 0, w, h).data, f = scan.findFace(d, w, h), s = scan.grid(d, w, h, f.q), n = s.map(scan.nearest);
      g.push(s); faces.push({ sure: f.sure, corners: f.q.map(q => q.map(Math.round)).join(' '), squares: [0, 1, 2, 3, 4].map(i => n.slice(i * 5, i * 5 + 5).join('')).join(' ') });
    }
    return { faces, cube: scan.readCube(g) };
  }, files.map(f => 'data:image/' + (/png$/i.test(f) ? 'png' : 'jpeg') + ';base64,' + fs.readFileSync(f).toString('base64')));
  got.faces.forEach((f, i) => console.log(path.basename(files[i]), f.sure ? 'found' : 'NOT FOUND', f.squares, '| corners', f.corners));
  const { look, ...rest } = got.cube; console.log(JSON.stringify(rest));
  if (look) for (const f of 'FRBLUD') console.log(f, [1, 2, 3, 4, 5].map(r => [1, 2, 3, 4, 5].map(c => look[f + r + c]).join('')).join(' '));
  await b.close();
})();
