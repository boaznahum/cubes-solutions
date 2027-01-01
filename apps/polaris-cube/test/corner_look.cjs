// What is in the free corners beside the cube, for the eye, no test: the corner "straight on", the hidden faces, the two lessons, Auto and the speed (#211). One picture for each kind of page.
//   NODE_PATH=$(npm root -g) node test/corner_look.cjs OUTDIR [he] [390x664 | 320x568 | 667x331 ...]
// It prints how many pixels of the drawing lie under the group, on every page of a whole solution: 0 is right.
const path = require('path'), fs = require('fs'), { open } = require('./site.cjs'), args = process.argv.slice(3), [width, height] = (args.find(a => /^\d+x\d+$/.test(a)) || '390x664').split('x').map(Number), out = process.argv[2];
(async () => {
  fs.mkdirSync(out, { recursive: true }); const site = await open(''), p = await site.page({ viewport: { width, height }, deviceScaleFactor: 1, hasTouch: true, isMobile: true }, { at: '' }); if (args.includes('he')) await p.click('#lang');
  await p.click('#choose'); await p.waitForSelector('#list button'); await p.click('#list button:nth-child(1)'); await p.waitForSelector('#guide:not([hidden])'); await p.waitForTimeout(500); await p.click('#pause');
  const kinds = await p.evaluate(() => { const l = new Map(); app.steps.forEach((s, i) => { const k = [s.stage, s.close ? 'close ' + s.close.place : '', (s.faces || []).join(''), (s.then || []).join('')].join('_'); if (!l.has(k)) l.set(k, i); }); return [...l]; }); let bad = 0;
  for (const [k, i] of kinds) {
    const under = await p.evaluate(async i => { const { pieceAt, matters } = await import('./src/script.js'), s = app.steps[i], d = app.drawing, over = () => { const a = document.getElementById('pace').getBoundingClientRect(), c = d.el, v = c.getBoundingClientRect(), q = c.width / v.width, e = document.createElement('canvas'); e.width = c.width; e.height = c.height; const g = e.getContext('2d'); g.drawImage(c, 0, 0); const px = g.getImageData((a.left - v.left) * q, (a.top - v.top) * q, a.width * q, a.height * q).data; let n = 0; for (let j = 3; j < px.length; j += 4) if (px[j] > 20) n++; return n; };
      document.getElementById('tips').hidden = s.stage !== 'stars'; d.stop(); d.arrows = []; d.matters = matters(s); d.leaves = s.stage === 'leaves'; d.close = s.close ? { piece: pieceAt(s.cube, s.close.place), round: !!s.close.round } : null; d.faces = s.then || s.faces || []; d.show(s.after, s.marks); return over(); }, i);
    console.log(`${under ? 'WRONG' : 'ok'}: ${width}x${height}${args.includes('he') ? ' he' : ''} page ${i} ${k}: ${under}`); if (under) bad++; await p.screenshot({ path: path.join(out, `${k.replace(/\W+/g, '-')}.png`) });
  }
  console.log(p.errors.join('\n') || 'no error'); await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
