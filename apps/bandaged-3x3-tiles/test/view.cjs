// The cube as it is in the app (#258, #268, #271): how wide on each phone against the 0.16 one, on no button, and it grows and shrinks without a jump. (In a room narrower than 250 px the 0.16 one lay under the buttons: there it may be smaller.)   NODE_PATH=$(npm root -g) node test/view.cjs [live]
const { open } = require('./site.cjs'); let bad = 0; const say = (is, t) => { if (!is) bad++; console.log(`${is ? 'ok' : 'WRONG'}: ${t}`); };
(async () => {
  const app = await open(process.argv.includes('live') ? 'live' : '');
  await Promise.all([[390, 664], [320, 568], [667, 331], [568, 320]].map(async ([w, h], n) => {
    const he = n % 2 === 1, p = await app.page(w, h), name = `${w} x ${h} ${he ? 'Hebrew' : 'English'}`; if (he) await p.click('#lang');
    await p.evaluate(async () => { const { Drawing } = await import(new URL('src/draw.js', location.href.split(/[?#]/)[0]).href), { PACE } = await import(new URL('src/pace.js', location.href.split(/[?#]/)[0]).href); Object.assign(PACE, { sentence: 300, letter: 0, shortest: 300, longest: 300, autoLook: 300 }); window.sizes = []; const note = d => window.sizes.push([d.s / (window.devicePixelRatio || 1), d.faces]); const show = Drawing.prototype.show, film = Drawing.prototype.film; Drawing.prototype.show = function (...a) { const r = show.apply(this, a); if (this.el.id === 'cube') note(this); return r; }; Drawing.prototype.film = function (...a) { const f = film.apply(this, a); return f && (x => { f(x); note(this); }); }; });
    await p.evaluate(() => { location.hash = 'ready=wbr-dfl'; }); let last = '', wide = {};
    for (let i = 0; i < 30; i++) {
      await p.waitForFunction(() => /Repeat|שוב/.test(document.getElementById('pause').outerHTML), null, { timeout: 30000 });
      const s = await p.evaluate(() => { const c = document.getElementById('cube'), o = c.getBoundingClientRect(), [size, faces] = window.sizes.at(-1); return { size, faces, title: document.getElementById('title').textContent, was: Math.min(o.width, o.height * .98, 520) / 10.44, box: [Math.round(o.width), Math.round(o.height)], end: document.getElementById('next').disabled }; });
      const k = s.faces || 'none'; wide[k] = Math.max(wide[k] || 0, s.size / s.was); if (s.size < s.was * (s.box[0] < 250 ? .85 : .99)) say(false, `${name}, ${s.title}: smaller than before, ${s.box}`); last = s; if (/solved|פתורה$/i.test(s.title) || s.end) break; await p.click('#next');
    }
    const sizes = (await p.evaluate(() => window.sizes)).map(x => x[0]), jumps = sizes.slice(1).map((x, i) => Math.abs(x / sizes[i] - 1)); say(Math.max(...jumps) < .3, `${name}: picture room ${last.box}; against 0.16 ${Object.entries(wide).map(([f, k]) => `${f} ${Math.round(k * 100)}%`).join(', ')}; largest step ${Math.round(Math.max(...jumps) * 100)}%`); say(last.faces === '' , `${name}: the solved cube stands alone, "${last.title}"`); say(!p.errors.length, `${name}: no errors ${p.errors.join()}`); await p.context().close();
  }));
  await app.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message.slice(0, 600)); process.exit(2); });
