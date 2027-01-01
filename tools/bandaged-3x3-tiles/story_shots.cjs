// Pictures of the pages of a step, each with all its sentences, to look at: node tools/bandaged-3x3-tiles/story_shots.cjs OUT  (NODE_PATH=$(npm root -g)).
const { open, ready } = require('../../apps/bandaged-3x3-tiles/test/site.cjs'), OUT = process.argv[2];
(async () => {
  const app = await open(''), list = [['ready=ygr-dfr&step=2.1', 3], ['ready=ybr-ufl&step=2.1', 8], ['ready=long&step=1', 10], ['ready=long&step=2', 24], ['ready=long&step=3', 4], ['ready=blue&step=1.2', 3]];
  await Promise.all([[390, 664, false], [320, 568, true], [320, 568, false]].map(async ([w, h, he]) => {
    for (const [link, count] of list) { const p = await app.page(w, h, { hash: '#' + link }); await p.waitForSelector('#guide:not([hidden])').catch(() => {}); if (!await p.isVisible('#guide')) { console.log('no cube', link); await p.context().close(); continue; } if (he) await p.click('#lang2'); let was = '';
      for (let k = 0; k < count; k++) { await p.evaluate(async () => { const { PACE } = await import(new URL('src/pace.js', location.href.split(/[?#]/)[0]).href); Object.assign(PACE, { sentence: 150, letter: 0, shortest: 150, longest: 150, autoLook: 100 }); }); await p.waitForTimeout(700); const s = await p.evaluate(() => { return { title: document.getElementById('title').textContent }; }); if (s.title !== was) { console.log(`${w} ${he ? 'he' : 'en'} ${s.title}`); await p.screenshot({ path: `${OUT}/${w}${he ? 'he' : 'en'}-${link.replace(/\W/g, '_')}-${k}.png` }); } was = s.title; await p.click('#next'); } await p.context().close(); }
  })); await app.close();
})().catch(e => { console.error(e); process.exit(1); });
