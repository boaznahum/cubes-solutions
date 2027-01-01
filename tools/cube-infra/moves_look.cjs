// Pictures of the list "Moves" (#257) and of the ring of a whole turn (#260) in an app.   NODE_PATH=$(npm root -g) node tools/cube-infra/moves_look.cjs APP OUTDIR [he]
const [app, out, he] = process.argv.slice(2), path = require('path'), own = require(`../../apps/${app}/test/site.cjs`);
(async () => {
  const s = await own.open('', false); require('fs').mkdirSync(out, { recursive: true });
  for (const [w, h] of [[390, 664], [320, 568], [740, 330]]) {
    const p = await s.page('', { viewport: { width: w, height: h }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 }); if (he) await p.click('#lang');
    await own.ready(p, 5); await p.waitForTimeout(1500); await p.screenshot({ path: path.join(out, `${app}-step-${w}.png`) });
    await p.click('#movesBtn'); await p.waitForTimeout(400); await p.screenshot({ path: path.join(out, `${app}-moves-${w}.png`) }); console.log(w, p.errors.filter(e => !/voice/.test(e)).join() || 'no errors'); await p.context().close();
  }
  await s.close();
})().catch(e => { console.error(e.message); process.exit(1); });
