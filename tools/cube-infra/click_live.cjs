// The click of a turning layer on the live 3x3 app (#274): it is heard while the voice is on, and not while it is off. What is played is counted at the AudioContext.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/click_live.cjs
const site = require('../../apps/beginner-3x3/test/site.cjs');
(async () => {
  const app = await site.open('live'), run = async off => {
    const p = await app.page(); await p.addInitScript(() => { window.played = 0; const Real = window.AudioContext; window.AudioContext = class extends Real { createBufferSource() { const s = super.createBufferSource(), start = s.start.bind(s); s.start = (...a) => { window.played++; start(...a); }; return s; } }; });
    await p.reload(); await p.waitForFunction(() => document.getElementById('choose').onclick, null, { timeout: 30000 }); await p.waitForTimeout(800); await p.evaluate(() => { location.hash = '#ready=c05&step=2.2'; }); await p.waitForSelector('#guide:not([hidden])'); await p.click('#cube'); if (off) await p.click('#sound'); await p.evaluate(() => { window.played = 0; });
    for (let i = 0; i < 3; i++) { await p.click('#fast'); await p.waitForTimeout(5000); }      // >> plays every turn; quick taps on Next jump over them
    const n = await p.evaluate(() => played); await p.context().close(); return [n, p.errors];
  };
  const [[on, e1], [off, e2]] = await Promise.all([run(false), run(true)]), right = on > 0 && off === 0 && !e1.length && !e2.length; console.log(`${right ? 'ok' : 'WRONG'}: voice on, ${on} clicks; voice off, ${off}; errors: ${[...e1, ...e2].join() || 'none'}`); await app.close(); process.exit(right ? 0 : 1);
})().catch(e => { console.log('WRONG: ' + e.message.split('\n')[0]); process.exit(1); });
