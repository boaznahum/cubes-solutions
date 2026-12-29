// The pages of Step 1 as pictures, also in the middle of a page with its arrow (#217):   NODE_PATH=$(npm root -g) node test/step1_look.cjs OUTDIR [he] [390x664 | 320x568 | 844x390]
const { open } = require('./site.cjs'), out = process.argv[2], he = process.argv.includes('he'), [width, height] = (process.argv.find(a => /^\d+x\d+$/.test(a)) || '390x664').split('x').map(Number);
(async () => {
  const site = await open(''), p = await site.page({ viewport: { width, height }, deviceScaleFactor: 1, hasTouch: true }, { at: '' });
  if (he) await p.click('#lang'); await p.click('#choose'); await p.click('#list button:nth-child(1)');
  const n = await p.evaluate(async () => { const { arrows } = await import('./src/arrows.js'), { camera } = await import('./src/render.js'), { VIEW } = await import('./src/draw.js'); globalThis.eye = camera(VIEW.yaw, VIEW.pitch).slice(6); globalThis.arrowsOf = arrows; return app.steps.map((s, i) => [s, i]).filter(([s]) => s.stage === 'corners' && !s.simple).map(([, i]) => i); });
  for (const i of n) {      // each page as it stands before its movement
    const t = await p.evaluate(i => { const s = app.steps[i], d = app.drawing; document.getElementById('skip').blur(); d.stop(); d.simple = null; d.numbers = s.numbers || null; d.matters = q => q.startsWith('corner'); d.faces = ['L', 'D', 'B']; d.away = false; d.arrows = s.turn[0] ? arrowsOf(s.turn[0], eye).map(pts => ({ pts, axis: pts.axis, far: pts.far })) : []; d.show(s.picture || s.cube, s.before.length ? s.before : s.turn.length ? [] : s.marks); return s.title; }, i);
    await p.waitForTimeout(60); await p.locator('#cube').screenshot({ path: `${out}/${width}${he ? 'he' : ''}-${String(i).padStart(2, '0')}.png` }); console.log(i, t);
  }
  console.log('errors:', p.errors.join('; ') || 'none'); await site.close();
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
