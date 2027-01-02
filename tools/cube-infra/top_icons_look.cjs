// The picture for Boaz of the icons at the top (#275): the real 3x3 app in the guiding, its four links as they are and as icons. Only a look: nothing of the app is changed.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/top_icons_look.cjs OUT.png
const { chromium } = require('playwright'), site = require('../../apps/beginner-3x3/test/site.cjs'), out = process.argv[2];
const ICONS = {      // 24 x 24, lines as in menu.js
  lostBtn: ['M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0M15.8 8.2l-2.2 5.4-5.4 2.2 2.2-5.4z', "I'm lost"], again: ['M4 12a8 8 0 1 0 2.6-5.9M4 4v4.6h4.6', 'Start again'],
  out: ['M19 12H5M11 6l-6 6 6 6', 'Back'], restart: ['M4 11.5 12 4.5l8 7M6.2 10v9.5h4.3v-5h3v5h4.3V10', 'Home'],
  gear: ['M12 8.6a3.4 3.4 0 1 1 0 6.8 3.4 3.4 0 0 1 0-6.8M10.3 2.8h3.4l.5 2.6 1.9 1.1 2.5-.9 1.7 2.9-2 1.8v2.2l2 1.8-1.7 2.9-2.5-.9-1.9 1.1-.5 2.6h-3.4l-.5-2.6-1.9-1.1-2.5.9-1.7-2.9 2-1.8v-2.2l-2-1.8 1.7-2.9 2.5.9 1.9-1.1z', 'Settings'],
};
const draw = icons => {
  const tools = document.getElementById('tools'), gear = document.createElement('button'); gear.id = 'gear'; gear.className = 'link'; tools.append(gear); tools.style.cssText = 'display:inline-flex';
  for (const [id, [d]] of Object.entries(icons)) { const b = document.getElementById(id); b.style.cssText = `box-sizing:border-box;width:${innerWidth < 375 ? 42 : 48}px;min-height:48px;padding:0;display:grid;place-items:center`; b.innerHTML = `<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" ${id === 'out' && document.documentElement.dir === 'rtl' ? 'style="transform:scaleX(-1)"' : ''}><path d="${d}"/></svg>`; }
  const all = [...document.querySelectorAll('.home button, #tools button')].map(b => b.getBoundingClientRect()); return { wide: document.documentElement.scrollWidth, screen: innerWidth, from: Math.min(...all.map(r => r.left)), to: Math.max(...all.map(r => r.right)), version: document.getElementById('version').getBoundingClientRect().toJSON(), tools: tools.getBoundingClientRect().toJSON() };
};
(async () => {
  const app = await site.open();
  const shots = await Promise.all([[390, 664, 'en'], [390, 664, 'he'], [320, 568, 'en'], [320, 568, 'he'], [844, 390, 'en']].map(async ([width, height, lang]) => {
    const p = await app.page('', { viewport: { width, height }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); await site.ready(p, 1); if (lang === 'he') { await p.evaluate(() => (document.getElementById('lang2') || document.getElementById('lang')).click()); await p.waitForFunction(() => document.documentElement.lang === 'he'); } await p.waitForTimeout(600);
    const clip = { x: 0, y: 0, width, height: Math.min(height, 330) }, was = (await p.screenshot({ clip: { ...clip, height: 60 } })).toString('base64'), at = await p.evaluate(draw, ICONS); console.log(width, lang, JSON.stringify(at)); return { width, lang, was, now: (await p.screenshot({ clip })).toString('base64') };
  }));
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 900, height: 600 }, deviceScaleFactor: 2 }), img = (s, w) => `<img src="data:image/png;base64,${s}" width="${w}">`, name = s => `${s.width} pixels wide, ${s.lang === 'he' ? 'Hebrew' : 'English'}`;
  await p.setContent(`<style>body{font:16px system-ui,sans-serif;margin:20px;background:#eceff3;color:#1a1a1a}.g{display:flex;flex-wrap:wrap;gap:24px}p{margin:0 0 4px;color:#555;font-size:14px}img{display:block;border:1px solid #bbb;margin-bottom:8px}h2{font-size:18px;margin:16px 0 8px}.i{display:flex;gap:34px;background:#fff;padding:12px 18px;border-radius:10px}.i div{text-align:center}svg{color:#2266d0}</style>
  <h2 style="margin-top:0">What each icon means</h2><div class="i">${Object.values(ICONS).map(([d, en]) => `<div><svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="${d}"/></svg><br>${en}</div>`).join('')}</div>
  <div class="g">${shots.map(s => `<div><h2>${s.width === 844 ? 'Phone on its side' : name(s)}</h2><p>Today</p>${img(s.was, s.width)}<p>With icons</p>${img(s.now, s.width)}</div>`).join('')}</div>`);
  await p.screenshot({ path: out, fullPage: true }); await b.close(); process.exit(0);
})().catch(e => { console.log(e.message); process.exit(1); });
