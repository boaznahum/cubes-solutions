// Reads one face of a real photo with the tap page's own code, starting from roughly placed corners (in the photo's
// pixels: top left, top right, bottom right, bottom left), and prints the 25 colours.
//   NODE_PATH=$(npm root -g) node tap_page_real.js photo.jpg 485,55 1155,150 1400,680 495,665
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const [file, ...q] = process.argv.slice(2), b = await chromium.launch(), p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'tap-page.html'));
  console.log(await p.evaluate(async ([u, q]) => {
    const im = new Image(); im.src = u; await im.decode();
    const c = document.createElement('canvas'), w = c.width = im.width, h = c.height = im.height, x = c.getContext('2d'); x.drawImage(im, 0, 0);
    const d = x.getImageData(0, 0, w, h).data, [r, s] = scan.better(d, w, h, q), g = scan.grid(d, w, h, r).map(scan.nearest);
    return [0, 1, 2, 3, 4].map(i => g.slice(i * 5, i * 5 + 5).join(' ')).join('\n') + `\nfit ${s.toFixed(2)}, corners ${r.map(p => p.map(Math.round))}; found alone: ${JSON.stringify(scan.findFace(d, w, h).sure)}`;
  }, ['data:image/jpeg;base64,' + fs.readFileSync(file).toString('base64'), q.map(t => t.split(',').map(Number))]));
  await b.close();
})();
