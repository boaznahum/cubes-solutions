// The cube as it is in the app (#258, #268, #271): how wide on each phone against version 2.41, on no button, whole, and it grows and shrinks without a jump; with "reduce motion" there is no film.   NODE_PATH=$(npm root -g) node test/view.cjs [live]
const { open } = require('./site.cjs'), { chromium } = require('playwright'); let bad = 0; const say = (is, t) => { if (!is) bad++; console.log(`${is ? 'ok' : 'WRONG'}: ${t}`); };
// The clock of the page runs so many times as fast, all of it alike: the same pictures in the same order.
const CLOCK = k => { const wait = window.setTimeout.bind(window), now = performance.now.bind(performance), t0 = now(); window.setTimeout = (f, ms = 0, ...more) => wait(f, ms / k, ...more); performance.now = () => t0 + (now() - t0) * k; };
(async () => {
  const s = await open(process.argv.includes('live') ? 'live' : ''), b = await chromium.launch();
  const look = async ([w, h, he, calm]) => {
    const c = await b.newContext({ viewport: { width: w, height: h }, hasTouch: true, isMobile: true, reducedMotion: calm ? 'reduce' : 'no-preference' }), p = await c.newPage(), errors = [], name = `${w} x ${h} ${he ? 'Hebrew' : 'English'}${calm ? ', reduce motion' : ''}`; p.setDefaultTimeout(40000); p.on('pageerror', e => errors.push(e.message)); await p.addInitScript(CLOCK, 4);
    await p.goto(s.url); await p.waitForSelector('#choose:visible'); if (he) await p.click('#lang');
    await p.evaluate(async () => {
      const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { Drawing: { prototype: D } } = await load('draw.js'), { PACE } = await load('pace.js'); Object.assign(PACE, { zoom: 4 * PACE.zoom, sentence: 60, letter: 0, shortest: 60, longest: 60, beforeMoves: 60, outline: 60, outlineNamed: 60, soonOutline: 60, flash: 60, flashNamed: 60, turn: 90, halfTurn: 90, afterTurn: 20, arrow: 60, firstWords: 20, nextPage: 60, autoLook: 60, afterCase: 60 });
      window.sizes = []; window.films = 0; const note = d => window.sizes.push(d.s / (window.devicePixelRatio || 1)), show = D.show, film = D.film;
      D.show = function (cube, marks, turning) { if (this.el.id !== 'cube') return show.call(this, cube, marks, turning); this.last = [cube, marks, turning]; this.size(); note(this); };      // only its size: without a graphics card each picture takes long; the films are really drawn
      D.film = function (...a) { const f = film.apply(this, a); if (f) window.films++; return f && (x => { f(x); note(this); }); };
    });
    await p.evaluate(() => { location.hash = 'ready=c08&step=5'; }); await p.waitForSelector('#guide:not([hidden])'); await p.click('#sound');      // without the voice
    const wide = {}; let last = null; for (let i = 0; i < (w === 390 ? 45 : 25); i++) {
      await p.waitForFunction(() => /Repeat|שוב/.test(document.getElementById('pause').outerHTML));
      last = await p.evaluate(async () => { const o = document.getElementById('cubebox').getBoundingClientRect(); return { size: window.sizes.at(-1), box: [Math.round(o.width), Math.round(o.height)], title: document.getElementById('title').textContent, end: document.getElementById('next').disabled, wide: document.documentElement.scrollWidth > innerWidth }; });
      const was = (w > h ? Math.min(last.box[0], (h - 54) / 1.02) : Math.min(w - 32, h <= 620 ? Math.max(130, (h - 344) / 1.02) : Math.min(460, Math.max(230, (h - 384) / 1.02)))) / 17.4, k = last.size / was; if (k < (wide.least ?? 9)) { wide.least = k; wide.at = last.title; } wide.most = Math.max(wide.most ?? 0, k); if (last.wide) say(false, `${name}: the page is wider than the phone, ${last.title}`); if (last.end) break; await p.click('#next');
    }
    const { sizes, films } = await p.evaluate(() => ({ sizes: window.sizes, films: window.films })), jump = Math.max(...sizes.slice(1).map((x, i) => Math.abs(x / sizes[i] - 1)));
    say(wide.least > .99, `${name}: room ${last.box}; the cube against 2.41: ${Math.round(wide.least * 100)}% to ${Math.round(wide.most * 100)}%, least at "${wide.at}"`); say(calm ? !films : films > 0 && jump < .25, `${name}: ${films} times the faces change softly, largest step ${Math.round(jump * 100)}%`); say(!errors.length, `${name}: no errors ${errors.join()}`); await c.close();
  };
  await Promise.all([[390, 664, 0], [320, 568, 1], [667, 331, 0], [390, 664, 1, 1]].map(look)); await b.close(); await s.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e.message.slice(0, 600)); process.exit(2); });
