// One sheet for Boaz to confirm (#214, #215, #216): his logo, C4, as a small circle at the top left, in the app, on a guide page, on a black-and-white sheet, in a video, on a thumbnail.
// The app and the thumbnail are the real ones of this checkout; on the guide page and the sheet the logo's file is changed here only; the video frame is of the 3x3 video session (preview, commit 6f7c2a24).
//   python3 tools/logo_on_test.py DIR; NODE_PATH=$(npm root -g) node tools/cube-infra/logo_sheet.cjs DIR [OUT.png]
const { chromium } = require('playwright'), path = require('path'), fs = require('fs'), { execFileSync } = require('child_process'), { serve } = require('../../apps/shared/test/cubes.cjs'), root = path.join(__dirname, '../..');
const thumbs = process.argv[2], out = path.resolve(process.argv[3] || path.join(root, 'previews/logo-app/logo-c4.png')), png = b => `data:image/png;base64,${b.toString('base64')}`, file = f => png(fs.readFileSync(f)), logo = n => path.join(root, 'guides/assets/logo', n);
(async () => {
  const s = await serve(root), at = `http://localhost:${s.address().port}`, b = await chromium.launch();
  const shot = async (url, w, h, name, he) => {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 3 }); await p.goto(at + url); await p.waitForLoadState('networkidle'); if (he) { await p.click('#lang'); await p.waitForTimeout(400); }
    if (name) await p.evaluate(async src => { const i = document.querySelector('img.logo'); i.style.filter = 'none'; i.src = src; await i.decode(); }, `${at}/guides/assets/logo/${name}`);
    const i = await p.evaluate(() => { const i = document.querySelector('#logo, img.logo'); return `${i.src.split('/').pop()} ${i.getBoundingClientRect().width}`; }); console.log(url, i); const r = png(await p.screenshot()); await p.close(); return r; };
  const app = await shot('/apps/beginner-3x3/', 390, 210), he = await shot('/apps/beginner-3x3/', 390, 210, null, true), page = await shot('/guides/2x2/', 390, 270, 'logo-round-96.png'), sheet = await shot('/guides/2x2/cheat-sheet-bw.html', 820, 250, 'logo-round-gray-96.png');
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1.5 }); await p.setContent('<body style="margin:0"><canvas width="1920" height="1080" style="width:1280px;display:block"></canvas>');
  await p.evaluate(async ([pic, l]) => { const c = document.querySelector('canvas').getContext('2d'), load = async s => { const i = new Image(); i.src = s; await i.decode(); return i; }, a = await load(pic), i = await load(l); c.imageSmoothingQuality = 'high'; c.scale(1.5, 1.5); c.drawImage(a, 0, 0, 1280, 720); c.drawImage(a, 150, 0, 120, 108, 0, 0, 80, 72); c.drawImage(i, 16, 14, 44, 44); },
    [png(execFileSync('git', ['-C', root, 'show', '6f7c2a24:preview/logo-video/a-video-2-cube.png'], { maxBuffer: 1e8 })), file(logo('logo-round-256.png'))]);      // the older logo of that frame goes: the wall beside it is the same
  const video = png(await p.screenshot()); await p.setViewportSize({ width: 1000, height: 800 });
  const card = (t, src, w = '100%') => `<div><h2>${t}</h2><img style="width:${w}" src="${src}"></div>`, th = n => file(path.join(thumbs, n));
  await p.setContent(`<style>body{margin:0;padding:24px;background:#d9d9d6;font:400 16px sans-serif;width:952px}.r{display:grid;grid-template-columns:1fr 1fr;gap:20px}.r img{border-radius:8px;display:block}h2{font-size:19px;margin:20px 0 8px}.top{display:flex;gap:24px;align-items:center;font-size:26px;font-weight:700}</style>
    <div class="top"><img width="170" src="${file(logo('logo-round.png'))}"><div>Your logo, C4<br><span style="font-size:18px;font-weight:400">Below: small, at the top left, in its real size</span></div></div>
    <div class="r">${card('1. App', app)}${card('App, Hebrew', he)}${card('2. Guide page, phone', page)}${card('3. Video', video)}${card('4. Thumbnail', th('beginner-3x3-2.png'))}${card('Thumbnail, Hebrew', th('beginner-3x3-2-he.png'))}</div>${card('5. Black-and-white sheet', sheet)}`);
  await p.evaluate(() => Promise.all([...document.images].map(i => i.decode()))); await p.setViewportSize({ width: 1000, height: await p.evaluate(() => document.body.scrollHeight) }); await p.screenshot({ path: out }); await b.close(); s.close();
})().catch(e => { console.error(e); process.exit(1); });
