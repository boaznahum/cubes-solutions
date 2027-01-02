// The colours that the page reads from sets of photos, for trials without the photos (issue 134).   NODE_PATH=$(npm root -g) node test/colours_seen.cjs OUT.json DIR [DIR ..]
// DIR: six photos 1.jpg .. 6.jpg and truth.json, e.g. what test/as_phone.py makes. OUT.json: [{name, light, truth, sure, faces: [photo][square] = [red, green, blue], deep: the same where each square shines least}, ...]. In the browser, because a phone's photo has a colour profile, which test/photos.py doesn't see.
// Every set is also read in other light: LIGHTS, [red, green, blue, curve] on the pixels.   test/colours_seen.mjs reads OUT.json.
const fs = require('fs'), path = require('path'), { open } = require('./site.cjs'), [out, ...dirs] = process.argv.slice(2);
const LIGHTS = { 'as it is': [1, 1, 1, 1], warm: [1.12, 1, .78, 1], 'very warm': [1.2, .95, .6, 1], cold: [.86, 1, 1.12, 1], 'very cold': [.75, .95, 1.25, 1], dark: [.55, .55, .55, 1], 'dark and warm': [.62, .55, .43, 1], 'very dark': [.4, .4, .4, 1], bright: [1.3, 1.3, 1.3, 1], 'bright and warm': [1.4, 1.25, 1, 1], flat: [1, 1, 1, .75], steep: [1, 1, 1, 1.4], greenish: [.9, 1.08, .9, 1] };
(async () => {
  const site = await open(), all = [], jobs = dirs.filter(d => fs.existsSync(path.join(d, 'truth.json'))).flatMap(d => [0, 1, 2, 3].map(n => [d, Object.entries(LIGHTS).filter((_, i) => i % 4 === n)]));      // a quarter of the lights at a time, on four pages
  await Promise.all([0, 1, 2, 3].map(async () => { for (let j; (j = jobs.shift());) {
    const [d, lights] = j, p = await site.page(); await p.evaluate(() => { const i = document.createElement('input'); i.type = 'file'; i.multiple = true; i.id = 'seen'; document.body.append(i); }); await p.setInputFiles('#seen', [1, 2, 3, 4, 5, 6].map(k => path.join(d, k + '.jpg')));
    for (const [light, m] of lights) {
      const r = await p.evaluate(async m => {
        const { findFace, readFace } = await import('./src/photos.js'), got = [];
        for (const f of document.getElementById('seen').files) {
          const b = await createImageBitmap(f), s = Math.min(1, 900 / Math.min(b.width, b.height)), c = document.createElement('canvas'); c.width = Math.round(b.width * s); c.height = Math.round(b.height * s);
          const g = c.getContext('2d'); g.drawImage(b, 0, 0, c.width, c.height); const data = g.getImageData(0, 0, c.width, c.height).data; for (let i = 0; i < data.length; i += 4) for (let k = 0; k < 3; k++) data[i + k] = 255 * Math.min(1, data[i + k] / 255 * m[k]) ** m[3];
          const img = { data, w: c.width, h: c.height }, { q, sure, fit } = findFace(img); got.push({ sure, fit: +fit.toFixed(2), ...Object.fromEntries(Object.entries(readFace(img, q)).map(([k, l]) => [k, l.map(v => v.map(Math.round))])) });
        }
        return got;
      }, m);
      all.push({ name: path.basename(d), light, truth: JSON.parse(fs.readFileSync(path.join(d, 'truth.json'), 'utf8')), sure: r.map(x => x.sure), fit: r.map(x => x.fit), faces: r.map(x => x.squares), deep: r.map(x => x.deep) });
    }
    await p.close();
  } }));
  await site.close(); if (!all.length) throw Error('no set of photos in ' + dirs); fs.writeFileSync(out, '[' + all.map(x => JSON.stringify(x)).join(',\n') + ']\n'); console.log(`${all.length} readings; a face not found in ${all.filter(x => x.sure.includes(false)).length}: ${all.filter(x => x.sure.includes(false)).map(x => `${x.name}, ${x.light}: photo ${x.sure.map((s, i) => (s ? '' : i + 1)).filter(Boolean)}`).join('; ')}`);
})().catch(e => { console.error(e); process.exit(1); });
