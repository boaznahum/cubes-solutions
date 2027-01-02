// The guide's pictures on one image, each as wide as on a phone (or with "wide": the -wide files as on a computer), to look them over.
// Run from the repository root:  NODE_PATH=$(npm root -g) node tools/2x2x3/sheet.cjs OUT.png [wide|phone] [dark|light] NAME ...
const {chromium} = require('playwright'), path = require('path'), fs = require('fs');
const [out, size, scheme, ...names] = process.argv.slice(2);
(async () => {
  const dir = path.resolve('guides/2x2x3/img'), w = size === 'wide' ? 680 : 358, file = `${dir}/.sheet-${process.pid}.html`;
  const has = n => size === 'wide' && fs.existsSync(`${dir}/${n}-wide.svg`) ? `${n}-wide` : n;
  fs.writeFileSync(file, `<body style="margin:8px;display:flex;flex-wrap:wrap;gap:10px;align-items:flex-start;font:12px sans-serif;background:${scheme === 'dark' ? '#16161a;color:#eee' : '#fff'}">` +
    names.map(n => `<div style="width:${w}px;border:1px solid #888">${n}<img src="${has(n)}.svg" style="width:100%;display:block"></div>`).join(''));
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: size === 'wide' ? 1420 : 1500, height: 600}, colorScheme: scheme});
  await p.goto('file://' + file);
  await p.screenshot({path: out, fullPage: true});
  await b.close();
  fs.unlinkSync(file);
})();
