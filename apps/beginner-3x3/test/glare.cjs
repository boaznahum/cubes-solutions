// Photos with reflections on the stickers : what does each square look like, and which cube comes out?
//   NODE_PATH=$(npm root -g) node test/glare.cjs DIR [OUT.json]      DIR: 1.jpg .. 6.jpg and truth.json, one set of test/photo_sets.cjs. OUT.json: the points of each square
// It reads in the page (the photo decoder is the browser's) with the modules of this folder, then says for each square that is read wrong what was seen there.
const fs = require('fs'), path = require('path'), { open } = require('./site.cjs'), [dir, out] = process.argv.slice(2);
(async () => {
  const { seen } = JSON.parse(fs.readFileSync(path.join(dir, 'truth.json'), 'utf8')), site = await open(), p = await site.page();
  await p.evaluate(() => { const i = document.createElement('input'); i.type = 'file'; i.multiple = true; i.id = 'glare'; document.body.append(i); }); await p.setInputFiles('#glare', [1, 2, 3, 4, 5, 6].map(k => path.join(dir, k + '.jpg')));
  const r = await p.evaluate(async () => {
    const { findFace, readFace, onto } = await import('./src/photos.js'), A = await import('./src/assemble.js'), faces = [], points = [];
    for (const f of document.getElementById('glare').files) {
      const b = await createImageBitmap(f), s = Math.min(1, 900 / Math.min(b.width, b.height)), c = document.createElement('canvas'); c.width = Math.round(b.width * s); c.height = Math.round(b.height * s);
      const g = c.getContext('2d'); g.drawImage(b, 0, 0, c.width, c.height); const img = { data: g.getImageData(0, 0, c.width, c.height).data, w: c.width, h: c.height }, { q, sure } = findFace(img);
      faces.push({ ...readFace(img, q), sure });
      points.push([0, 1, 2].flatMap(r => [0, 1, 2].map(k => { const l = []; for (let i = -6; i < 7; i++) for (let j = -6; j < 7; j++) { const [x, y] = onto(q, (k + .5 + i * .06) / 3, (r + .5 + j * .06) / 3).map(Math.round), a = (y * img.w + x) * 4; l.push([...img.data.slice(a, a + 3)]); } return l; })));
    }
    const a = A.assemble(faces); return { faces, points, seen: A.seen(faces), error: a.error, cubes: (a.cubes || []).length };
  });
  await site.close();
  r.seen.forEach((s, i) => { const wrong = [...s].map((c, k) => (c === seen[i][k] ? '' : `${k + 1}: ${seen[i][k]} read as ${c}, colour ${r.faces[i].squares[k].map(Math.round)}`)).filter(Boolean); console.log(`photo ${i + 1}${r.faces[i].sure ? '' : ' (not sure)'}: ${s} ${wrong.length ? 'WRONG ' + wrong.join('; ') : 'ok'}`); });
  console.log(r.error || `${r.cubes} cube(s)`); if (out) fs.writeFileSync(out, JSON.stringify({ seen, points: r.points }));
})().catch(e => { console.error(e); process.exit(1); });
