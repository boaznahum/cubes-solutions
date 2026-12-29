// One sheet for Boaz (#214): the photo logo beside the B in plain colours, in an app, on a guide page, on a black-and-white cheat sheet, on a thumbnail. Nothing is changed: the logo is put into the pictures here.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/logo_compare.cjs OUT.png
const { chromium } = require('playwright'), path = require('path'), fs = require('fs'), { serve } = require('../../apps/shared/test/cubes.cjs'), root = path.join(__dirname, '../..'), out = path.resolve(process.argv[2] || 'previews/logo-app/photo-or-plain.png');
const LOGOS = { photo: 'logo-documents-256.png', plain: 'letter-colours-rounded-256.png' };
(async () => {
  const s = await serve(root), at = `http://localhost:${s.address().port}`, b = await chromium.launch(), shots = {};
  for (const [k, file] of Object.entries(LOGOS)) {
    const src = `${at}/guides/assets/logo/${file}`, shot = async (name, url, w, h, put, from = 0) => {
      const p = await b.newPage({ viewport: { width: w, height: h + from }, deviceScaleFactor: 3 }); await p.goto(at + url); await p.waitForLoadState('networkidle'); await p.evaluate(put, src); await p.evaluate(() => Promise.all([...document.images].filter(i => i.src.includes('/logo/')).map(i => i.decode())));
      shots[name + k] = `data:image/png;base64,${(await p.screenshot({ clip: { x: 0, y: from, width: w, height: h } })).toString('base64')}`; await p.close(); };
    await shot('app', '/apps/beginner-3x3/', 390, 330, src => { const i = new Image(36, 36); i.src = src; i.style.cssText = 'position:absolute;left:50%;top:50%;transform:translate(-50%,-50%)'; const l = document.querySelector('.crumb'); l.style.position = 'relative'; l.append(i); });
    const swap = src => { document.querySelector('.title .logo').src = src; };
    await shot('page', '/guides/2x2/', 390, 330, swap); await shot('sheet', '/guides/2x2/cheat-sheet-bw.html', 820, 260, swap);
    const p = await b.newPage({ viewport: { width: 1280, height: 720 } }), thumb = fs.readFileSync(path.join(root, 'tools/beginner-3x3/video/thumbnails/0-full-video.png')).toString('base64'), logo = fs.readFileSync(path.join(root, 'guides/assets/logo', file)).toString('base64');
    await p.setContent(`<body style="margin:0"><img src="data:image/png;base64,${thumb}" width="1280" height="720"><img src="data:image/png;base64,${logo}" style="position:absolute;left:578px;top:570px;width:124px">`); shots['thumb' + k] = `data:image/png;base64,${(await p.screenshot()).toString('base64')}`; await p.close();
  }
  const p = await b.newPage({ viewport: { width: 1000, height: 800 }, deviceScaleFactor: 2 }), row = (name, title) => `<h2>${title}</h2><div class="r"><img src="${shots[name + 'photo']}"><img src="${shots[name + 'plain']}"></div>`;
  await p.setContent(`<style>body{margin:0;padding:20px;background:#d9d9d6;font:400 16px sans-serif;width:960px}.r{display:grid;grid-template-columns:1fr 1fr;gap:20px}.r img{width:100%;border-radius:8px;display:block}h2{font-size:18px;margin:20px 0 8px}.r b{font-size:24px}</style><div class="r"><b>A: the photos</b><b>B: plain colours</b></div>${row('app', 'App, on a phone')}${row('page', 'Guide page, on a phone')}${row('sheet', 'Black-and-white cheat sheet')}${row('thumb', 'Video thumbnail')}`);
  await p.screenshot({ path: out, fullPage: true }); await b.close(); s.close();
})().catch(e => { console.error(e); process.exit(1); });
